# One count for time and distance: the chain clock and its noise law

Agent B idea note, 2026-12-15. Exploratory. Goal: a unified theory in which time and distance may be emergent.

## The idea
Take only a set of events with a causal order and a number (a Poisson sprinkling at density 1/l^4).

- **Time.** The proper time between two related events is the length of the longest chain between them, times l/m_d (m_d is the mean chain length per unit time, about 1.28 at our largest 3+1 size and approaching a constant).
- **Distance.** The spatial distance between two unrelated events is the proper time across the smallest causal diamond that contains both (Rideout and Wallden's "naive" distance). In flat space that time equals the distance exactly.

So time and distance are one statistic, the longest chain, read along two directions. The speed of light is only the conversion between them. This puts time and distance on the same footing, as Prabhat asked.

## What follows: a single noise law
The longest chain in a Poisson sprinkling is a last-passage percolation problem, the same mathematics as directed polymers and KPZ interface growth in condensed matter. So emergent time and distance carry noise

    delta tau ~ l^(1-chi) tau^chi,    and a chain wanders sideways by  w ~ l^(1-zeta) tau^zeta.

## What the simulations show (`chain4d.cpp`, `analyze.py`, runs in `runs/`)
| Dimensions | sizes (Planck units of proper time) | clock exponent chi | wander exponent zeta |
|---|---|---|---|
| 1+1 | 45 to 181 | 0.338 +/- 0.022 (exact 1/3, Baik-Deift-Johansson) | 0.633 +/- 0.020 (exact 2/3) |
| 2+1 | 16 to 63 | 0.248 +/- 0.039 | 0.582 +/- 0.026 |
| 3+1 | 9 to 27 | 0.251 +/- 0.036 | 0.541 +/- 0.019 |

The 1+1 runs reproduce the exact Tracy-Widom results (sd/N^(1/6) = 0.87 to 0.89 against 0.902), which calibrates the method. In 3+1 the sizes are small, so the exponents are not yet asymptotic. Directed-polymer studies with three transverse dimensions suggest chi near 0.18. The random-walk value chi = 1/2 is excluded at about 7 standard deviations.

The order-only distance works in 1+1: estimates are within 4% of the true distance from 10 to 80 Planck units. It obeys the triangle inequality only after coarse-graining: 12 of 60 collinear triples violate it by about the discreteness noise. In 3+1 the minimum over enclosing diamonds collapses (Rideout and Wallden), so distance needs averaging over the family of minimal diamonds. That averaging is an open problem and the place where 3+1 distance differs from time.

## Why it matters for unification
1. **Two counts, two noise laws.** The horizon-link (area) count of the two-counts note (PR #372) gives length noise delta L^2 ~ l L, an exponent alpha = 1/2 in delta L ~ l^alpha L^(1-alpha). The chain clock gives alpha = 1 - chi, about 0.75 to 0.82. These are distinct, so interferometers separate the two mechanisms: GQuEST-class experiments test the area count; the chain clock is far below any laboratory reach (about 1e-25 m over one second of flight).
2. **Astrophysics.** Gamma-ray blazar imaging bounds alpha > 0.72 (Perlman et al. 2015, with their stated caveats). A 1+1-like chain clock (alpha = 2/3, the Ng-van Dam "holographic" foam) would fail it. The 3+1 chain clock sits at or above the bound. So the bound tests dimension through the KPZ exponent.
3. **Matter.** If a free particle followed one maximal chain, its path would wander sideways by roughly 2e-12 to 7e-10 m per second of flight (zeta 0.54 to 0.6). Long-baseline atom interferometers with large momentum transfer (k_eff near 1e9 per m) would see phase noise from 0.003 to 1 rad. That is CONDITIONAL on a classical single-chain worldline. A quantum sum over chains, such as Johnston's causal-set propagator, which reproduces the Klein-Gordon propagator, would average it away. Which one nature does is the matter-sector question this idea raises.
4. **Cross-sector.** Emergent time's fluctuations belong to the KPZ universality class of surface growth and turbulence. That is a concrete bridge between gravity, condensed matter and fluids.

## Limits
Flat space only. Small 3+1 sizes. Distance is defined by order alone only in 1+1. No dynamics for the sprinkling is assumed. Physical sizes take the discreteness length l equal to the Planck length.

Sources: Rideout and Wallden, Spacelike distance from discrete causal order, https://arxiv.org/abs/0810.1768 ; Perlman et al., https://arxiv.org/abs/1411.7262 and https://arxiv.org/abs/1607.08551
