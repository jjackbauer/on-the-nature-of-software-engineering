import copy, pathlib, sys, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'harness'))
import dialectic

class TestDialectic(unittest.TestCase):
    def setUp(self):
        self.r={k:'explicit account' for k in dialectic.FIELDS}
        self.r.update(cycle='c',baseline_commit='base',evidence_class='constructed',causal_status='stipulated',alternatives={k:'comparison' for k in ('retain','revise','retire')},outcome='retain',verdict='incumbent still warranted',evaluator_change=False)
        self.ir={'c':{'baseline_commit':'base'}}; self.cr=copy.deepcopy(self.ir)
    def check(self): return dialectic.validate(self.r,self.ir,self.cr)
    def test_no_change_valid(self): self.assertEqual(self.check(),[])
    def test_missing_successor_tension(self):
        self.r.pop('successor_tension'); self.assertIn('missing successor_tension',self.check())
    def test_missing_retention_option(self):
        self.r['alternatives'].pop('retain'); self.assertIn('missing alternative',self.check())
    def test_causal_overclaim(self):
        self.r['causal_status']='documented'; self.assertIn('constructed claim presented as documented causality',self.check())
    def test_unlinked_cycle(self):
        self.cr.clear(); self.assertIn('missing inherited inquiry/consequence record',self.check())
    def test_baseline_mismatch(self):
        self.cr['c']['baseline_commit']='other'; self.assertIn('baseline mismatch',self.check())
    def test_evaluator_self_approval(self):
        self.r.update(evaluator_change=True,previous_criterion='old',independent_challenge='frozen',approval_boundary='separate',self_certified=True); self.assertIn('evaluator self-certification forbidden',self.check())
    def test_evaluator_revision_allowed(self):
        self.r.update(evaluator_change=True,previous_criterion='old',independent_challenge='frozen',approval_boundary='separate',self_certified=False); self.assertEqual(self.check(),[])
    def test_evaluator_missing_challenge(self):
        self.r.update(evaluator_change=True,previous_criterion='old',approval_boundary='separate',self_certified=False); self.assertIn('missing evaluator safeguard independent_challenge',self.check())

if __name__=='__main__': unittest.main()
