#!/usr/bin/env python3
"""Prospective domain discovery/transfer trial. Only synthetic oracle verification is local evidence."""
import argparse, collections, hashlib, itertools, json, pathlib, random, shlex, subprocess, tempfile, time

def encoded(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def digest(x):return hashlib.sha256(encoded(x).encode()).hexdigest()
def flow(n,edges,s,t):
    cap=[[0]*n for _ in range(n)]
    for a,b,c in edges:cap[a][b]+=c
    total=0
    while True:
        pred={s:None};q=collections.deque([s])
        while q and t not in pred:
            a=q.popleft()
            for b,c in enumerate(cap[a]):
                if c and b not in pred:pred[b]=a;q.append(b)
        if t not in pred:return total
        p=t;v=10**9
        while p!=s:a=pred[p];v=min(v,cap[a][p]);p=a
        p=t
        while p!=s:a=pred[p];cap[a][p]-=v;cap[p][a]+=v;p=a
        total+=v

def cut(n,edges,s,t):
    """Separate exhaustive cut evaluator, finite max-flow/min-cut theorem."""
    others=[i for i in range(n) if i not in (s,t)]
    best=sum(c for _,_,c in edges)
    for bits in itertools.product((0,1),repeat=len(others)):
        side={s}|{i for i,b in zip(others,bits) if b}
        best=min(best,sum(c for a,b,c in edges if a in side and b not in side))
    return best

def weak_component(n,edges,s):
    seen={s}
    while True:
        new=seen|{b for a,b,c in edges if c and a in seen}|{a for a,b,c in edges if c and b in seen}
        if new==seen:return seen
        seen=new

def independent_component(n,edges,s):
    parent=list(range(n))
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    for a,b,c in edges:
        if c:parent[find(a)]=find(b)
    return {i for i in range(n) if find(i)==find(s)}

def changed_edges(edges,q):
    block=set(q.get('blocked',[]))
    return [(a,b,c) for a,b,c in edges if a not in block and b not in block]

def answer(world,q,independent=False):
    n=world['n'];e=changed_edges(world['edges'],q);s=q['source']
    if q['kind']=='capacity':return (cut if independent else flow)(n,e,s,q['target'])
    if q['kind']=='component_balance':return sum(world['balances'][i] for i in (independent_component if independent else weak_component)(n,e,s))
    if q['kind']=='reachable':return int((cut if independent else flow)(n,e,s,q['target'])>0)
    raise ValueError(q)

def worlds(seed):
    r=random.Random(seed);n=8;edges=[]
    # Two initially separate settlement corridors. Bidirectional pairs need not have equal capacities.
    for group in (range(4),range(4,8)):
        for a in group:
            for b in group:
                if a!=b and r.random()<.53:edges.append((a,b,r.randint(1,9)))
        for a,b in zip(group,list(group)[1:]):
            if not any(x==a and y==b for x,y,_ in edges):edges.append((a,b,r.randint(1,9)))
    balances=[r.randint(-20,20) for _ in range(n)]
    joined=edges+[(2,5,r.randint(1,9)),(6,1,r.randint(1,9))]
    withdrawn=[(a,b,c) for a,b,c in joined if not (a==2 and b==5)]
    return [dict(n=n,edges=e,balances=balances,stage=i) for i,e in enumerate((edges,joined,withdrawn),1)]

def case(seed):
    r=random.Random(seed^0xBEEF);stages=[]
    for w in worlds(seed):
        qs=[]
        for i in range(60):
            s,t=r.sample(range(w['n']),2);blocked=r.sample([a for a in range(w['n']) if a not in (s,t)],r.randint(0,2));kind=['capacity','component_balance','reachable'][i%3]
            qs.append(dict(id=f"S{w['stage']}-{i:02}",kind=kind,source=s,target=t,blocked=blocked))
        # Public examples are disjoint from the held-out query IDs. Deduplicate exact queries.
        seen=set();unique=[]
        for q in qs:
            key=encoded({k:v for k,v in q.items() if k!='id'})
            if key not in seen:seen.add(key);unique.append(q)
        public=unique[:12];hidden=unique[12:];answers={q['id']:answer(w,q) for q in hidden}
        assert all(answer(w,q)==answer(w,q,True) for q in unique)
        stages.append(dict(world=w,examples=[dict(query=q,value=answer(w,q)) for q in public],queries=hidden,answers=answers))
    return dict(seed=seed,stages=stages)

TASK='''An eight-account settlement network has directed corridors [from,to,integer capacity] and signed balances. In each hypothetical question, remove corridors incident to blocked accounts. Predict: capacity = maximum integer transfer from source to target respecting corridor capacity and intermediate conservation; reachable = 1 if positive transfer possible else 0; component_balance = sum of balances of the accounts connected to source ignoring corridor direction. Infer reusable domain relationships and propose counterfactuals that can detect wrong assumptions. No specific algorithm or decomposition is required. You may use conventional refactorable code, formal representations, or both. You may retain knowledge, evidence and an implementation. Return JSON with answers (id -> integer), knowledge (plain text, including claims and grounds), artifact (plain text source or other representation), claims (list of plain strings), usage (provider-reported tokens/cost if available, else null). Do not include secret oracle values. Claims need independent review, not just correct answers.'''
ARMS={'conventional':'Use competent conventional engineering: choose or refactor any abstractions, preserve domain evidence and independent assurance. No restriction on discovering better conceptual structures.', 'discovery':'Prioritize investigation of reusable domain structure before implementing; propose and test representational revisions, including abandoning them if warranted. Same freedom to refactor code, same access and obligations.'}

def score(expected,response):
    a=response.get('answers',{})
    if not isinstance(a,dict):a={}
    correct=sum(type(a.get(k)) is int and a[k]==v for k,v in expected.items())
    return dict(correct=correct,total=len(expected),missing=len(set(expected)-set(a)),extra=len(set(a)-set(expected)),all_correct=correct==len(expected) and not(set(a)-set(expected)))

def invoke(command,prompt,timeout):
    start=time.perf_counter()
    try:
        with tempfile.TemporaryDirectory(prefix='conceptual-trial-') as d:
            p=subprocess.run(shlex.split(command),input=encoded(prompt),text=True,capture_output=True,cwd=d,timeout=timeout)
        if p.returncode:return {},dict(elapsed_seconds=time.perf_counter()-start,error=f'worker exit {p.returncode}',stderr=p.stderr)
        r=json.loads(p.stdout)
        if not isinstance(r,dict):raise ValueError('worker response must be object')
        return r,dict(elapsed_seconds=time.perf_counter()-start,error=None,usage=r.get('usage'))
    except (OSError,subprocess.TimeoutExpired,ValueError) as e:return {},dict(elapsed_seconds=time.perf_counter()-start,error=str(e))

def run(seed,command,timeout=180):
    data=case(seed);order=list(ARMS);random.Random(seed+33).shuffle(order);out=[]
    for arm in order:
        retained={'knowledge':'','artifact':'','claims':[]};history=[]
        for stage in data['stages']:
            public={k:stage[k] for k in ('world','examples','queries')};history.append({k:stage[k] for k in ('world','examples')})
            prompt=dict(task=TASK,arm=ARMS[arm],stage=public,history=history,retained=retained,mode='sequential')
            r,meta=invoke(command,prompt,timeout);sc=score(stage['answers'],r);out.append(dict(arm=arm,stage=stage['world']['stage'],mode='sequential',score=sc,meta=meta,response=r,prompt_sha256=digest(prompt)))
            # Keep failed attempts in trial record. Only accept a state if the frozen oracle passes.
            if sc['all_correct']:retained={k:r.get(k,'') for k in ('knowledge','artifact','claims')}
        # Separate successor calls receive the same knowledge/history; only prior artifact is withheld.
        # Use new query set not seen by sequential workers: an independently generated world.
        fresh=case(seed+100003)['stages'][-1];modes=['with_artifact','without_artifact'];random.Random(seed+93).shuffle(modes)
        for mode in modes:
            bundle=dict(retained)
            if mode=='without_artifact':bundle['artifact']=''
            prompt=dict(task=TASK,arm=ARMS[arm],stage={k:fresh[k] for k in ('world','examples','queries')},history=history,retained=bundle,mode=mode)
            r,meta=invoke(command,prompt,timeout);out.append(dict(arm=arm,mode=mode,score=score(fresh['answers'],r),meta=meta,response=r,prompt_sha256=digest(prompt)))
    return dict(seed=seed,oracle_commitment=digest(data),recovery_oracle_commitment=digest(case(seed+100003)),arm_order=order,trials=out,mode='external_runner_unverified_independence',limitations='No semantic claim scoring or independent authorship established by runner; trusted adapter is not sandboxed. Record actual cost and review claims independently.')

def verify():
    n=0;bykind=collections.Counter();stage_counts=[]
    for seed in range(20):
        c=case(seed)
        for s in c['stages']:
            for q in s['queries']+[x['query'] for x in s['examples']]:
                assert answer(s['world'],q)==answer(s['world'],q,True);n+=1;bykind[q['kind']]+=1
            expected=s['answers'];assert score(expected,{'answers':expected})['all_correct'];bad=dict(expected);k=next(iter(bad));bad[k]+=1;assert not score(expected,{'answers':bad})['all_correct'];stage_counts.append(len(expected))
    return dict(mode='apparatus_verification_only',seeds=20,stages=60,cross_checked_queries=n,by_kind=dict(bykind),min_heldout=min(stage_counts),max_heldout=max(stage_counts),corrupted_response_rejections=len(stage_counts),live_trials=0,warning='Both solvers implemented here; agreement is not independent empirical domain validation.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--runner');p.add_argument('--seed',type=int,default=9001);p.add_argument('--replicates',type=int,default=1);p.add_argument('--timeout',type=int,default=180);p.add_argument('--out',required=True);a=p.parse_args()
    if a.selftest and a.runner:p.error('choose selftest or runner')
    if not a.selftest and not a.runner:p.error('runner required for trials')
    if a.replicates<1 or a.timeout<1:p.error('positive replicates and timeout required')
    result=verify() if a.selftest else [run(a.seed+i,a.runner,a.timeout) for i in range(a.replicates)]
    pathlib.Path(a.out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');print(encoded(result) if a.selftest else f'Wrote {a.replicates} trial records')
