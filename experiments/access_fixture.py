#!/usr/bin/env python3
"""Finite constructed contrast: service capacity, access and cost recovery.
No empirical estimates; willingness to pay is not need or moral value.
"""
import json
from pathlib import Path

WTP=list(range(10,0,-1))
MARGINAL=1
FIXED=10

def options(capacity, grant=0):
    # All users face one integer price; users buy if WTP >= price.
    rows=[]
    for price in range(1,11):
        quantity=min(capacity,sum(w>=price for w in WTP))
        operating=quantity*(price-MARGINAL)-FIXED+grant
        rows.append(dict(price=price,served=quantity,unserved=len(WTP)-quantity,
                         idle_capacity=capacity-quantity,balance=operating))
    return rows

def profit(capacity):
    return max(options(capacity),key=lambda x:(x['balance'],x['served']))

def coverage(capacity,grant=0):
    return max((r for r in options(capacity,grant) if r['balance']>=0),
               key=lambda x:(x['served'],-x['price']))

result={'profit_max_capacity_10':profit(10),'coverage_cost_recovery_capacity_10':coverage(10),
        'coverage_grant_10_capacity_10':coverage(10,10),'coverage_grant_10_capacity_3':coverage(3,10)}
assert [r['served'] for r in result.values()]==[5,8,10,3]
assert [r['idle_capacity'] for r in result.values()]==[5,2,0,0]
assert result['profit_max_capacity_10']['balance']==15
assert result['coverage_cost_recovery_capacity_10']['balance']==6
assert result['coverage_grant_10_capacity_10']['balance']==0
out={'nature':'synthetic uniform-price enumeration, not a market estimate or welfare ranking',
     'assumptions':{'willingness_to_pay':WTP,'marginal_cost':MARGINAL,'fixed_cost':FIXED,'prices':'integer 1–10; a grant is a transfer with financing costs omitted; capacity known; fixed costs already committed in this decision; identical quality; no external effects'},
     'results':result,'interpretation':'different objectives change coverage at fixed technical capacity; real physical limits and financing remain distinct; no claim that maximum coverage is always socially superior'}
Path(__file__).with_name('access_fixture_result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
