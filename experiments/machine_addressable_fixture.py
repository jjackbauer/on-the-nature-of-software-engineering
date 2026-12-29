#!/usr/bin/env python3
"""Finite Boolean policy, deterministic synthetic comparison. No LLM is invoked."""
import itertools, json
from pathlib import Path
FIELDS = ('verified','disputed','refunded','crossborder','extra_auth','high_value')
STATES = [dict(zip(FIELDS, bits)) for bits in itertools.product((False,True), repeat=len(FIELDS))]
UNIVERSE = set(range(len(STATES)))
def var(x): return ['var',x]
def NOT(x): return ['not',x]
def AND(*x): return ['and',*x]
def OR(*x): return ['or',*x]
def policy(version, fault=None):
    verified,disputed,refunded,crossborder,extra_auth,high_value=map(var,FIELDS)
    refund=NOT(refunded) if version==1 or fault=='stale_refund' else OR(NOT(refunded),AND(extra_auth,NOT(high_value)))
    if fault=='broad_refund': refund=OR(NOT(refunded),extra_auth)
    rules=[verified,NOT(disputed),refund,OR(NOT(crossborder),extra_auth),OR(NOT(high_value),extra_auth)]
    if fault=='bypass_dispute': del rules[1]
    if fault=='bypass_crossborder': del rules[3]
    return AND(*rules)
# Independent explicit rejection table, not derived from AST or conventional implementation.
def oracle(s, version):
    if s['disputed']: return False
    if not s['verified']: return False
    if s['high_value'] and not s['extra_auth']: return False
    if s['crossborder'] and not s['extra_auth']: return False
    if s['refunded']:
        if version==1: return False
        if s['high_value'] or not s['extra_auth']: return False
    return True
# Mature centralized conventional code, no rule duplication required.
def conventional(s, version, fault=None):
    refund_ok = not s['refunded'] or (version==2 and fault!='stale_refund' and s['extra_auth'] and (not s['high_value'] or fault=='broad_refund'))
    return (s['verified'] and (not s['disputed'] or fault=='bypass_dispute') and refund_ok and
            (s['extra_auth'] or (not s['high_value'] and (not s['crossborder'] or fault=='bypass_crossborder'))))
def eval_tree(node,s):
    op,*args=node
    if op=='var': return s[args[0]]
    if op=='not': return not eval_tree(args[0],s)
    if op=='and': return all(eval_tree(a,s) for a in args)
    if op=='or': return any(eval_tree(a,s) for a in args)
    raise ValueError(op)
# Different algorithm: bottom-up truth sets, does not call eval_tree or conventional.
def eval_sets(root):
    work=[(root,False)]; vals={}
    while work:
        node,ready=work.pop(); op,*args=node; key=id(node)
        if op=='var': vals[key]={i for i,s in enumerate(STATES) if s[args[0]]}; continue
        if not ready:
            work.append((node,True)); work.extend((a,False) for a in args); continue
        children=[vals[id(a)] for a in args]
        if op=='not': vals[key]=UNIVERSE-children[0]
        elif op=='and': vals[key]=UNIVERSE.intersection(*children)
        elif op=='or': vals[key]=set().union(*children)
        else: raise ValueError(op)
    return vals[id(root)]
def effects(evaluator):
    return {field: sum(evaluator(s)!=evaluator(dict(s,**{field:not s[field]})) for s in STATES) for field in FIELDS}
def refs(node):
    if node[0]=='var': return {node[1]}
    return set().union(*(refs(a) for a in node[1:]))
def run():
    result={'states':len(STATES),'versions':{},'faults':{},'limits':'Constructed exhaustive truth table, same artifact and stipulated domain, no human/agent or provider trial.'}
    for v in (1,2):
        artifact=json.loads(json.dumps(policy(v)))
        expected=[oracle(s,v) for s in STATES]; tree=[eval_tree(artifact,s) for s in STATES]; conv=[conventional(s,v) for s in STATES]; sets=eval_sets(artifact); successor=[i in sets for i in range(len(STATES))]
        ef=effects(lambda s: eval_tree(artifact,s)); cf=effects(lambda s: conventional(s,v))
        assert tree==conv==successor==expected and ef==cf
        result['versions'][str(v)]={'approvals':sum(expected),'correct':{'tree':64,'set_successor':64,'conventional':64},'counterfactual_queries':len(FIELDS)*len(STATES),'directed_flips_changing_decision':ef,'conventional_same_effects':ef==cf,'syntactic_references':sorted(refs(artifact))}
    for fault in ('bypass_dispute','bypass_crossborder','stale_refund','broad_refund'):
        artifact=json.loads(json.dumps(policy(2,fault))); sets=eval_sets(artifact); tree=[eval_tree(artifact,s) for s in STATES]; successor=[i in sets for i in range(len(STATES))]; expected=[oracle(s,2) for s in STATES]
        result['faults'][fault]={'interpreter_agreements':sum(a==b for a,b in zip(tree,successor)),'incorrect_against_oracle':sum(a!=b for a,b in zip(tree,expected)),'false_approvals':sum(a and not b for a,b in zip(tree,expected)),'false_rejections':sum(b and not a for a,b in zip(tree,expected))}
        conv=[conventional(s,2,fault) for s in STATES]
        result['faults'][fault]['conventional_same_wrong_decisions']=conv==tree
        assert tree==successor==conv and tree!=expected
    result['changed_obligation_cases']=sum(oracle(s,1)!=oracle(s,2) for s in STATES)
    return result
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
