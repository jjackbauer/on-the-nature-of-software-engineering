#!/usr/bin/env python3
"""Local finite domain factory. Scripted replay, optional trusted JSON model adapter.
No generated code executed; local runner itself is NOT sandboxed.
"""
import argparse, copy, hashlib, itertools, json, pathlib, shlex, subprocess, tempfile

FIELDS = ('verified','disputed','cross_border','authorized','high_value','refunded')
STATES = [dict(zip(FIELDS, bits)) for bits in itertools.product((False, True), repeat=len(FIELDS))]
TASKS = [
    'Introduce settlement and refund approval: both require verification, no dispute, and authorization for cross-border payments. Settlement requires not refunded. Refund requires refunded and not high value.',
    'Change refund only: high-value refunds are now allowed if authorized. All other conditions remain.',
    'Change the shared regional guard: authorization is now required for either cross-border or high-value payments. Retain the previous refund and settlement criteria.',
    'Add payout eligibility: same shared verification, dispute and regional guards, and not high value. Existing outputs unchanged.',
    'Refactor the representation without changing any authorized decision. An alias or equivalent formulation is permitted.'
]


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'))


def hash_of(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def oracle(stage, s):
    """Separately specified imperative stipulated criteria, not independent expert."""
    v,d,c,a,h,r = (s[f] for f in FIELDS)
    blocked = not v or d or (c and not a) or (stage >= 3 and h and not a)
    result = {'settle': not blocked and not r,
              'refund': not blocked and r and (not h or (stage >= 2 and a))}
    if stage >= 4:
        result['payout'] = not blocked and not h
    return result


def conventional(stage, s):
    """Mature conventional implementation with factored shared predicate."""
    risk = s['verified'] and not s['disputed']
    regional = s['authorized'] or not (s['cross_border'] or (stage >= 3 and s['high_value']))
    ready = (regional and risk) if stage == 5 else (risk and regional)
    refund_value = not s['high_value'] or (stage >= 2 and s['authorized'])
    values = {'settle': ready and not s['refunded'], 'refund': ready and s['refunded'] and refund_value}
    if stage >= 4:
        values['payout'] = ready and not s['high_value']
    return values


def conventional_key(stage, name):
    # Explicit reviewed versions of the transitive dependencies, not oracle-derived.
    return ['conventional', name, 'risk-v1', 'regional-v2' if stage >= 3 else 'regional-v1',
            ('refund-v2' if stage >= 2 else 'refund-v1') if name == 'refund' else 'local-v1']


def replay(stage, previous):
    """Hand-authored proposals, one task at a time; NOT learned or autonomous."""
    if stage == 1:
        return {'defs': {'risk': ['and','verified',['not','disputed']],
                         'regional': ['or',['not','cross_border'],'authorized'],
                         'ready': ['and','risk','regional']},
                'outputs': {'settle': ['and','ready',['not','refunded']],
                            'refund': ['and','ready','refunded',['not','high_value']]}}
    p = copy.deepcopy(previous)
    if stage == 2:
        p['outputs']['refund'] = ['and','ready','refunded',['or',['not','high_value'],'authorized']]
    elif stage == 3:
        p['defs']['regional'] = ['or',['not',['or','cross_border','high_value']],'authorized']
    elif stage == 4:
        p['outputs']['payout'] = ['and','ready',['not','high_value']]
    elif stage == 5:
        # Deliberately equivalent reordered conjunction: syntax key may miss reuse.
        p['defs']['ready'] = ['and','regional','risk']
    return p


def expand(policy, expr, stack=(), budget=None):
    if budget is None:
        budget = [4096]
    budget[0] -= 1
    if budget[0] < 0 or len(stack) > 32:
        raise ValueError('expression budget exceeded')
    if type(expr) is bool:
        return expr
    if isinstance(expr, str):
        if expr in FIELDS:
            return expr
        if expr in stack or expr not in policy['defs']:
            raise ValueError('cycle or unknown reference: '+expr)
        return expand(policy, policy['defs'][expr], stack+(expr,), budget)
    if not isinstance(expr, list) or len(expr) < 2 or not isinstance(expr[0], str):
        raise ValueError('invalid expression')
    op = expr[0]
    if not ((op == 'not' and len(expr) == 2) or (op in ('and','or') and 3 <= len(expr) <= 9)):
        raise ValueError('invalid operator or arity')
    return [op] + [expand(policy,x,stack+('@',),budget) for x in expr[1:]]


def validate_policy(policy, names):
    if not isinstance(policy, dict) or set(policy) != {'defs','outputs'}:
        raise ValueError('invalid proposal schema')
    defs, outputs = policy['defs'], policy['outputs']
    if not isinstance(defs,dict) or not isinstance(outputs,dict) or set(outputs) != set(names):
        raise ValueError('wrong output names')
    if len(defs)>32 or any(not isinstance(k,str) or not k.isidentifier() or k in FIELDS or k in outputs for k in defs):
        raise ValueError('invalid definitions')
    for name in defs:
        expand(policy, name)
    return {name:expand(policy,expr) for name,expr in outputs.items()}


def normalize(e):
    # Only pure Boolean commutativity; no general equivalence claim.
    if not isinstance(e,list): return e
    children=[normalize(x) for x in e[1:]]
    if e[0] in ('and','or'): children.sort(key=canonical)
    return [e[0],*children]


def evaluate(e,s):
    if type(e) is bool: return e
    if isinstance(e,str): return s[e]
    if e[0]=='not': return not evaluate(e[1],s)
    if e[0]=='and': return all(evaluate(x,s) for x in e[1:])
    return any(evaluate(x,s) for x in e[1:])


def insights(tables):
    flips = {n:{f:sum(t[i]!=t[i^(1<<(len(FIELDS)-j-1))] for i in range(len(STATES)))
                 for j,f in enumerate(FIELDS)} for n,t in tables.items()}
    implications = {a+' -> '+b:all(not x or y for x,y in zip(tables[a],tables[b]))
                    for a,b in itertools.permutations(sorted(tables),2)}
    return {'flips':flips,'implications':implications}


def packet(stage, previous, flat=False):
    return {'task':TASKS[stage-1], 'stage':stage, 'fields':FIELDS,
            'required_outputs':['settle','refund']+(['payout'] if stage>=4 else []),
            'prior_accepted':previous, 'proposal_contract':{
                'schema':{'defs':{'name':'expression'},'outputs':{'output_name':'expression'}},
                'expressions':'Boolean literals, field or definition names, [not,x], [and,x,y,...], [or,x,y,...]. Return JSON only. No code.',
                'representation': 'Flat expressions only; defs must be empty.' if flat else 'Shared definitions may be introduced, removed or revised.',
                'authority':'Propose only; no changes to acceptance criteria.'}}


def request_runner(command, data):
    result = subprocess.run(shlex.split(command), input=json.dumps(data), text=True,
                            capture_output=True, timeout=120, check=True)
    if len(result.stdout)>100000: raise ValueError('proposal too large')
    return json.loads(result.stdout)


def read_state(path):
    return json.loads(path.read_text()) if path.exists() else None


def atomic_write(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False) as f:
        json.dump(data,f,indent=2,sort_keys=True); f.write('\n'); tmp=pathlib.Path(f.name)
    tmp.replace(path)


def advance(path, stage, arm, proposal=None, *, corrupt_cache=False):
    prior = read_state(path)
    if (prior['stage'] if prior else 0) != stage-1:
        raise ValueError('nonsequential task')
    names = ['settle','refund']+(['payout'] if stage>=4 else [])
    expanded = validate_policy(proposal,names) if arm in ('dag','dag_normalized','model_flat','model_dag') else None
    if arm=='model_flat' and proposal['defs']:
        raise ValueError('flat arm cannot introduce shared definitions')
    cache = copy.deepcopy(prior['cache']) if prior and arm!='fresh' else {}
    tables, keys = {}, {}
    fresh = reused = 0
    for name in names:
        expression = expanded[name] if expanded is not None else conventional_key(stage,name)
        if arm in ('dag_normalized','model_flat','model_dag'):
            expression=normalize(expression)
        key = hash_of(['finite-state-v1',FIELDS,expression]); keys[name]=key
        if key in cache:
            t=copy.deepcopy(cache[key]); reused+=1
            if corrupt_cache:
                t[0]=not t[0]; corrupt_cache=False
        else:
            t=[evaluate(expanded[name],s) if expanded is not None else conventional(stage,s)[name] for s in STATES]
            fresh+=len(STATES)
        tables[name]=t
        cache[key]=t
    # Acceptance is never skipped because a cached artifact or proposal claims success.
    errors=sum(tables[n][i]!=oracle(stage,s)[n] for i,s in enumerate(STATES) for n in names)
    report={'stage':stage,'fresh_decision_values':fresh,'reused_tables':reused,
            'assurance_comparisons':len(STATES)*len(names),'errors':errors,'accepted':not errors,
            'insights':insights(tables),'tables_digest':hash_of(tables)}
    if errors: return report
    state={'stage':stage,'representation':proposal,'tables':tables,'keys':keys,'cache':cache,'insights':report['insights']}
    atomic_write(path,state)
    atomic_write(path.with_name(f'{path.stem}-stage-{stage}.json'),state)
    return report


def run(directory, runner=None, flat_runner=None):
    directory=pathlib.Path(directory)
    arms=['fresh','conventional_cached','dag','dag_normalized']
    if runner: arms.append('model_dag')
    if flat_runner: arms.append('model_flat')
    reports={a:[] for a in arms}; attacks={}
    for arm in arms:
        path=directory/arm/'state.json'
        if path.exists(): raise ValueError('choose a fresh output directory')
        for stage in range(1,6):
            prior=read_state(path)
            p=None
            if arm in ('dag','dag_normalized','model_flat','model_dag'):
                cmd=flat_runner if arm=='model_flat' else runner if arm=='model_dag' else None
                try:
                    p=request_runner(cmd,packet(stage,prior,flat=arm=='model_flat')) if cmd else replay(stage,prior['representation'] if prior else None)
                    atomic_write(path.with_name(f'proposal-{stage}.json'),p)
                    validate_policy(p,['settle','refund']+(['payout'] if stage>=4 else []))
                    if arm=='model_flat' and p['defs']: raise ValueError('flat arm cannot introduce shared definitions')
                except (ValueError, subprocess.SubprocessError, OSError) as exc:
                    if not cmd: raise
                    atomic_write(path.with_name(f'runner-failure-{stage}.json'),{'stage':stage,'error':str(exc)})
                    reports[arm].append({'stage':stage,'accepted':False,'errors':0,'fresh_decision_values':0,'reused_tables':0,'assurance_comparisons':0,'failure':str(exc)})
                    break
            if stage==2 and arm in ('dag','dag_normalized'):
                prefix='' if arm=='dag' else 'normalized_'
                baseline=path.read_bytes()
                wrong=copy.deepcopy(p);wrong['defs']['risk']='verified'
                atomic_write(path.with_name('rejected-proposal.json'),wrong)
                r=advance(path,stage,arm,wrong);attacks[prefix+'wrong_shared_rule']={'errors':r['errors'],'rejected':not r['accepted'],'state_unchanged':baseline==path.read_bytes()}
                r=advance(path,stage,arm,p,corrupt_cache=True);attacks[prefix+'corrupt_reused_table']={'errors':r['errors'],'rejected':not r['accepted'],'state_unchanged':baseline==path.read_bytes()}
            r=advance(path,stage,arm,p);reports[arm].append(r)
            if not r['accepted']: break
    totals={a:{k:sum(r[k] for r in rows) for k in ('fresh_decision_values','reused_tables','assurance_comparisons','errors')} for a,rows in reports.items()}
    parity=all(len(rows)==5 and all(r.get('tables_digest')==base['tables_digest'] and r.get('insights')==base['insights'] for r,base in zip(rows,reports['fresh'])) for rows in reports.values())
    result={'mode':'external_runner_plus_scripted_replay' if runner or flat_runner else 'scripted_replay_no_model',
            'states':len(STATES),'tasks':len(TASKS),'reports':reports,'totals':totals,'fault_injections':attacks,'full_query_parity':parity}
    atomic_write(directory/'results.json',result)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',required=True);parser.add_argument('--runner',help='trusted local stdin JSON to stdout JSON adapter, revisable DAG model arm');parser.add_argument('--flat-runner',help='same contract, flat model arm');args=parser.parse_args()
    result=run(args.out,args.runner,args.flat_runner);print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
