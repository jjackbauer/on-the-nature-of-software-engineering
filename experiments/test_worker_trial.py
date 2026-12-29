import copy, json, pathlib, sys, tempfile, unittest
from unittest.mock import patch
import worker_trial as w

class WorkerTrial(unittest.TestCase):
    def setUp(self):
        self.t,self.o=w.load_case(w.ROOT/'worker_trial_public.json',w.ROOT/'worker_trial_oracle.json',json.loads((w.ROOT/'worker_trial_manifest.json').read_text()))
        self.p=json.loads((w.ROOT/'worker_trial_proposals.json').read_text())
    def test_pilot(self):
        r=w.run(self.t,self.o,proposals=self.p)
        for a in r['arms'].values():
            self.assertTrue(a['completed']);self.assertEqual(sum(s['attempts'][0]['comparisons'] for s in a['stages']),448)
    def test_wrong_does_not_advance(self):
        self.p['flat'][1]['outputs']['refund']=False
        a=w.run(self.t,self.o,proposals=self.p)['arms']['flat']
        self.assertFalse(a['completed']);self.assertEqual(len(a['stages']),2);self.assertEqual(a['stages'][1]['accepted_state_after'],self.p['flat'][0])
    def test_reject_defs_flat(self):
        self.p['flat'][0]=self.p['revisable'][0]
        a=w.run(self.t,self.o,proposals=self.p)['arms']['flat'];self.assertFalse(a['completed']);self.assertIsNone(a['stages'][0]['accepted_state_after'])
    def test_commitment(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'worker_trial_public.json';p.write_text('[]')
            with self.assertRaises(ValueError):w.load_case(p,w.ROOT/'worker_trial_oracle.json',json.loads((w.ROOT/'worker_trial_manifest.json').read_text()))
    def test_worker_packet_no_oracle(self):
        p=w.packet(self.t[0],None,'flat',1,None,20)
        self.assertNotIn('oracle',p);self.assertNotIn('rows',p);self.assertEqual(p['max_output_tokens'],20)
    def test_external_runner_retry(self):
        calls=[]
        def fake(cmd,pkt,timeout):
            calls.append(pkt); arm='flat' if 'must be empty' in pkt['contract'] else 'revisable'
            stage=next(i for i,t in enumerate(self.t) if t['task']==pkt['task'])
            if pkt['attempt']==1: return None,{'tokens':1},.01,{'error':'mock failure'}
            return self.p[arm][stage],{'tokens':2},.01,{}
        with patch.object(w,'call',fake): r=w.run(self.t,self.o,command='mock',attempts=2)
        self.assertEqual(len(calls),12)
        self.assertTrue(all(a['completed'] for a in r['arms'].values()));self.assertEqual(r['arms']['flat']['stages'][0]['attempts'][0]['usage_reported'],{'tokens':1})
    def test_subprocess(self):
        import shlex
        command=shlex.join([sys.executable,'-c','import json,sys; p=json.load(sys.stdin); print(json.dumps({"proposal":{"defs":{},"outputs":{}},"usage":{"tokens":3}}))'])
        p,u,t,d=w.call(command,{},5);self.assertEqual(u,{'tokens':3});self.assertEqual(p,{'defs':{},'outputs':{}})
if __name__=='__main__':unittest.main()
