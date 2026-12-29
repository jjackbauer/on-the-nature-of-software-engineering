#!/usr/bin/env python3
"""Illustration of formal permission, current recognition and subsequent allocation."""
import itertools,json,pathlib

def trace(allow,recognize,renew):
    # Both options already warranted; a budgeted downstream second task needs one unit.
    # No production saves 10 now; continuing inquiry yields 20 if one unit is allocated.
    # Build always satisfies artifact-based eligibility. Nonproduction must satisfy all three premises.
    # These are stipulated rules, not a theory of real incentives.
    eligible=allow and recognize and renew
    no_build={'admissible':allow,'credited':allow and recognize,'next_budget':int(eligible),'value':10+20*int(eligible) if allow else None}
    build={'admissible':True,'credited':True,'next_budget':1,'value':20}
    return {'permission':allow,'recognition':recognize,'renewal':renew,'nonproduction':no_build,'production':build}

def main():
    rows=[trace(*v) for v in itertools.product([False,True],repeat=3)]
    assert sum(r['nonproduction']['admissible'] for r in rows)==4
    assert sum(r['nonproduction']['credited'] for r in rows)==2
    assert sum(r['nonproduction']['next_budget'] for r in rows)==1
    assert rows[-2]['nonproduction']['credited'] and not rows[-2]['nonproduction']['next_budget']
    result={'kind':'constructed decision-premise trace','rows':rows,'limitations':'All rules and values are stipulated; no inference about real organizations, behavioral responses, prevalence or optimal policy. The allocation counterexample assumes unchanged binding objective and no other justification for exclusion.'}
    pathlib.Path(__file__).with_name('decision_premises_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
