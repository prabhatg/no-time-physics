# What a midpoint clock supplies in T533

The fast-center and slow-center T533 channels have the same two endpoint frequency ratios and the same unit proper span. A clock attached to the emission endpoint nevertheless measures round trips of 1.45481008 and 2.95607532 time units. Any single prediction made solely from those common inputs misses at least half their difference, 0.75063262 time units, on one channel.

## The standards and the slice

The supplied static line element is ds² = −N(u)² dt² + L² du², with c = 1, normalized material coordinate 0 ≤ u ≤ 1 and stationary endpoints. The two endpoints both have N = 1. The local rear clock sets the time standard in both preparations, so the numerical difference is meaningful. A different common time unit rescales the times and bound together. The dimensionless return-time ratio and disagreement survive. If the two rear clocks may be independently rescaled across preparations, their bare numbers cannot establish this counterexample without a transfer standard.

The common length L is the proper span along the static rest slice. Holding it equal requires that slice and a consistent length convention. It is a supplied condition in T533. The rear round trip itself uses two local time stamps at one clock without synchronization with a distant clock. Its value is 2L times the integral of 1/N from 0 to 1. Static frequency ratios can be read by exchanging stationary waves; they do not determine the optical path integral.

In the registered family N = 1 + q u(1−u), a locally calibrated midpoint emitter supplies N(1/2)/N(0). The endpoint rear receiver can obtain this ratio by comparing the received line to the same local standard. Thus q = 4[N(1/2)/N(0)−1]. For q = 2.4 and −1.8 the ratios are 1.60 and 0.55. These determine the two distinct profiles under the one-parameter quadratic restriction. The metric and null law are physical inputs. The test neither derives them nor imposes a particular stress-energy source or energy condition.

## Independent computation and a further degeneracy

Run `python3 check.py` to reproduce `check.json` using the Python standard library. The script integrates with a uniform 32,768-interval midpoint rule, independent of both the analytic forecasts and adaptive ray integration in T533. For N = 1 + q h + b h(2u−1)² with h = u(1−u), the positive lower bound m = 1 + min(q,0)/4 + min(b,0)/16 holds because 0 ≤ h(2u−1)² ≤ 1/16. Direct differentiation gives |N′| ≤ |q|+|b| and |N″| ≤ 2|q|+10|b|. The second derivative of 1/N is therefore bounded by 2(|q|+|b|)²/m³ + (2|q|+10|b|)/m². Dividing by 12n² bounds the unit-span round-trip integration error. Decimal arithmetic uses 50 significant digits and the tabulated enclosure adds 10⁻³⁸ units for rounding. The resulting lower bound on the registered pair’s minimax error exceeds 0.7506326223 units.

A retrospective extension sets q = 0 and compares b = 0 with b = 4. All three local frequency pilots, at 0, 1/2 and 1, now match exactly. The round trips are 2 and approximately 1.77538162. Any forecast limited to the three pilots and the common span must miss at least 0.11230918 units on one channel. This extension audits the interpretation of T533 and does not add a numbered experiment.
