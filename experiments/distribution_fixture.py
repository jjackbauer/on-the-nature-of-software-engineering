#!/usr/bin/env python3
"""Constructed arithmetic counterexample; no observed market or welfare data."""
import json
from fractions import Fraction
from pathlib import Path
# Positive changes are gains, relative to the same baseline; money-equivalent
# resource costs are assumed commensurable ONLY for this hypothetical case.
# Transfer and transaction cost are distinguished; all amounts in fictional units.
producer_saving=120
user_burden=40
transfer=45
administration=10
scenarios={
    'baseline': (0,0),
    'uncompensated': (producer_saving,-user_burden),
    'compensated': (producer_saving-transfer-administration,transfer-user_burden),
    'avoidable_waste': (20,-40),
}
def dominates(a,b):return all(x>=y for x,y in zip(a,b)) and any(x>y for x,y in zip(a,b))
rows={k:{'producer_net':p,'users_net':u,'aggregate_net':p+u} for k,(p,u) in scenarios.items()}
frontier=[k for k,v in scenarios.items() if not any(dominates(w,v) for l,w in scenarios.items() if l!=k)]
# Sensitivity, NOT recommended social welfare weights: a positive multiplier
# on user effects while keeping producer weight at 1.
weights=[Fraction(1,2),Fraction(1),Fraction(11,9),Fraction(2),Fraction(4)]
rankings={str(w):{k:str(p+w*u) for k,(p,u) in scenarios.items()} for w in weights}
assert rows['uncompensated']['aggregate_net']==80
assert rows['compensated']['aggregate_net']==70
assert dominates(scenarios['compensated'],scenarios['baseline'])
assert not dominates(scenarios['uncompensated'],scenarios['compensated'])
assert set(frontier)=={'uncompensated','compensated'}
assert Fraction(120-65,5-(-40))==Fraction(11,9)
assert rankings['1']['uncompensated']=='80' and rankings['1']['compensated']=='70'
assert Fraction(rankings['2']['compensated'])>Fraction(rankings['2']['uncompensated'])
assert rankings['11/9']['compensated']==rankings['11/9']['uncompensated']
result={'nature':'synthetic arithmetic example; not evidence of actual costs or welfare','scenarios':rows,'pareto_frontier_relative_to_two_aggregate_groups':frontier,'equal_score_user_weight':'11/9','weighted_scores':rankings,'assumptions':['identical service and legally permissible designs','money-equivalent resource gains and losses stipulated, not measured','transfer itself consumes no resources; administration costs 10','two internally homogeneous accounting groups; no intra-group inequalities, nonmonetary harms or rights modeled']}
Path(__file__).with_name('distribution_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
