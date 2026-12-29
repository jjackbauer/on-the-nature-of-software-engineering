#!/usr/bin/env python3
"""Constructed finite regulation model; exhaustive, not a benchmark."""
import itertools,json
from pathlib import Path
N=4
# Canonical restricted-growth encodings of all partitions of disturbance states.
partitions=[x for x in itertools.product(range(N),repeat=N) if x[0]==0 and all(x[i]<=1+max(x[:i]) for i in range(1,N))]
rows=[]
for obs in partitions:
    k=max(obs)+1
    groups=[[s for s in range(N) if obs[s]==o] for o in range(k)]
    # Action s is the unique restorative action in disturbance s; N is defer.
    # Wrong action violates a hard constraint; defer is safe but not restorative.
    metrics=[]
    for policy in itertools.product(range(N+1),repeat=k):
        restored=sum(policy[obs[s]]==s for s in range(N))
        violations=sum(policy[obs[s]] not in (s,N) for s in range(N))
        metrics.append((restored,violations))
    best=max(r for r,v in metrics)
    safe=max(r for r,v in metrics if v==0)
    assert best==k and safe==sum(len(g)==1 for g in groups)
    rows.append(dict(observation=list(obs),classes=k,max_restored=best,max_restored_without_violation=safe,policies=len(metrics)))
assert len(rows)==15
assert sum(r['max_restored']==N for r in rows)==1
assert sum(r['max_restored_without_violation']==N for r in rows)==1
out={'disturbances':N,'partitions':len(rows),'policies_enumerated':sum(r['policies'] for r in rows),'partitions_allowing_full_restoration':sum(r['max_restored']==N for r in rows),'rows':rows}
Path(__file__).with_name('observability_fixture_result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
