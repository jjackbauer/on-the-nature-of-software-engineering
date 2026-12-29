#!/usr/bin/env python3
"""Finite active-learning example. All target functions are constructed, not empirical."""
import itertools, json, pathlib

STATES = tuple(itertools.product((0,1), repeat=3))
HYPOTHESES = {
    'x': lambda x,y,z:x,
    'y': lambda x,y,z:y,
    'x_xor_y': lambda x,y,z:x^y,
    'z': lambda x,y,z:z,
    'x_xor_z': lambda x,y,z:x^z,
    'y_xor_z': lambda x,y,z:y^z,
    'x_and_y_and_z': lambda x,y,z:x&y&z,
    'constant_zero': lambda x,y,z:0,
}
# The last two targets deliberately lie outside both proposal families.
FAMILIES = {'incumbent': tuple(HYPOTHESES)[:3], 'plural': tuple(HYPOTHESES)[:6]}

def investigate(target, family, budget):
    viable=list(family); observations={}; target_fn=HYPOTHESES[target]
    # A query that best separates surviving alternatives; deterministic tie breaking.
    while len(viable)>1 and len(observations)<budget:
        unused=[s for s in STATES if s not in observations]
        def split(s):
            n=sum(HYPOTHESES[h](*s) for h in viable)
            return min(n,len(viable)-n)
        if not unused: break
        state=max(unused,key=split)
        if split(state)==0: break
        observations[state]=target_fn(*state)
        viable=[h for h in viable if HYPOTHESES[h](*state)==observations[state]]
    # A tie is deliberately not declared solved. Evaluation uses the remaining states,
    # whose labels were not consulted during selection. Nothing is retried on these labels.
    proposal=viable[0] if len(viable)==1 else None
    remaining=[s for s in STATES if s not in observations]
    incorrect=[] if proposal is None else [s for s in remaining if HYPOTHESES[proposal](*s)!=target_fn(*s)]
    return {'target':target,'budget':budget,'queries':len(observations),
            'observations':[{ 'state':s,'label':v} for s,v in observations.items()],
            'viable':viable,'proposal':proposal,'held_out_cases':len(remaining),
            'held_out_mismatches':incorrect,'accepted':proposal is not None and not incorrect}

def run():
    rows=[]
    for name,family in FAMILIES.items():
        for budget in (1,2,3,4):
            for target in HYPOTHESES:
                rows.append({'family':name,**investigate(target,family,budget)})
    summary=[]
    for name in FAMILIES:
        for budget in (1,2,3,4):
            sub=[r for r in rows if r['family']==name and r['budget']==budget]
            summary.append({'family':name,'budget':budget,'accepted':sum(r['accepted'] for r in sub),
              'rejected_proposals':sum(r['proposal'] is not None and not r['accepted'] for r in sub),
              'no_proposal':sum(r['proposal'] is None for r in sub),'queries':sum(r['queries'] for r in sub)})
    for r in rows:
        if r['accepted']:
            assert all(HYPOTHESES[r['proposal']](*s)==HYPOTHESES[r['target']](*s) for s in STATES)
        if r['target'] not in FAMILIES[r['family']]: assert not r['accepted']
    assert any(r['accepted'] and r['target']=='z' and r['family']=='plural' for r in rows)
    assert not any(r['accepted'] and r['target']=='z' and r['family']=='incumbent' for r in rows)
    result={'kind':'constructed finite search and independent exhaustive acceptance','families':FAMILIES,'rows':rows,'summary':summary,
      'limits':'Target functions and candidate families authored for the demonstration; oracle noiseless and remaining state space exhaustively checked; query budget not elapsed time or monetary cost. Not an empirical estimate, not held-out research on actual harnesses. Neither family represents all Boolean functions. The larger family is not inherently better.'}
    pathlib.Path(__file__).with_name('hypothesis_space_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(summary,indent=2));print(f'{len(rows)} constructed cases; exhaustive soundness and scope assertions passed')
if __name__=='__main__':run()
