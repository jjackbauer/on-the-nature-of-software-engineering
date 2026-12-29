#!/usr/bin/env python3
"""Constructed decision boundary; no observed frequencies or estimates."""
import itertools, json, pathlib

def run():
    rows=[]
    for hazard, conflict, evidence_visible, veto in itertools.product((False,True), repeat=4):
        # Same technically competent assessor in all cases; independently specified unsafe state.
        objection=hazard and evidence_visible
        principal_releases=not hazard or conflict
        final_release=principal_releases and not (objection and veto)
        rows.append(dict(hazard=hazard,principal_conflict=conflict,evidence_visible=evidence_visible,independent_stop=veto,objection=objection,release=final_release,unsafe_release=hazard and final_release))
    def row(h,c,e,v):return next(r for r in rows if (r['hazard'],r['principal_conflict'],r['evidence_visible'],r['independent_stop'])==(h,c,e,v))
    assert row(True,True,True,False)['unsafe_release'] and not row(True,True,True,True)['unsafe_release']
    assert row(True,True,False,True)['unsafe_release'] # formal veto cannot compensate for withheld evidence
    assert all(r['release'] for r in rows if not r['hazard']) # not unconditional obstruction in this model
    result=dict(kind='exhaustive constructed governance truth table',rows=rows,limits='Stipulated perfect assessor when evidence is visible; principal knows hazard but may disregard it under conflict. No measured probabilities, actor identity effect, causal estimate, cost or delay. Does not establish human or machine superiority, legal authority, or general optimality of veto.')
    pathlib.Path(__file__).with_name('jurisdiction_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print('16 scenarios; three discriminating assertions passed')
if __name__=='__main__':run()
