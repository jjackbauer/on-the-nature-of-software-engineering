#!/usr/bin/env python3
"""Finite decision trajectories, not empirical estimates. Exhaustive scenario sensitivity."""
import json, pathlib
from fractions import Fraction

def compare(p):
    # Both meet the current requirement. A costs 10 less now but creates a coupling
    # requiring additional migration cost of 30 if an independently specified need arises.
    a=100-30*p; b=90
    return {'p':str(p),'coupled':str(a),'portable':str(b),'winner':'coupled' if a>b else 'portable' if b>a else 'tie'}

def main():
    rows=[compare(Fraction(i,12)) for i in range(13)]
    assert rows[0]['winner']=='coupled' and rows[4]['winner']=='tie' and rows[-1]['winner']=='portable'
    result={'kind':'constructed trajectory comparison','threshold':'p=1/3 under these stipulated values','rows':rows,'limits':'Not measured probabilities, costs or forecasts; does not establish that portability or modularity is universally superior. Assumes risk-neutral comparable values, single future demand, no other cost differences.'}
    pathlib.Path(__file__).with_name('trajectory_fixture_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
