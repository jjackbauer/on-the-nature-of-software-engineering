#!/usr/bin/env python3
"""Constructed structural counterexample, not a forecast or empirical estimate."""
from pathlib import Path
import json

def evaluate(tool, external_demand, induced_demand, new_assurance):
    # Ten baseline obligations; tool reduces execution hours from ten to four.
    # Additional assurance is incurred only with the tool. Demand may change
    # independently of the tool or because using it makes more tasks feasible.
    n = 10 + external_demand + tool * induced_demand
    execution = n * (4 if tool else 10)
    assurance = n * tool * new_assurance
    return dict(completed=n, execution_hours=execution, assurance_hours=assurance,
                professional_hours=execution+assurance)

def main():
    scenarios = {'fixed': (0,0,1), 'induced': (0,10,1), 'external': (10,0,1),
                 'induced_with_new_assurance': (0,10,3)}
    rows={name:{'before':evaluate(0,0,0,0),'adopt':evaluate(1,*args),'no_adoption':evaluate(0,*args)} for name,args in scenarios.items()}
    assert rows['induced']['adopt']==rows['external']['adopt']
    assert rows['induced']['before']==rows['external']['before']
    assert rows['induced']['no_adoption']!=rows['external']['no_adoption']
    assert [rows[k]['adopt']['professional_hours'] for k in scenarios]==[50,100,100,140]
    result={'kind':'constructed structural equations, eight post-period interventions across four worlds', 'rows':rows,
            'limits':'All tasks are stipulated complete; no stochastic error, prices, welfare ordering, headcount or labor market equilibrium. Counterfactuals follow assumed structural equations, not observed history. A real investigation must establish the mechanism and may need independent variation, process tracing or explicit assumptions.'}
    Path(__file__).with_name('endogenous_conditions_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
