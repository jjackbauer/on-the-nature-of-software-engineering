import copy, json, pathlib, sys, tempfile, unittest
import cumulative_factory as f

class FactoryTests(unittest.TestCase):
    def test_replay_and_negative_result(self):
        with tempfile.TemporaryDirectory() as root:
            r=f.run(root)
            self.assertTrue(r['full_query_parity'])
            self.assertEqual([r['totals'][x]['fresh_decision_values'] for x in ('fresh','conventional_cached','dag','dag_normalized')],[768,384,576,384])
            self.assertTrue(all(x['assurance_comparisons']==768 for x in r['totals'].values()))
            self.assertTrue(all(x['rejected'] and x['state_unchanged'] for x in r['fault_injections'].values()))
            self.assertEqual([x['errors'] for x in r['fault_injections'].values()],[11,1,11,1])
    def test_snapshot_and_restart(self):
        with tempfile.TemporaryDirectory() as root:
            p=pathlib.Path(root)/'state.json'
            a=f.replay(1,None); f.advance(p,1,'dag_normalized',a)
            b=f.replay(2,f.read_state(p)['representation']); r=f.advance(p,2,'dag_normalized',b)
            self.assertEqual(r['reused_tables'],1)
            self.assertEqual(f.read_state(p)['stage'],2)
            self.assertEqual(f.read_state(p.with_name('state-stage-1.json'))['stage'],1)
            with self.assertRaises(ValueError):f.advance(p,4,'dag_normalized',b)
    def test_transitive_invalidation(self):
        p=f.replay(1,None); p2=f.replay(2,p); p3=f.replay(3,p2)
        a,b,c=[f.validate_policy(x,['settle','refund']) for x in (p,p2,p3)]
        self.assertEqual(a['settle'],b['settle']);self.assertNotEqual(a['refund'],b['refund'])
        self.assertNotEqual(b['settle'],c['settle']);self.assertNotEqual(b['refund'],c['refund'])
    def test_invalid_proposal(self):
        p=f.replay(1,None)
        for bad in ('risk','unknown',['exec','verified'],['and','verified']):
            q=copy.deepcopy(p); q['defs']['risk']=bad
            with self.assertRaises(ValueError):f.validate_policy(q,['settle','refund'])
    def test_normalization(self):
        p=['and','verified',['or','refunded','authorized']]; q=['and',['or','authorized','refunded'],'verified']
        self.assertEqual(f.normalize(p),f.normalize(q))
        for s in f.STATES:self.assertEqual(f.evaluate(p,s),f.evaluate(f.normalize(q),s))
    def test_runner_and_flat_contract(self):
        # Mock only tests real subprocess plumbing, not model performance.
        with tempfile.TemporaryDirectory() as root:
            root=pathlib.Path(root); script=root/'mock.py'
            script.write_text('import sys,json\nsys.path.insert(0,'+repr(str(pathlib.Path(f.__file__).parent))+')\nimport cumulative_factory as f\np=json.load(sys.stdin); s=p["stage"]; rep=None\nfor k in range(1,s+1):rep=f.replay(k,rep)\nif p["proposal_contract"]["representation"].startswith("Flat"):rep={"defs":{},"outputs":f.validate_policy(rep,p["required_outputs"])}\nprint(json.dumps(rep))\n')
            cmd=f'{sys.executable} {script}'
            r=f.run(root/'run',cmd,cmd)
            self.assertTrue(r['full_query_parity']);self.assertIn('model_flat',r['reports'])
            self.assertEqual(r['mode'],'external_runner_plus_scripted_replay')
    def test_runner_failure_preserves_state(self):
        with tempfile.TemporaryDirectory() as root:
            root=pathlib.Path(root); script=root/'bad.py';script.write_text('print("invalid JSON")')
            r=f.run(root/'run',f'{sys.executable} {script}')
            self.assertFalse(r['full_query_parity']);self.assertFalse((root/'run/model_dag/state.json').exists())
            self.assertTrue((root/'run/model_dag/runner-failure-1.json').exists())

if __name__=='__main__':unittest.main()
