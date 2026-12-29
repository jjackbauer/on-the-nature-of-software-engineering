import unittest
from machine_addressable_fixture import run, policy, eval_tree, eval_sets, STATES, oracle, refs, AND, var, OR, NOT, effects
class MachineAddressableTests(unittest.TestCase):
    def test_normal_parity(self):
        r=run(); self.assertEqual(r['changed_obligation_cases'],2)
        for v in r['versions'].values():
            self.assertEqual(set(v['correct'].values()),{64}); self.assertTrue(v['conventional_same_effects']); self.assertEqual(v['counterfactual_queries'],384)
    def test_shared_error(self):
        r=run(); self.assertEqual([x['incorrect_against_oracle'] for x in r['faults'].values()],[7,1,2,2]); self.assertTrue(all(x['interpreter_agreements']==64 and x['conventional_same_wrong_decisions'] for x in r['faults'].values()))
    def test_syntactic_reference_is_not_semantic_dependence(self):
        tautology=AND(policy(2),OR(var('high_value'),NOT(var('high_value')))); self.assertEqual(eval_sets(tautology),eval_sets(policy(2)))
        cancelled=OR(var('high_value'),NOT(var('high_value'))); self.assertEqual(refs(cancelled),{'high_value'}); self.assertEqual(effects(lambda s:eval_tree(cancelled,s))['high_value'],0)
    def test_all_policy_obligations(self):
        for v in (1,2):
            self.assertEqual(eval_sets(policy(v)),{i for i,s in enumerate(STATES) if oracle(s,v)})
if __name__=='__main__': unittest.main()
