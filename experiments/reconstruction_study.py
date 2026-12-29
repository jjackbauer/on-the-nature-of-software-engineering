#!/usr/bin/env python3
"""Preregistered finite comparison. No generated Python is executed; trusted runner is not a sandbox."""
import argparse, ast, copy, hashlib, json, pathlib, random, time
from cumulative_factory import FIELDS, STATES, validate_policy, evaluate, canonical, atomic_write
from worker_trial import load_case, call

ARMS = ('fixed_graph', 'revisable_graph', 'python_functions')
ROOT = pathlib.Path(__file__).parent

class PureFunctions:
    """A deliberately bounded Python subset: pure Boolean functions, parameters, helper calls.
    It admits ordinary shared functions but is not a general-purpose Python runtime.
    """
    def __init__(self, source, outputs):
        if not isinstance(source, str) or len(source)>24000: raise ValueError('invalid source size')
        try: tree=ast.parse(source)
        except (SyntaxError, RecursionError) as e: raise ValueError('invalid Python syntax') from e
        if sum(1 for _ in ast.walk(tree))>1800 or not 1<=len(tree.body)<=48: raise ValueError('source bound exceeded')
        self.functions={}
        for f in tree.body:
            if not isinstance(f,ast.FunctionDef) or f.decorator_list or f.returns or getattr(f,'type_params',[]): raise ValueError('pure functions only')
            a=f.args
            if a.posonlyargs or a.kwonlyargs or a.vararg or a.kwarg or a.defaults or any(x.annotation for x in a.args): raise ValueError('plain parameters only')
            args=[x.arg for x in a.args]
            if f.name in self.functions or f.name.startswith('_') or len(args)!=len(set(args)): raise ValueError('invalid function name or parameters')
            if len(f.body)!=1 or not isinstance(f.body[0],ast.Return) or f.body[0].value is None: raise ValueError('one return expression required')
            self.functions[f.name]=(args,f.body[0].value)
        for name in outputs:
            if name not in self.functions or self.functions[name][0]!=list(FIELDS): raise ValueError('output signature must list all fields in order')
        deps={name:set() for name in self.functions}
        def validate(n,params,owner,depth=0):
            if depth>32: raise ValueError('expression too deep')
            if isinstance(n,ast.Constant) and type(n.value) is bool: return
            if isinstance(n,ast.Name) and n.id in params: return
            if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.Not): children=[n.operand]
            elif isinstance(n,ast.BoolOp) and isinstance(n.op,(ast.And,ast.Or)): children=n.values
            elif isinstance(n,ast.IfExp): children=[n.test,n.body,n.orelse]
            elif isinstance(n,ast.Compare) and len(n.ops)==1 and isinstance(n.ops[0],(ast.Eq,ast.NotEq)): children=[n.left,*n.comparators]
            elif isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in self.functions and not n.keywords and len(n.args)==len(self.functions[n.func.id][0]):
                deps[owner].add(n.func.id); children=n.args
            else: raise ValueError('unsupported expression')
            for c in children: validate(c,params,owner,depth+1)
        for name,(args,body) in self.functions.items(): validate(body,set(args),name)
        def visit(n,path,done):
            if n in path: raise ValueError('recursive functions forbidden')
            if n not in done:
                for d in deps[n]: visit(d,path|{n},done)
                done.add(n)
        done=set()
        for name in deps: visit(name,set(),done)
    def decision(self,name,state):
        steps=0
        def run(n,env):
            nonlocal steps
            steps+=1
            if steps>20000: raise ValueError('evaluation bound exceeded')
            if isinstance(n,ast.Constant): return n.value
            if isinstance(n,ast.Name): return env[n.id]
            if isinstance(n,ast.UnaryOp): return not run(n.operand,env)
            if isinstance(n,ast.BoolOp): return (all if isinstance(n.op,ast.And) else any)(run(x,env) for x in n.values)
            if isinstance(n,ast.IfExp): return run(n.body if run(n.test,env) else n.orelse,env)
            if isinstance(n,ast.Compare):
                eq=run(n.left,env)==run(n.comparators[0],env)
                return eq if isinstance(n.ops[0],ast.Eq) else not eq
            args,body=self.functions[n.func.id]
            return run(body,dict(zip(args,[run(x,env) for x in n.args])))
        args,body=self.functions[name]
        return run(body,{x:state[x] for x in args})

def assess(p, task, rows, arm, prior=None):
    if not isinstance(p,dict): raise ValueError('proposal must be object')
    if arm=='python_functions':
        if set(p)!={'source'}: raise ValueError('expected source only')
        program=PureFunctions(p['source'],task['outputs']); decide=program.decision
    elif arm in ARMS:
        if arm=='fixed_graph' and prior is not None and p.get('defs')!=prior['defs']: raise ValueError('initial helper definitions are frozen')
        expanded=validate_policy(p,task['outputs']); decide=lambda n,s:evaluate(expanded[n],s)
    else: raise ValueError('unknown arm')
    return sum(decide(n,s)!=r[n] for s,r in zip(STATES,rows) for n in task['outputs'])

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def freeze(public, oracle, *, seed, repetitions, attempts, max_tokens, timeout, recovery):
    if min(repetitions,attempts,max_tokens,timeout)<1: raise ValueError('positive study budgets required')
    if public.name==oracle.name: raise ValueError('distinct public and oracle basenames required')
    manifest={public.name:digest(public),oracle.name:digest(oracle)}
    load_case(public,oracle,manifest)
    return {'schema':1,'files':manifest,'seed':seed,'repetitions':repetitions,'attempts':attempts,'max_output_tokens_requested':max_tokens,'timeout_seconds_per_attempt':timeout,'recovery':recovery,'arms':list(ARMS),'primary_outcome':'all sequential stages accepted within attempt cap; incomplete arms retained','recovery_outcome':'final obligation restored without original artifact versus with artifact; conditional on completed sequence','resource_outcomes':'provider-reported usage and elapsed time; missing usage is unknown, request limits are not enforced token budgets'}

def make_packet(arm,task,history,prior,attempt,rejection,budget,phase):
    contract=('Return {"source": "..."} containing pure Python Boolean functions. Each required output must accept all six fields in the supplied order. Helpers can take any named Boolean parameters. One return expression per function; Boolean literals, and/or/not, ternary, ==/!=, and acyclic helper calls only.' if arm=='python_functions' else 'Return {"defs": {}, "outputs": {}} using Boolean literals, field or helper names, ["not",x], ["and",x,y,...], ["or",x,y,...]. '+('Keep prior helper definitions unchanged if a prior artifact is supplied.' if arm=='fixed_graph' and phase=='maintenance' else 'You may freely refactor helper definitions.'))
    return {'arm':arm,'phase':phase,'task':task['task'],'public_history':copy.deepcopy(history),'required_outputs':task['outputs'],'fields':list(FIELDS),'prior_accepted':copy.deepcopy(prior),'attempt':attempt,'previous_rejection_count':rejection,'max_output_tokens':budget,'contract':contract}

def run(tasks,truth,plan,invoke,checkpoint=None,mode='external runner; independence unverified'):
    rng=random.Random(plan['seed']); result={'mode':mode,'plan':copy.deepcopy(plan),'blocks':[]}
    def save():
        if checkpoint: atomic_write(checkpoint,result)
    def phase(arm,task,rows,history,prior,label):
        log=[]; rejection=None
        for j in range(1,plan['attempts']+1):
            pkt=make_packet(arm,task,history,prior,j,rejection,plan['max_output_tokens_requested'],label)
            p,usage,elapsed,details=invoke(pkt,plan['timeout_seconds_per_attempt'])
            entry={'packet':pkt,'proposal':p,'usage_reported':usage,'wall_seconds':elapsed,'details':details,'accepted':False};log.append(entry)
            try:
                rejection=assess(p,task,rows,arm,prior if label=='maintenance' else None);entry['wrong_decisions']=rejection;entry['comparisons']=len(STATES)*len(task['outputs']);entry['accepted']=rejection==0
            except (ValueError,TypeError,KeyError,RecursionError) as e: entry['validation_error']=str(e);rejection=None
            if entry['accepted']: return {'accepted':True,'artifact':copy.deepcopy(p),'attempts':log}
        return {'accepted':False,'artifact':None,'attempts':log}
    for b in range(plan['repetitions']):
        order=list(ARMS);rng.shuffle(order);block={'block':b+1,'arm_order':order,'arms':{}};result['blocks'].append(block)
        for arm in order:
            prior=None; item={'stages':[],'completed':False,'recovery':{}};block['arms'][arm]=item
            for i,(task,rows) in enumerate(zip(tasks,truth)):
                stage=phase(arm,task,rows,tasks[:i+1],prior,'maintenance');item['stages'].append(stage);save()
                if not stage['accepted']:break
                prior=stage['artifact']
            item['completed']=len(item['stages'])==len(tasks) and item['stages'][-1]['accepted'];save()
            if item['completed'] and plan['recovery']:
                order2=['with_artifact','without_artifact'];rng.shuffle(order2);item['recovery_order']=order2
                for label in order2:
                    item['recovery'][label]=phase(arm,tasks[-1],truth[-1],tasks,prior if label=='with_artifact' else None,label);save()
    result['summary']=summarize(result);save();return result

def summarize(result):
    summary={}
    for arm in ARMS:
        items=[b['arms'][arm] for b in result['blocks'] if arm in b['arms']]
        entries=[e for x in items for s in x['stages'] for e in s['attempts']]
        recovery={}
        for label in ('with_artifact','without_artifact'):
            phases=[x['recovery'][label] for x in items if label in x['recovery']]
            recovery[label]={'accepted':sum(s['accepted'] for s in phases),'attempted':len(phases)}
        usage=[]
        for e in entries:
            u=e.get('usage_reported'); u=u.get('provider_usage') if isinstance(u,dict) else None
            total=u.get('total_tokens') if isinstance(u,dict) else None
            if type(total) is int and total>=0: usage.append(total)
        summary[arm]={'completed':sum(x['completed'] for x in items),'blocks':len(items),'maintenance_attempts':len(entries),'usage_entries':len(usage),'reported_total_tokens':sum(usage) if entries and len(usage)==len(entries) else None,'recovery':recovery}
    return summary

def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
    for name in ('freeze','run'):
        s=sub.add_parser(name);s.add_argument('--public',type=pathlib.Path,required=True);s.add_argument('--oracle',type=pathlib.Path,required=True);s.add_argument('--plan',type=pathlib.Path,required=True)
        if name=='freeze':
            s.add_argument('--seed',type=int,default=120);s.add_argument('--repetitions',type=int,default=10);s.add_argument('--attempts',type=int,default=2);s.add_argument('--max-tokens',type=int,default=2048);s.add_argument('--timeout',type=int,default=120);s.add_argument('--recovery',action='store_true')
        else:s.add_argument('--runner',required=True);s.add_argument('--out',type=pathlib.Path,required=True);s.add_argument('--plan-sha256',required=True)
    a=p.parse_args()
    if a.cmd=='freeze':
        if a.plan.exists():p.error('plan already exists')
        atomic_write(a.plan,freeze(a.public,a.oracle,seed=a.seed,repetitions=a.repetitions,attempts=a.attempts,max_tokens=a.max_tokens,timeout=a.timeout,recovery=a.recovery));print(digest(a.plan));return
    if a.out.exists():p.error('result already exists')
    if digest(a.plan)!=a.plan_sha256:p.error('plan digest mismatch')
    plan=json.loads(a.plan.read_text());t,o=load_case(a.public,a.oracle,plan['files'])
    if plan!=freeze(a.public,a.oracle,seed=plan['seed'],repetitions=plan['repetitions'],attempts=plan['attempts'],max_tokens=plan['max_output_tokens_requested'],timeout=plan['timeout_seconds_per_attempt'],recovery=plan['recovery']):p.error('invalid plan')
    run(t,o,plan,lambda pkt,timeout:call(a.runner,pkt,timeout),checkpoint=a.out)
if __name__=='__main__':main()
