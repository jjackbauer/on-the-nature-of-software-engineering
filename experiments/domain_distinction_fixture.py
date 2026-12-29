"""Exhaustive, constructed example; no agent or productivity benchmark."""
import itertools, json
from collections import Counter, defaultdict
from pathlib import Path

CHANNELS = ('A', 'B')

def histories():
    valid = [(c, r) for c in range(4) for r in range(c + 1)]
    for a, b in itertools.product(valid, repeat=2):
        yield tuple((ch, kind) for ch, (c, r) in zip(CHANNELS, (a, b))
                    for kind, n in (('capture', c), ('refund', r)) for _ in range(n))

def oracle(events):
    # Independently stated rule, evaluated on raw events, rather than candidate summaries.
    old = sum(1 if kind == 'capture' else -1 for _, kind in events)
    new = tuple(events.count((ch, 'capture')) > events.count((ch, 'refund'))
                and not any(e == (ch, 'refund') for e in events) for ch in CHANNELS)
    return old, new

def counts(events):
    return tuple(sum(e == (ch, kind) for e in events) for ch in CHANNELS for kind in ('capture', 'refund'))

def encode(events, rep):
    a, ar, b, br = counts(events)
    return {'total_net': (a-ar+b-br,), 'channel_net': (a-ar,b-br),
            'channel_counts': (a,ar,b,br), 'event_log': events}[rep]

def successor(summary):
    # Published tuple schema (capture_A, refund_A, capture_B, refund_B).
    a, ar, b, br = summary
    return a-ar+b-br, (a > ar and ar == 0, b > br and br == 0)

def run():
    cases = list(histories()); out = {'cases': len(cases), 'representations': {}, 'simulated_recovery': {}}
    assert len(cases) == 100 and len(set(cases)) == 100
    for rep in ('total_net', 'channel_net', 'channel_counts', 'event_log'):
        groups = defaultdict(list)
        for events in cases:
            groups[encode(events, rep)].append(oracle(events))
        stats = {'classes':len(groups)}
        for idx, name in ((0,'old_balance'),(1,'new_refund_decision')):
            distributions = [Counter(v[idx] for v in rows) for rows in groups.values()]
            stats[name] = {'ambiguous_classes':sum(len(c)>1 for c in distributions),
                           'minimum_errors':sum(sum(c.values())-max(c.values()) for c in distributions)}
        out['representations'][rep] = stats
    for name in ('portable_counts', 'retained_event_log'):
        out['simulated_recovery'][name] = sum(successor(counts(e)) == oracle(e) for e in cases)
    # Reconstructing from only net balances cannot resolve policy ambiguity.
    out['simulated_recovery']['channel_net_only_max_correct'] = len(cases)-out['representations']['channel_net']['new_refund_decision']['minimum_errors']
    assert all(v['old_balance']['minimum_errors']==0 for v in out['representations'].values())
    assert out['representations']['channel_net']['new_refund_decision']['minimum_errors']>0
    assert out['representations']['channel_counts']['new_refund_decision']['minimum_errors']==0
    assert out['representations']['event_log']['new_refund_decision']['minimum_errors']==0
    assert out['simulated_recovery']['portable_counts']==out['simulated_recovery']['retained_event_log']==100
    return out

if __name__ == '__main__':
    result=run(); print(json.dumps(result, indent=2)); Path(__file__).with_name('domain_distinction_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
