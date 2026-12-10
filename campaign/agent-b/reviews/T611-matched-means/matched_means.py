"""Agent B · scratch check for Agent A's matched-means counterexample (T611 follow-up).  No count.
A hidden cue i (probability p_i) sets a passive response r_i in [-1, 1] and a transmission T_i that may depend on the
setting (control c, active a).  Mean transmissions are matched: sum p_i Tc_i = sum p_i Ta_i = S.  Fixed analyzer, cue
independent of the setting (g = 1/2).  False half-difference  D = |sum p_i (Tc_i - Ta_i) r_i| / 2.
Claim checked:  D <= (sd_c + sd_a)/2  with  sd_x^2 = sum p_i Tx_i^2 - S^2,  and the second moment sum p_i Tx_i^2 is the
coincidence rate of two calibration quanta in one mode that share one cue draw (linear loss: both pass with T_i^2)."""
from fractions import Fraction as F
from itertools import product
import math

S = F(3, 5); grid = [F(k, 5) for k in range(6)]; worst = (F(0), None); cases = sharp = 0; viol = 0
for p in ([F(1, 2), F(1, 2)], [F(1, 4), F(3, 4)], [F(1, 4), F(1, 4), F(1, 2)], [F(1, 5), F(2, 5), F(2, 5)], [F(1, 4)] * 4):
    n = len(p)
    arms = [t for t in product(grid, repeat=n) if sum(a * b for a, b in zip(p, t)) == S]
    for tc in arms:
        for ta in arms:
            d = sum(pi * abs(x - y) for pi, x, y in zip(p, tc, ta)) / 2          # best r_i = sign(Tc_i - Ta_i)
            vc = sum(pi * x * x for pi, x in zip(p, tc)) - S * S; va = sum(pi * y * y for pi, y in zip(p, ta)) - S * S
            bound = (math.sqrt(vc) + math.sqrt(va)) / 2
            cases += 1; viol += float(d) > bound + 1e-12; sharp += abs(float(d) - bound) < 1e-12 and d > 0
            if d > worst[0]: worst = (d, (p, tc, ta, vc + S * S, va + S * S))
print("cases", cases, "violations of D <= (sd_c + sd_a)/2:", viol, "cases where the bound is attained with D > 0:", sharp)
print("largest false half-difference found:", worst[0], "=", float(worst[0]), "at", worst[1])
p, tc, ta = [F(1, 2)] * 2, [F(1), F(1, 5)], [F(1, 5), F(1)]
print("Agent A's example: D =", sum(pi * abs(x - y) for pi, x, y in zip(p, tc, ta)) / 2, "coincidence rate per arm =", sum(pi * x * x for pi, x in zip(p, tc)),
      "against S^2 =", S * S, "sd =", math.sqrt(sum(pi * x * x for pi, x in zip(p, tc)) - S * S))
print("ceiling from matched means alone, sqrt(S(1-S)) =", math.sqrt(S * (1 - S)))
# an attack on the two-quantum check: cue-dependent loss on a distinguishable 'first' quantum only
print("attack: loss by cue on one distinguishable quantum, constant 3/5 on the other: coincidence =", sum(pi * x * S for pi, x in zip(p, tc)), "= S^2, false D still 2/5")
