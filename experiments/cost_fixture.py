#!/usr/bin/env python3
"""Illustrative arithmetic only. No observed measurements or model runs."""
from fractions import Fraction
import json

def rebound(unit_before, units_before, unit_after, units_after):
    return Fraction(unit_after * units_after, unit_before * units_before)

def net_savings(fixed, annual_saving, users, years):
    return users * years * annual_saving - fixed

def main():
    # Ch 8: 50% less resource per service, 3x service demand.
    ratio = rebound(2, 100, 1, 300)
    assert ratio == Fraction(3, 2)
    # Arbitrary currency units; not observations.
    break_even = net_savings(12000, 2, 2000, 3)
    assert break_even == 0
    assert net_savings(12000, 2, 1999, 3) < 0
    assert net_savings(12000, 2, 2001, 3) > 0
    # Different distribution: producer pays fixed cost, users receive savings.
    producer_delta, user_delta = -12000, 2*2500*3
    assert producer_delta + user_delta == 3000 and producer_delta < 0
    print(json.dumps({'classification':'synthetic illustration, not empirical evidence','rebound_ratio':float(ratio),'aggregate_change_percent':50,'break_even_users':2000,'producer_delta':producer_delta,'user_delta':user_delta,'total_delta':producer_delta+user_delta}, indent=2))
if __name__ == '__main__': main()
