import copy, json, pathlib, tempfile, unittest
from reconstruction_study import ARMS, FIELDS, ROOT, PureFunctions, assess, freeze, run, make_packet, load_case

PUBLIC=ROOT/'worker_trial_public.json'; ORACLE=ROOT/'worker_trial_oracle.json'
PLAN=freeze(PUBLIC,ORACLE,seed=120,repetitions=3,attempts=2,max_tokens=2048,timeout=10,recovery=True)
TASKS,TRUTH=load_case(PUBLIC,ORACLE,PLAN['files'])
PROPOSALS=json.loads((ROOT/'worker_trial_proposals.json').read_text())

def pythonize(p):
    # Test-only translation of a known graph; not an independent model or code author.
    params=', '.join(FIELDS)
    def expr(e):
        if type(e) is bool:return repr(e)
        if isinstance(e,str): return e+'('+params+')' if e in p['defs'] else e
        if e[0]=='not':return '(not '+expr(e[1])+')'
        return '('+(' '+e[0]+' ').join(expr(x) for x in e[1:])+')'
    return {'source':'\n\n'.join(f'def {name}({params}):\n    return {expr(e)}' for name,e in {**p['defs'],**p['outputs']}.items())}

def scripted(pkt,timeout):
    i=len(pkt['public_history'])-1; arm=pkt['arm']
    p=PROPOSALS['flat' if arm=='fixed_graph' else 'revisable'][i]
    if arm=='python_functions': p=pythonize(p)
    return copy.deepcopy(p),None,None,{'fixture':'scripted translation, not a live model'}

class TestReconstructionStudy(unittest.TestCase):
    def test_all_arms_against_exposed_oracle(self):
        for arm in ARMS:
            for i in range(3):
                p=scripted(make_packet(arm,TASKS[i],TASKS[:i+1],None,1,None,2048,'maintenance'),10)[0]
                self.assertEqual(assess(p,TASKS[i],TRUTH[i],arm),0)
    def test_ordinary_helper_parameters(self):
        src='def guard(a,b):\n    return a and not b\n\ndef settle('+', '.join(FIELDS)+'):\n    return guard(verified, disputed) and (authorized if cross_border else True)'
        f=PureFunctions(src,['settle']);self.assertTrue(f.decision('settle',dict(zip(FIELDS,[True,False,False,False,False,False]))))
    def test_unsafe_or_recursive_source_rejected(self):
        sig=', '.join(FIELDS)
        for src in ['import os',f'def settle({sig}):\n    return __import__("os")',f'def settle({sig}):\n    return verified.__class__',f'def settle({sig}):\n    return settle({sig})',f'@print\ndef settle({sig}):\n    return True']:
            with self.subTest(src=src),self.assertRaises(ValueError):PureFunctions(src,['settle'])
    def test_fixed_definitions(self):
        p=PROPOSALS['revisable'][1]
        with self.assertRaises(ValueError):assess(p,TASKS[1],TRUTH[1],'fixed_graph',PROPOSALS['revisable'][0])
        self.assertEqual(assess(p,TASKS[1],TRUTH[1],'revisable_graph',PROPOSALS['revisable'][0]),0)
    def test_repeated_randomized_blocks_and_recovery(self):
        result=run(TASKS,TRUTH,PLAN,scripted,mode='scripted harness self-test only')
        for arm,s in result['summary'].items():
            self.assertEqual(s['completed'],3);self.assertEqual(s['maintenance_attempts'],9);self.assertIsNone(s['reported_total_tokens'])
            self.assertEqual(s['recovery']['without_artifact'],{'accepted':3,'attempted':3})
        self.assertEqual(result,run(TASKS,TRUTH,PLAN,scripted,mode='scripted harness self-test only'))
        for block in result['blocks']:
            for item in block['arms'].values():
                a=item['recovery']['with_artifact']['attempts'][0]['packet'];b=item['recovery']['without_artifact']['attempts'][0]['packet']
                self.assertIsNotNone(a['prior_accepted']);self.assertIsNone(b['prior_accepted']);self.assertEqual(a['public_history'],b['public_history']);self.assertEqual(a['contract'],b['contract']);self.assertNotIn('oracle',b)
    def test_failed_sequence_retained(self):
        def fail(pkt,timeout):
            return (None,None,None,{'error':'deliberate mock failure'}) if pkt['arm']=='revisable_graph' else scripted(pkt,timeout)
        r=run(TASKS,TRUTH,PLAN,fail)
        s=r['summary']['revisable_graph'];self.assertEqual(s['completed'],0);self.assertEqual(s['maintenance_attempts'],6);self.assertEqual(s['recovery']['without_artifact']['attempted'],0)
    def test_incorrect_decision_and_retry(self):
        def bad(pkt,timeout):
            p,u,w,d=scripted(pkt,timeout)
            if pkt['arm']=='fixed_graph' and pkt['attempt']==1:p['outputs'][pkt['required_outputs'][0]]=False
            return p,u,w,d
        r=run(TASKS,TRUTH,PLAN,bad)
        item=r['blocks'][0]['arms']['fixed_graph']['stages'][0]
        self.assertGreater(item['attempts'][0]['wrong_decisions'],0);self.assertFalse(item['attempts'][0]['accepted']);self.assertTrue(item['attempts'][1]['accepted'])
    def test_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            path=pathlib.Path(d)/PUBLIC.name;path.write_bytes(PUBLIC.read_bytes()+b' ')
            with self.assertRaises(ValueError):load_case(path,ORACLE,PLAN['files'])
    def test_partial_usage_not_reported_as_total(self):
        def partial(pkt,timeout):
            p,_,w,d=scripted(pkt,timeout)
            return p,{'provider_usage':{'total_tokens':10}} if len(pkt['public_history'])==1 else None,w,d
        result=run(TASKS,TRUTH,PLAN,partial)
        for s in result['summary'].values():self.assertEqual(s['usage_entries'],3);self.assertIsNone(s['reported_total_tokens'])
if __name__=='__main__':unittest.main()
