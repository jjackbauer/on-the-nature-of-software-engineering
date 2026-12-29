#!/usr/bin/env python3
"""Constructed decision-cost comparison; no field observations or model agents."""
import json, pathlib
from fractions import Fraction
# Independently specified utilities for the toy model, not empirical estimates.
# Only feasible choices may be considered. Search incurs a cost even when rejected.
# (name, build net utility, nonproduction net utility or None, search cost)
CASES=[('dominated_build',40,70,5),('routine_build',60,40,5),('mandatory_artifact',60,None,5),('small_gain',60,62,5),('no_change_prevents_harm',-20,0,5),('costly_inquiry',30,50,30)]
def evaluate(cases):
    rows=[]
    for name,b,n,c in cases:
        # n is unavailable prior to inquiry. This policy always pays for inquiry,
        # then chooses the higher feasible gross value. No foresight of n.
        action='nonproduction' if n is not None and n>b else 'build'
        open_value=max(b,n) if n is not None else b
        rows.append(dict(case=name,closed=b,open_gross=open_value,open_net=open_value-c,search_cost=c,open_action=action,delta=open_value-c-b))
    return rows
if __name__=='__main__':
    rows=evaluate(CASES); assert [r['delta'] for r in rows]==[25,-5,-5,-3,15,-10]
    result={'kind':'constructed finite example','rows':rows,'total_delta':sum(r['delta'] for r in rows),'threshold':'For a population with probability p of discovering a feasible superior alternative with mean gain g conditional on discovery, and fixed search cost c, the risk-neutral expected net advantage is p*g-c under the stipulated model.','limitations':'Utilities and cases constructed; no inference about frequencies, real search costs, or factory performance. Closed comparator assumes task production is already feasible; neither policy knows the alternate utility before search.'}
    path=pathlib.Path(__file__).with_name('closure_fixture_result.json');path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
