"""Finite worker comparison, local orchestration only. Not a sandbox."""
import argparse, copy, hashlib, json, pathlib, random, shlex, subprocess, time
from cumulative_factory import STATES, FIELDS, validate_policy, evaluate, canonical, atomic_write
ROOT=pathlib.Path(__file__).parent

def load_case(public, oracle, manifest):
    for p in (public,oracle):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=manifest.get(p.name):
            raise ValueError('case commitment mismatch: '+p.name)
    tasks,truth=json.loads(public.read_text()),json.loads(oracle.read_text())
    if not tasks or len(tasks)!=len(truth): raise ValueError('bad sequence')
    for t, rows in zip(tasks,truth):
        if set(t)!={'task','outputs'} or not isinstance(t['task'],str) or not isinstance(t['outputs'],list) or not t['outputs'] or len(set(t['outputs']))!=len(t['outputs']): raise ValueError('bad task')
        if len(rows)!=len(STATES) or any(set(r)!=set(t['outputs']) or any(type(v) is not bool for v in r.values()) for r in rows): raise ValueError('bad oracle')
    return tasks,truth

def packet(task, previous, arm, attempt, rejection, max_tokens):
    return {'task':task['task'],'required_outputs':task['outputs'],'fields':list(FIELDS),'prior_accepted':copy.deepcopy(previous),'attempt':attempt,'previous_rejection_count':rejection,'max_output_tokens':max_tokens,'contract':'Return proposal with defs and outputs. Boolean literals, field names, definition names, [not,x], [and,x,y,...], [or,x,y,...]. No code. '+('Definitions must be empty.' if arm=='flat' else 'Shared definitions can be changed.' )}

def check(proposal,task,rows,arm):
    expanded=validate_policy(proposal,task['outputs'])
    if arm=='flat' and proposal['defs']: raise ValueError('flat arm forbids defs')
    return sum(evaluate(expanded[n],s)!=r[n] for s,r in zip(STATES,rows) for n in task['outputs'])

def node_count(e):
    return 1+sum(node_count(x) for x in e[1:]) if isinstance(e,list) else 1

def counts(p,old):
    roots={('def',k):v for k,v in p['defs'].items()}|{('out',k):v for k,v in p['outputs'].items()}
    prev=({('def',k):v for k,v in old['defs'].items()}|{('out',k):v for k,v in old['outputs'].items()}) if old else {}
    return {'expression_nodes':sum(node_count(e) for e in roots.values()),'changed_roots':sum(roots.get(k)!=prev.get(k) for k in roots.keys()|prev.keys()),'proposal_bytes':len(canonical(p).encode())}

def call(command, pkt, timeout):
    start=time.monotonic()
    try:
        r=subprocess.run(shlex.split(command),input=json.dumps(pkt),text=True,capture_output=True,timeout=timeout,check=False)
        elapsed=time.monotonic()-start
        if r.returncode: return None,None,elapsed,{'error':'runner exit '+str(r.returncode),'stdout':r.stdout[:100000],'stderr':r.stderr[:4000]}
        if len(r.stdout)>100000: return None,None,elapsed,{'error':'response too large'}
        out=json.loads(r.stdout)
        if not isinstance(out,dict) or 'proposal' not in out: raise ValueError('runner envelope requires proposal')
        return out['proposal'],out.get('usage'),elapsed,{'raw_response':r.stdout}
    except (subprocess.TimeoutExpired,OSError,ValueError) as e:
        return None,None,time.monotonic()-start,{'error':str(e)}

def run(tasks,truth,*,proposals=None,command=None,seed=119,attempts=1,max_tokens=2048,timeout=120,checkpoint=None):
    if (proposals is None)==(command is None): raise ValueError('choose exactly one worker source')
    order=['flat','revisable'];random.Random(seed).shuffle(order)
    result={'mode':'same-session model-authored pilot; not isolated' if proposals is not None else 'external runner; independence must be established separately','seed':seed,'arm_order':order,'attempt_cap':attempts,'max_output_tokens_requested':max_tokens,'arms':{}}
    for arm in order:
        previous=None; log=[]; result['arms'][arm]={'stages':log,'completed':False}
        for i,(task,rows) in enumerate(zip(tasks,truth)):
            accepted=False; rejection=None; stage={'stage':i+1,'attempts':[]};log.append(stage)
            for j in range(1,attempts+1):
                pkt=packet(task,previous,arm,j,rejection,max_tokens)
                if proposals is not None: p,usage,elapsed,details=proposals[arm][i],None,None,{}
                else: p,usage,elapsed,details=call(command,pkt,timeout)
                entry={'packet':pkt,'proposal':p,'usage_reported':usage,'wall_seconds':elapsed,**details}
                stage['attempts'].append(entry)
                try:
                    if p is None: raise ValueError('no proposal')
                    rejection=check(p,task,rows,arm);entry['wrong_decisions']=rejection
                    entry['comparisons']=len(STATES)*len(task['outputs'])
                    entry.update(counts(p,previous));accepted=rejection==0
                except (TypeError,KeyError,ValueError) as e: entry['validation_error']=str(e);rejection=None
                entry['accepted']=accepted
                if accepted: previous=copy.deepcopy(p)
                stage['accepted_state_after']=copy.deepcopy(previous)
                if checkpoint: atomic_write(checkpoint,result)
                if accepted: break
            if not accepted: break
        result['arms'][arm]['completed']=len(log)==len(tasks) and bool(log[-1]['attempts'][-1]['accepted'])
        if checkpoint: atomic_write(checkpoint,result)
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--public',type=pathlib.Path,default=ROOT/'worker_trial_public.json');p.add_argument('--oracle',type=pathlib.Path,default=ROOT/'worker_trial_oracle.json');p.add_argument('--manifest',type=pathlib.Path,default=ROOT/'worker_trial_manifest.json');p.add_argument('--out',type=pathlib.Path,required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--pilot',action='store_true');g.add_argument('--runner');p.add_argument('--seed',type=int,default=119);p.add_argument('--attempts',type=int,default=1);p.add_argument('--max-tokens',type=int,default=2048);p.add_argument('--timeout',type=int,default=120);a=p.parse_args()
    if a.out.exists():p.error('output exists; retain prior trial')
    if a.attempts<1 or a.max_tokens<1 or a.timeout<1 or (a.pilot and a.attempts!=1):p.error('invalid budget')
    if a.pilot and (a.public!=ROOT/'worker_trial_public.json' or a.oracle!=ROOT/'worker_trial_oracle.json'):p.error('pilot requires bundled case')
    t,o=load_case(a.public,a.oracle,json.loads(a.manifest.read_text()));run(t,o,proposals=json.loads((ROOT/'worker_trial_proposals.json').read_text()) if a.pilot else None,command=a.runner,seed=a.seed,attempts=a.attempts,max_tokens=a.max_tokens,timeout=a.timeout,checkpoint=a.out)
if __name__=='__main__':main()
