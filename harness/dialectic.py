#!/usr/bin/env python3
"""Validate reflexive transformation records, not their semantic truth."""
import argparse, json, subprocess, sys
import book, inquiry
ROOT = book.ROOT
FIELDS = ('end','historical_warrant','intervention','changed_condition','mechanism','tension','competing_tension','causal_rival','retained_obligation','successor_tension','discriminator','rival','stopping_condition','authority','recovery')
OUTCOMES = {'retain','revise','retire','defer'}

def validate(r, inherited, consequences):
    errors = []
    def need(ok, msg):
        if not ok: errors.append(msg)
    cid = r.get('cycle')
    need(cid in inherited and cid in consequences, 'missing inherited inquiry/consequence record')
    for k in FIELDS:
        need(isinstance(r.get(k),str) and bool(r[k].strip()), 'missing '+k)
    need(r.get('evidence_class') in {'conceptual','constructed','historical','empirical'}, 'invalid evidence class')
    need(r.get('causal_status') in {'stipulated','hypothesis','documented'}, 'invalid causal status')
    if r.get('evidence_class') in {'conceptual','constructed'}:
        need(r.get('causal_status')!='documented', 'constructed claim presented as documented causality')
    choices = r.get('alternatives',{})
    need(isinstance(choices,dict) and set(choices)=={'retain','revise','retire'} and all(isinstance(v,str) and v.strip() for v in choices.values()), 'missing alternative')
    need(r.get('outcome') in OUTCOMES, 'invalid disposition')
    need(isinstance(r.get('verdict'),str) and bool(r['verdict'].strip()), 'missing verdict')
    if r.get('evaluator_change') is True:
        for k in ('previous_criterion','independent_challenge','approval_boundary'):
            need(isinstance(r.get(k),str) and bool(r[k].strip()), 'missing evaluator safeguard '+k)
        need(r.get('self_certified') is False, 'evaluator self-certification forbidden')
    need(type(r.get('evaluator_change')) is bool, 'missing evaluator-change flag')
    if cid in inherited and cid in consequences:
        need(r.get('baseline_commit')==inherited[cid].get('baseline_commit')==consequences[cid].get('baseline_commit'), 'baseline mismatch')
    return errors

def check():
    ir={x['id']:x for x in inquiry.records()}
    cr={x['cycle']:x for p in (ROOT/'consequence/cycles').glob('*.json') for x in [json.loads(p.read_text())]}
    errs=[]; seen=set()
    for p in sorted((ROOT/'dialectic/cycles').glob('*.json')):
        r=json.loads(p.read_text()); cid=r.get('cycle')
        if cid in seen: errs.append('duplicate '+str(cid))
        seen.add(cid); errs.extend(f'{cid}: {e}' for e in validate(r,ir,cr))
    if not seen: errs.append('no records')
    for e in errs: print('ERROR:',e)
    print(f'Dialectic checks: {"FAIL" if errs else "PASS"} ({len(seen)} cycles). Semantic/causal warrant NOT certified.')
    return not errs

if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True); s.add_parser('check'); q=s.add_parser('packet'); q.add_argument('proposition'); a=p.parse_args()
    if a.cmd=='check': sys.exit(0 if check() else 1)
    print(inquiry.packet(a.proposition)+'\n\nCONSEQUENCE PROTOCOL\n'+book.read('consequence/README.md')+'\n\nDIALECTIC PROTOCOL\n'+book.read('dialectic/README.md'))
