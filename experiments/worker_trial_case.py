"""Constructed pilot case, not an independent expert oracle."""
import json, pathlib, hashlib
from cumulative_factory import STATES
ROOT=pathlib.Path(__file__).parent

def build():
    tasks=[
        'A settlement is eligible only if verified, not disputed, not refunded, and authorized if cross-border or high-value. A refund is eligible only if verified, not disputed, refunded, and authorized if cross-border or high-value.',
        'New policy: the high-value authorization rule now applies only to settlements; cross-border authorization still applies to both. All other obligations remain.',
        'Add payout eligibility: verified, not disputed, not refunded, authorized, and not high-value. Keep all earlier decisions unchanged.'
    ]
    public=[{'task':t,'outputs':['settle','refund']+(['payout'] if i==2 else [])} for i,t in enumerate(tasks)]
    private=[]
    for i in range(3):
        rows=[]
        for s in STATES:
            v,d,c,a,h,r=(s[k] for k in ('verified','disputed','cross_border','authorized','high_value','refunded'))
            # Imperative conditions written before proposal drafting.
            common=v and not d and (a or not c)
            result={'settle':common and (a or not h) and not r,
                    'refund':common and r and (i>0 or a or not h)}
            if i==2: result['payout']=v and not d and not r and a and not h
            rows.append(result)
        private.append(rows)
    paths=[]
    for name,obj in [('worker_trial_public.json',public),('worker_trial_oracle.json',private)]:
        p=ROOT/name;p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n');paths.append(p)
    (ROOT/'worker_trial_manifest.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},indent=2)+'\n')
if __name__=='__main__':build()
