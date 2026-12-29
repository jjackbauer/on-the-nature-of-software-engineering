"""Exhaustive finite illustration, not a benchmark of actual factories."""
from itertools import permutations
import json
from pathlib import Path

def run(events):
    versions = [0, 0, 0]  # artifact, acceptance rule, relevant domain assumption
    accepted = None
    releases = []
    for e in events:
        if e == 'verify':
            accepted = tuple(versions)  # stipulate valid evidence for this snapshot only
        elif e == 'artifact': versions[0] += 1
        elif e == 'rule': versions[1] += 1
        elif e == 'domain': versions[2] += 1
        elif e == 'note': pass  # demonstrably irrelevant annotation
        elif e == 'release':
            releases.append((accepted is not None, accepted == tuple(versions)))
    return releases[0]

def main():
    events = ['verify','artifact','rule','domain','note','release']
    cases = list(permutations(events))
    counts = {'traces': len(cases), 'no_prior_verification': 0, 'fresh_warrant': 0,
              'stale_warrant': 0, 'boolean_false_admissions': 0, 'bound_false_admissions': 0,
              'bound_false_rejections': 0}
    for trace in cases:
        approved, fresh = run(trace)
        # Independent order-based oracle (not the version equality check).
        v, rel = trace.index('verify'), trace.index('release')
        expected = v < rel and not any(v < trace.index(e) < rel for e in ('artifact','rule','domain'))
        counts['no_prior_verification'] += not approved
        counts['fresh_warrant'] += expected
        counts['stale_warrant'] += approved and not expected
        counts['boolean_false_admissions'] += approved and not expected
        counts['bound_false_admissions'] += fresh and not expected
        counts['bound_false_rejections'] += expected and not fresh
    assert sum(counts[k] for k in ['no_prior_verification','fresh_warrant','stale_warrant']) == len(cases)
    assert counts['bound_false_admissions'] == counts['bound_false_rejections'] == 0
    assert run(('verify','note','release')) == (True,True)
    assert run(('verify','artifact','verify','release')) == (True,True)
    print(json.dumps(counts,indent=2))
    Path(__file__).with_name('warrant_fixture_result.json').write_text(json.dumps(counts,indent=2)+'\n')
if __name__ == '__main__': main()
