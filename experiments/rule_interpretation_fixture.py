#!/usr/bin/env python3
"""Constructed domain ambiguity fixture: not a model benchmark or a theory of meaning."""
import itertools,json,pathlib
rows=[]
for repeated,settled in itertools.product([False,True],repeat=2):
    rows.append(dict(repeated_request_id=repeated,settled_obligation=settled,reject_by_id=repeated,reject_by_obligation=settled,historical=repeated==settled,disagrees=repeated!=settled))
result=dict(cases=rows,historical_agreement=sum(r['historical'] and not r['disagrees'] for r in rows),historical_cases=sum(r['historical'] for r in rows),cross_case_disagreements=sum(r['disagrees'] for r in rows),limitation='Two stipulated interpretations; neither chosen by the fixture. No empirical claim.')
assert result['historical_agreement']==2 and result['cross_case_disagreements']==2
pathlib.Path(__file__).with_name('rule_interpretation_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
