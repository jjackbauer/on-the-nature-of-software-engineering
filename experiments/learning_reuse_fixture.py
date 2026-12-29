#!/usr/bin/env python3
"""Constructed enumeration of transfer costs; not measured engineering productivity."""
from itertools import product
from pathlib import Path
import json
N, discovery, packaging, screening = 8, 10, 6, 2
rows=[]
for mask in product((False,True),repeat=N):
    k=sum(mask) # local context invalidates the source result
    rows.append({'incompatible':k,'independent_cost':N*discovery,
                 'checked_cost':discovery+packaging+N*screening+k*discovery,
                 'unchecked_cost':discovery+packaging,
                 'unchecked_errors':k,'checked_errors':0})
summary=[]
for k in range(N+1):
    subset=[r for r in rows if r['incompatible']==k]
    summary.append({**subset[0],'configurations':len(subset)})
assert len(rows)==256
assert [r['checked_cost'] for r in summary]==list(range(32,113,10))
assert [r['incompatible'] for r in summary if r['checked_cost']<r['independent_cost']]==list(range(5))
# A local applicability screen cannot detect a wrong common premise if the premise itself is not examined.
common_fault={'source_premise_false':True,'local_contexts_compatible':N,
              'local_screen_only_errors':N,'independent_source_recheck_errors':0,
              'source_recheck_then_independent_cost':discovery+packaging+discovery+N*discovery}
assert common_fault['source_recheck_then_independent_cost']==106
out={'nature':'constructed exhaustive local compatibility model; no field estimate',
     'assumptions':{'recipients':N,'discovery_cost':discovery,'packaging_cost':packaging,'local_screen_cost':screening,'source_investigation_is_additional':True,'local_screen':'perfect for local incompatibility only','fresh_local_investigation':'perfect in this model','omissions':'ongoing maintenance, coordination, confidentiality, uncertainty, adoption and downstream error costs; identical omitted adoption costs'},
     'configurations':len(rows),'by_incompatible_count':summary,'common_fault_case':common_fault,
     'interpretation':'checked reuse wins at k<=4 under these stipulated costs; it cannot detect an erroneous source premise outside the screening scope. Counts of configurations are not probabilities.'}
Path(__file__).with_name('learning_reuse_fixture_result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
