#!/usr/bin/env python3
"""Finite administrative cut-set model; no estimated probabilities or observed behavior."""
import itertools, json, pathlib
DOMAINS=('sponsor','assurance','external')
# A path can deliver a valid objection only if all its dependencies remain available.
# Each entry is (observation, durable report, authorized disposition).
DESIGNS={
 'two_reviewers_one_domain': [('sponsor',)*3,('sponsor',)*3],
 'independent_disposition_shared_evidence': [('sponsor', 'assurance','assurance')],
 'independent_end_to_end': [('assurance',)*3],
 'two_end_to_end_domains': [('assurance',)*3,('external',)*3],
}
def available(paths, blocked):
    return any(not set(path).intersection(blocked) for path in paths)
def run():
    cases=[set(c) for n in range(len(DOMAINS)+1) for c in itertools.combinations(DOMAINS,n)]
    results={}
    for name,paths in DESIGNS.items():
        rows=[{'blocked':sorted(c),'objection_reaches_disposition':available(paths,c)} for c in cases]
        cuts=[c for c in cases if not available(paths,c) and all(available(paths,c-{d}) for d in c)]
        results[name]={'paths':paths,'rows':rows,'minimal_cut_sets':[sorted(c) for c in cuts], 'single_domain_failures_survived':sum(available(paths,{d}) for d in DOMAINS)}
    assert not available(DESIGNS['two_reviewers_one_domain'],{'sponsor'})
    assert not available(DESIGNS['independent_disposition_shared_evidence'],{'sponsor'})
    assert available(DESIGNS['independent_end_to_end'],{'sponsor'})
    assert all(available(DESIGNS['two_end_to_end_domains'],{d}) for d in DOMAINS)
    assert not available(DESIGNS['two_end_to_end_domains'],{'assurance','external'})
    # Challenge case: a common upstream dependency destroys nominal redundancy.
    hidden_common=[('sponsor',*p) for p in DESIGNS['two_end_to_end_domains']]
    assert not available(hidden_common,{'sponsor'})
    result={'kind':'finite administrative dependency model','domains':DOMAINS,'designs':results,'challenge_common_upstream':{'paths':hidden_common,'survives_sponsor_block':available(hidden_common,{'sponsor'})},'limits':'Assumes valid objection exists and each path works unless a named domain blocks it; no detection errors, collusion likelihood, costs, delays or legal entitlement. Reachability is not truth, binding veto, or guaranteed remediation. Not empirical data.'}
    pathlib.Path(__file__).with_name('contestability_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f'{len(DESIGNS)*len(cases)} design/scenario combinations plus common-dependency challenge; six assertions passed')
if __name__=='__main__':run()
