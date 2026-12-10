"""Exact small-history checks and prospective instrument sensitivity for LAW-0032."""
from collections import Counter
from fractions import Fraction
from math import comb
import json
from scipy.stats import binom


def advance(state, branch):
    ticks_a, rotor, ticks_b, stroke, fill = state
    if branch == "A":
        rotor = (rotor + 1) % 3
        ticks_a += int(rotor == 0)
    elif branch == "B":
        fill += 1
        if fill == (2, 3)[stroke]:
            fill = 0
            ticks_b += stroke
            stroke = 1 - stroke
    else:
        raise ValueError(branch)
    return ticks_a, rotor, ticks_b, stroke, fill


def check_remainders():
    paths = Counter({(0, 0, 0, 0, 0): 1})
    for n in range(15):
        a_hist = Counter()
        for (ticks_a, rotor, ticks_b, stroke, fill), ways in paths.items():
            a = 3*ticks_a + rotor
            b = 5*ticks_b + 2*stroke + fill
            assert a+b == n
            a_hist[a] += ways
        assert [a_hist[a] for a in range(n+1)] == [comb(n,a) for a in range(n+1)]
        if n:
            mean_square = sum(Fraction(ways,2**n)*Fraction(2*a-n,n)**2
                              for a,ways in a_hist.items())
            assert mean_square == Fraction(1,n)
        children = Counter()
        for state, ways in paths.items():
            for branch in ("A", "B"):
                children[advance(state,branch)] += ways
        paths = children


def sensitivity(n, arms):
    # On a balanced binomial the two-sided p-value equals twice the smaller tail.
    alpha = .01/arms
    low = int(binom.ppf(alpha/2, n, .5))
    if 2*binom.cdf(low, n, .5) > alpha:
        low -= 1
    high = n-low
    def rejection(p):
        return float(binom.cdf(low,n,p) + binom.sf(high-1,n,p))
    return {"N":n,"reject_at_or_below":low,"reject_at_or_above":high,
            "false_rejection":rejection(.5),"power_for_55_percent":rejection(.55)}


if __name__ == "__main__":
    check_remainders()
    print(json.dumps({"kind":"calibration-free design check, three nonempty arms",
                      "histories_checked_through_14":2**15-1,
                      "arm_sensitivity":[sensitivity(n,3) for n in (1024,2048)],
                      "two_to_one_flux_example":{"input":[1024,2048],
                      "mean_corrected_rotor_ticks":[1024/6,2048/6],
                      "mean_corrected_storage_ticks":[1024/10,2048/10]}}, indent=2))
