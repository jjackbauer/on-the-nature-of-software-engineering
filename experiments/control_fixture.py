"""Finite illustrative model, not an AI or real security experiment.
All request sequences of length 3 over a small alphabet, from zero usage.
Compare an advisory quota with an independently enforced quota.
"""
from itertools import product
import json

LIMIT=3
ALPHABET=range(5)
HORIZON=3

def run(requests, enforce):
    usage=0
    violations=0
    for request in requests:
        if not enforce or usage+request<=LIMIT:
            usage+=request
        violations += usage>LIMIT
    return usage,violations

def main():
    sequences=list(product(ALPHABET,repeat=HORIZON))
    results={}
    for enforce in (False,True):
        outputs=[run(s,enforce) for s in sequences]
        results['enforced' if enforce else 'advisory']={
            'sequences':len(sequences),
            'sequences_exceeding_quota':sum(v>0 for _,v in outputs),
            'maximum_usage':max(u for u,_ in outputs),
        }
    legitimate=[s for s in sequences if sum(s)<=LIMIT]
    assert all(run(s,False)==run(s,True) for s in legitimate)
    assert results['enforced']['sequences_exceeding_quota']==0
    assert results['advisory']['sequences_exceeding_quota']>0
    print(json.dumps({'limit':LIMIT,'request_values':list(ALPHABET),'horizon':HORIZON,'legitimate_sequences_identical':len(legitimate),'results':results},indent=2))
if __name__=='__main__':main()
