#!/usr/bin/env python3
"""Constructed underdetermination example, not a human/model trial."""
import json
from fractions import Fraction

def old_artifact(amount):
    return Fraction(amount, 10)

def intended(amount, member, policy):
    if policy not in ('universal', 'members_only'):
        raise ValueError(policy)
    return Fraction(amount, 10) if policy == 'universal' or member else Fraction(0)

def main():
    policies = ('universal', 'members_only')
    amounts = (0, 10, 50, 100, 1000)
    old_cases = [(a, True) for a in amounts]
    new_cases = [(a, False) for a in amounts if a > 0]
    for p in policies:
        assert all(old_artifact(a) == intended(a, m, p) for a,m in old_cases)
    assert all(intended(a,m,policies[0]) != intended(a,m,policies[1]) for a,m in new_cases)
    rows=[]
    for assumed in policies:
        for actual in policies:
            rows.append({'assumed_policy':assumed,'actual_policy':actual,
                         'new_cases_correct':sum(intended(a,m,assumed)==intended(a,m,actual) for a,m in new_cases),
                         'new_cases_total':len(new_cases)})
    assert sum(r['new_cases_correct']==len(new_cases) for r in rows)==2
    # The diagonal rows represent selection by a trusted rule ID.
    print(json.dumps({'classification':'constructed example; no recovery performance measured',
          'old_cases_per_world':len(old_cases),'old_outputs_match_both_worlds':True,
          'new_cases_per_world':len(new_cases),'new_outputs_differ':True,
          'candidate_policy_results':rows,
          'limitation':'The source of the rule ID is assumed trustworthy. No evidence about real metadata quality, model ability or human judgment.'}, indent=2))
if __name__=='__main__':main()
