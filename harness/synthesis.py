#!/usr/bin/env python3
"""Proposal-only successor harness. Structural checks do not certify intellectual quality."""
import argparse, datetime, hashlib, json, pathlib, shlex, subprocess, sys
import book, inquiry
ROOT=book.ROOT
ROLES={
'philosopher':'Challenge originality and logical coherence. Steelman a mature composite rival; propose a stronger formulation and a case distinguishing it.',
'materialist':'Trace actual resources, property, income and decision rights. Offer an alternative causal mechanism; distinguish an incentive from a material obstruction.',
'dialectician':'Identify a transformed condition, warrant defeated, and successor contradiction. Offer a non-dialectical rival and a counterexample to inevitable progress.',
'engineer':'Challenge feasibility with a mature conventional solution, full transition and assurance obligations. Propose a viable comparator.',
'epistemologist':'Distinguish correctness, discovery, transfer, understanding and consciousness. Propose a discriminating observation and a stronger account of knowledge.',
'editor':'Remove repetitive hedges and make the strongest warranted consequence explicit. Propose a shorter passage without erasing a real objection.',
'methodologist':'Compare the harness with direct inquiry; identify meaningful delta, costs and when to retire the method. Propose a smaller workflow.'}
CLASSES={'conceptual','deductive','historical_hypothesis','observed_empirical','apparatus_verification'}
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def packet(pid):
    return book.packet(inquiry.graph()[pid]['chapter'])+'\n\n'+book.read('synthesis/PHASE.md')+'\n\n'+book.read('synthesis/README.md')
def validate(r, g, read):
    err=[]
    def need(b,msg):
        if not b:err.append(msg)
    for k in ('cycle','baseline_commit','problem','incumbent','alternative','defeat','decision','delta','rival','rival_verdict','limits','stop','harness_disposition','review_mode'):
        need(isinstance(r.get(k),str) and bool(r[k].strip()),'missing '+k)
    targets=r.get('targets',[]);need(bool(targets) and set(targets)<=set(g),'invalid targets')
    need(r.get('evidence_class') in CLASSES,'invalid evidence class')
    need(r.get('outcome') in {'integrated','no_change','deferred','rejected'},'invalid outcome')
    need(r.get('harness_disposition') in {'retain','revise','retire'},'invalid harness disposition')
    need(r.get('review_mode') in {'same_model_manual','separate_invocations_unverified','external_independent_documented'},'invalid review mode')
    if r.get('review_mode')=='external_independent_documented':need(bool(r.get('external_review_provenance')),'missing external provenance')
    need(r.get('frozen_sha256')==sha(r.get('problem','')+'\n'+r.get('incumbent','')+'\n'+r.get('defeat','')),'frozen problem mismatch')
    reviews=r.get('reviews',{});need(set(reviews)==set(ROLES),'missing adversarial perspectives')
    for k,v in reviews.items():
        need(isinstance(v,dict) and all(isinstance(v.get(x),str) and v[x].strip() for x in ('attack','alternative','discriminator','disposition')),f'incomplete {k} review')
    anchors=r.get('anchors',[]);need(bool(anchors)==(r.get('outcome')=='integrated'),'integration/anchor mismatch')
    for a in anchors:
        p=pathlib.PurePosixPath(a.get('path',''));valid=not p.is_absolute() and '..' not in p.parts and p.parts[:2]==('manuscript','chapters') and p.suffix=='.md';need(valid,'invalid anchor path')
        if valid:
            try:need(bool(a.get('text')) and a['text'] in read(str(p)),'missing anchor')
            except OSError:err.append('unreadable anchor')
    if r.get('evidence_class')=='observed_empirical':need(bool(r.get('empirical_provenance')),'empirical provenance absent')
    need(not r.get('self_certifies',False),'self-certification prohibited')
    return err

def check():
    errs=[];seen=set();g=inquiry.graph()
    for p in sorted((ROOT/'synthesis/cycles').glob('*.json')):
        r=json.loads(p.read_text());cid=r.get('cycle');errs.extend(f'{cid}: {e}' for e in validate(r,g,book.read))
        if cid in seen:errs.append('duplicate cycle '+str(cid))
        seen.add(cid)
        if subprocess.run(['git','cat-file','-e',str(r.get('baseline_commit'))+'^{commit}'],cwd=ROOT,capture_output=True).returncode:errs.append('unknown baseline '+str(cid))
        if not any(x['id']==cid for x in inquiry.records()):errs.append('missing inherited inquiry '+str(cid))
    for e in errs:print('ERROR:',e)
    print(f'Synthesis record integrity: {"FAIL" if errs or not seen else "PASS"} ({len(seen)} records); no semantic, novelty or release certification.')
    return bool(seen) and not errs

def propose(pid,runner,overrides):
    if not (book.check() and inquiry.check() and check()):raise SystemExit(1)
    base=packet(pid);path=ROOT/'runs'/('synthesis-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'));path.mkdir(parents=True)
    commands=dict(s.split('=',1) for s in overrides)
    if set(commands)-set(ROLES):raise SystemExit('Unknown role override')
    if any(not commands.get(k,runner) for k in ROLES):raise SystemExit('Missing runner')
    (path/'packet.md').write_text(base);(path/'provenance.json').write_text(json.dumps({'baseline':subprocess.check_output(['git','rev-parse','HEAD'],text=True,cwd=ROOT).strip(),'packet_sha256':sha(base),'review_mode':'separate_invocations_unverified','roles':list(ROLES)},indent=2))
    for name,task in ROLES.items():
        try:
            p=subprocess.run(shlex.split(commands.get(name,runner)),input=base+'\nROLE: '+task+'\nReturn attack, stronger alternative, discriminator, recommended disposition. Do not certify or edit.',text=True,capture_output=True,cwd=path,timeout=600)
            (path/f'{name}.md').write_text(p.stdout);(path/f'{name}.stderr').write_text(p.stderr)
            if p.returncode or not p.stdout.strip():raise RuntimeError('empty or failed response')
        except (RuntimeError,subprocess.TimeoutExpired,OSError) as e:
            (path/f'{name}.failure').write_text(str(e));raise SystemExit(f'Runner failed; inspect {path}')
    print(f'Proposals only: {path}; independence not verified.')
if __name__=='__main__':
    p=argparse.ArgumentParser();s=p.add_subparsers(dest='cmd',required=True);s.add_parser('check');q=s.add_parser('packet');q.add_argument('pid');q=s.add_parser('propose');q.add_argument('pid');q.add_argument('--runner');q.add_argument('--role-runner',action='append',default=[]);a=p.parse_args()
    if a.cmd=='check':sys.exit(0 if check() else 1)
    if a.cmd=='packet':print(packet(a.pid))
    if a.cmd=='propose':propose(a.pid,a.runner,a.role_runner)
