#!/usr/bin/env python3
"""Consequence review overlay: record integrity only, not semantic approval."""
import argparse, json, pathlib, subprocess, sys
import book, inquiry
ROOT=book.ROOT
TYPES={'refutation':{'abandon','reformulate'},'scope':{'limit','reformulate','abandon'},'resistance':{'defend'},'gap':{'defer','limit','abandon'}}
EVIDENCE={'deductive','conceptual','historical_analogy','hypothesis','empirical'}
OUTCOMES={'retained','qualified','rejected','deferred'}

def validate(record, g, read_text):
    errors=[]
    def require(v,msg):
        if not v: errors.append(msg)
    require(record.get('cycle') and record.get('baseline_commit'),'missing provenance')
    cs=record.get('consequences',[]); require(bool(cs),'no consequences')
    ids=[c.get('id') for c in cs]; require(None not in ids and len(ids)==len(set(ids)),'missing/duplicate IDs')
    for c in cs:
        prefix=str(c.get('id'))+': '
        for k in ('frozen','premises','decision','rival','defeat','final_claim'):
            require(isinstance(c.get(k),str) and bool(c[k].strip()),prefix+'missing '+k)
        require(bool(c.get('targets')) and set(c['targets'])<=set(g),prefix+'invalid targets')
        require(c.get('evidence_class') in EVIDENCE,prefix+'invalid evidence class')
        require(c.get('outcome') in OUTCOMES,prefix+'invalid outcome')
        obs=c.get('objections',[]); require(bool(obs),prefix+'no objections')
        for o in obs:
            require(o.get('disposition') in TYPES.get(o.get('kind'),set()),prefix+'inconsistent objection disposition')
            require(bool(o.get('attack')) and bool(o.get('reason')),prefix+'unreasoned objection')
        if any(o.get('disposition')=='abandon' for o in obs):require(c.get('outcome')=='rejected',prefix+'abandoned inference retained')
        if any(o.get('disposition') in {'limit','reformulate'} for o in obs):require(c.get('outcome')!='retained',prefix+'scope change hidden')
        if any(o.get('disposition')=='defer' for o in obs):require(c.get('outcome') in {'deferred','rejected'},prefix+'unresolved material gap integrated')
        anchors=c.get('anchors',[])
        if c.get('outcome') in {'retained','qualified'}:
            require(bool(anchors),prefix+'missing manuscript integration')
            for a in anchors:
                p=pathlib.PurePosixPath(a.get('path',''))
                valid=not p.is_absolute() and '..' not in p.parts and p.parts[:2]==('manuscript','chapters') and p.suffix=='.md'
                require(valid,prefix+'invalid anchor path')
                if valid:
                    try: require(bool(a.get('text')) and a['text'] in read_text(str(p)),prefix+'missing integration anchor')
                    except OSError: errors.append(prefix+'unreadable anchor')
        else: require(not anchors,prefix+'rejected/deferred inference integrated')
    return errors

def check():
    g=inquiry.graph(); errors=[]; ids=set()
    for p in sorted((ROOT/'consequence/cycles').glob('*.json')):
        r=json.loads(p.read_text()); cid=r.get('cycle');
        if cid in ids:errors.append('duplicate cycle '+str(cid))
        ids.add(cid)
        errors.extend(validate(r,g,book.read))
        if subprocess.run(['git','cat-file','-e',str(r.get('baseline_commit'))+'^{commit}'],cwd=ROOT,capture_output=True).returncode:errors.append('unknown baseline '+str(cid))
        if not any(x['id']==cid for x in inquiry.records()):errors.append('missing inherited cycle '+str(cid))
    if not ids: errors.append('no cycle records')
    for e in errors:print('ERROR:',e)
    print(f'Consequence checks: {"FAIL" if errors else "PASS"} ({len(ids)} cycles). Semantic correctness NOT certified.')
    return not errors

if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True);s.add_parser('check');q=s.add_parser('packet');q.add_argument('proposition');a=p.parse_args()
    if a.cmd=='check':sys.exit(0 if check() else 1)
    print(inquiry.packet(a.proposition)+'\n\nCONSEQUENCE PROTOCOL\n'+book.read('consequence/README.md'))
