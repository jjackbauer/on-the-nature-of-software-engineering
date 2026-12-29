#!/usr/bin/env python3
"""Synthetic oracle separation, Python standard library only."""
import json
from pathlib import Path
# id, kind, currency, unsigned cents
C=('a','capture','USD',100); R=('b','refund','USD',30)
P=('c','pending','USD',70); E=('d','capture','EUR',40)
C2=('e','capture','USD',50); R2=('f','refund','USD',150)
# name, events, settlement, expected domain balance, expected reconciliation
CASES=[('empty',[],0,0,True),('capture',[C],100,100,True),
 ('refund',[C,R],70,70,True),('duplicate',[C,C],100,100,True),
 ('pending',[C,P],100,100,True),('currency',[C,E],100,100,True),
 ('mismatch',[C,C2],100,150,False),('net_negative',[C,R2],-50,-50,True),
 ('mixed',[C,C,R,P,E,C2],120,120,True),('unsettled',[C,R],0,70,False)]
VARIANTS=['reference','ignore_refunds','duplicate_events','include_pending','include_foreign','positive_refunds','always_reconcile','zero_projection']
def report(rows,settlement,variant):
    seen=set(); projection=[]
    for event,kind,currency,amount in rows:
        if event in seen and variant!='duplicate_events': continue
        seen.add(event)
        if currency!='USD' and variant!='include_foreign': continue
        if kind=='pending' and variant!='include_pending': continue
        if kind=='refund' and variant=='ignore_refunds': continue
        if variant=='zero_projection': continue
        projection.append(-amount if kind=='refund' and variant!='positive_refunds' else amount)
    balance=sum(projection)
    return projection,balance,variant=='always_reconcile' or balance==settlement

def run():
    results={}
    for variant in VARIANTS:
        internal=[]; domain=[]; rows=[]
        for name,events,settlement,expected,expected_status in CASES:
            projection,balance,status=report(events,settlement,variant)
            a=balance==sum(projection) and status==(balance==settlement)
            b=a and balance==expected and status==expected_status
            if not a: internal.append(name)
            if not b: domain.append(name)
            rows.append(dict(case=name,internal_pass=a,domain_pass=b,balance=balance,status=status))
        results[variant]=dict(internal_failures=internal,domain_failures=domain,rows=rows)
    assert not results['reference']['domain_failures']
    assert results['always_reconcile']['internal_failures']
    assert all(results[v]['domain_failures'] for v in VARIANTS[1:])
    summary=dict(cases=len(CASES),defective_candidates=len(VARIANTS)-1,
      internal_rejections=sum(bool(results[v]['internal_failures']) for v in VARIANTS[1:]),
      domain_rejections=sum(bool(results[v]['domain_failures']) for v in VARIANTS[1:]))
    return dict(summary=summary,results=results)
if __name__=='__main__':
    result=run(); Path(__file__).with_name('oracle_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n'); print(json.dumps(result['summary']))
