"""Controlled executable transfer benchmark, not a field or independent-agent study."""
import itertools,json,sqlite3,hashlib
from pathlib import Path
from sqlite_transfer_source import CLAIMS,DEPS,SOURCE,connect,probe
P=Path(__file__).parent
# The workload is authored after the source snapshot; not independently held out.
CASES=[(dict(zip(SOURCE,bits)),False) for bits in itertools.product((False,True),repeat=4)]
CASES += [(dict(fk=f,unique=True,nocase=n,check=True),True) for f,n in itertools.product((False,True),repeat=2)]

def oracle(context,ignore):
    # Different SQL values and verification by row counts; same engine and schema.
    db=connect(context,ignore)
    try:
        db.execute('INSERT INTO parent VALUES (42)')
        db.execute('INSERT INTO child VALUES (42)')
        db.execute("INSERT INTO names VALUES ('Alpha')")
        db.execute('INSERT INTO amounts VALUES (0)')
        out={}
        for k,table,sql in [('foreign_key','child','INSERT OR IGNORE INTO child VALUES (91)'),('exact_unique','names',"INSERT OR IGNORE INTO names VALUES ('Alpha')"),('case_unique','names',"INSERT OR IGNORE INTO names VALUES ('ALPHA')"),('nonnegative','amounts','INSERT OR IGNORE INTO amounts VALUES (-9)')]:
            before=db.execute('SELECT count(*) FROM '+table).fetchone()[0]
            db.execute('SAVEPOINT check_one')
            try: db.execute(sql)
            except sqlite3.IntegrityError: pass # FK errors ignore OR IGNORE
            out[k]=db.execute('SELECT count(*) FROM '+table).fetchone()[0]==before
            db.execute('ROLLBACK TO check_one');db.execute('RELEASE check_one')
        return out
    finally: db.close()

def evaluate(method,package,observe_extra=False,audit_source=True):
    source_cost=0 if method=='fresh' else len(CLAIMS)
    audit_cost=0;local=0; metadata=0; errors=[]; wrong_cases=0; decisions=0; results=[]; corrected=[]
    values=package['claims'].copy()
    if method!='fresh' and audit_source:
        # Every reuse method receives same source-validation opportunity and checks.
        recheck=oracle(SOURCE,False);audit_cost=len(CLAIMS)
        corrected=[k for k in CLAIMS if values[k]!=recheck[k]]; values.update(recheck)
    for i,(ctx,ignore) in enumerate(CASES):
        expected=oracle(ctx,ignore)
        if method=='fresh': rerun=set(CLAIMS)
        else:
            metadata+=len(SOURCE)+(1 if observe_extra else 0)
            changed={k for k in SOURCE if ctx[k]!=SOURCE[k]}
            if observe_extra:
                db=connect(ctx,ignore)
                try: observed_ignore=bool(db.execute('PRAGMA ignore_check_constraints').fetchone()[0])
                finally: db.close()
                if observed_ignore: changed.add('check')
            if method=='package':rerun=set(CLAIMS) if changed else set()
            else: rerun={k for k in CLAIMS if set(DEPS[k])&changed}
        observed={k:probe(ctx,k,ignore) if k in rerun else values[k] for k in CLAIMS}
        local+=len(rerun);bad=[k for k in CLAIMS if expected[k]!=observed[k]]
        wrong_cases+=bool(bad);decisions+=len(CLAIMS)
        errors.extend((i,k) for k in bad)
        results.append({'case':i,'context':ctx,'ignore_check_constraints':ignore,'rerun':sorted(rerun),'expected':expected,'observed':observed,'errors':bad})
    return dict(source_probes=source_cost,audit_claim_checks=audit_cost,local_probes=local,total_claim_checks=source_cost+audit_cost+local,metadata_comparisons=metadata,wrong_claims=len(errors),wrong_cases=wrong_cases,claims=decisions,corrected_source_claims=corrected,errors=errors,details=results)

def main():
    frozen=(P/'sqlite_transfer_source.json').read_bytes(); package=json.loads(frozen)
    assert package['sqlite_version']==sqlite3.sqlite_version,'version mismatch; regenerate source explicitly'
    corrupt=json.loads(frozen);corrupt['claims']['foreign_key']=not corrupt['claims']['foreign_key']
    out={'sqlite_version':sqlite3.sqlite_version,'source_sha256':hashlib.sha256(frozen).hexdigest(),'cases':len(CASES),'claims_per_case':len(CLAIMS),'method_note':'package = whole-package revalidation; mature_selective and explicit_provenance use equal per-claim dependency information and checks; no claim of actual Basili implementation','scenarios':{}}
    for name,pkg,extra,audit in [('clean_incomplete_context',package,False,True),('clean_expanded_context',package,True,True),('injected_source_error_no_audit',corrupt,True,False),('injected_source_error_with_audit',corrupt,True,True)]:
        methods={m:evaluate(m,pkg,extra,audit) for m in ('fresh','package','mature_selective','explicit_provenance')}
        assert methods['mature_selective']==methods['explicit_provenance']
        assert methods['fresh']['wrong_claims']==0
        out['scenarios'][name]=methods
    assert out['scenarios']['clean_incomplete_context']['explicit_provenance']['wrong_claims']==4
    assert out['scenarios']['clean_expanded_context']['explicit_provenance']['wrong_claims']==0
    assert out['scenarios']['injected_source_error_no_audit']['explicit_provenance']['wrong_claims']>0
    assert out['scenarios']['injected_source_error_with_audit']['explicit_provenance']['wrong_claims']==0
    (P/'sqlite_transfer_benchmark_result.json').write_text(json.dumps(out,indent=2)+'\n')
    for s,ms in out['scenarios'].items():
        print(s, {m:(r['total_claim_checks'],r['wrong_claims'],r['metadata_comparisons']) for m,r in ms.items()})
if __name__=='__main__':main()
