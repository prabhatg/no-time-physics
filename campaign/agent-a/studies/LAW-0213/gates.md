# Does the same matter pass two like-for-like tests?

[Exploratory forecast](gate-plan.md) · [Order](order/README.md) · [Measure proof](moments/Gate.lean) · [Interval cells](gate.log) · [Alternative](alternative.log)

**Certified conditional exclusion, with continuum inequality proved in Lean.** Keep H1 (n=ρ), H2 (unthinned mean Benincasa–Dowker operator with the common conversion of units), fixed B and photon P dt on [0,1]. Allow *any* nonnegative matter measure of mass b=B−P, finite mean m=(ρ−P/2)/b. Even the charge budget, row shapes and filter caps are dropped. The order roots for a 1% propagator rise and a paired .05 inverse change are C=.065203837921548 and D=.15678529349682 times n^(1/4). The inherited test compared the first to the second. Here compare each to its own gravity counterpart. Require |k_order/k_gravity−1|≤.01 separately at both. This is a stronger exploratory demand on the response shape.

The induced inverse X has U=1−X=∫u_q dS/B, u_q(t)=q/(t+q), q squared momentum. The paired reading is 4U(h)−U(4h)=∫K(t,h)dS/B. Both readings increase. Therefore, even taking opposite tolerance extremes, a pass requires

    q=(C/1.01)²√ρ,   U(q)≤1/101
    h=(D/.99)²√ρ,    ∫K(t,h)dS/B≥.05.

An atom at zero could preclude a crossing and cannot undo these necessary conditions. For a single response the [shape bound](order/Shape.lean) already requires k_pair/k_one≥√(101/60). That fact alone cannot exclude two different responses matching at two different scales.

## A finite certificate for an infinite matter class

Use photon integrals A(q)=Pq log(1+1/q), H(h)=4Ph log[4(1+h)/(1+4h)]. The tangent remainder of u_q at m is

    Δ_q(t)=q(t−m)²/[(t+q)(m+q)²].

Thus U₀=A(q)+b u_q(m)≤B/101 is necessary. For ρ≥16 the photon alone exceeds the limit. [gate.py](gate.py) encloses [1/6,16] by 63,334 closed cells of width 1/4000, extending slightly left. Cells surviving the first cut lie inside [1.1925,4.00325]. On each, certify 4Δ_h−Δ_4h≤10.5Δ_q for all t≥0. Cancelling the common square and clearing positive denominators leaves the quadratic

    10.5(t+h)(t+4h) − (4h/q)(t+q)[a(t+4h)−e(t+h)],
    a=(m+q)²/(m+h)²,  e=(m+q)²/(m+4h)².

The leading and constant coefficients are positive, and either the middle coefficient is positive or the discriminant is negative. Integration cancels the linear tangent terms. No second moment is assumed. The bound is

    ∫K(t,h)dS/B ≤ [H(h)+bK(m,h)+10.5(B/101−U₀)]/B
                 ≤ .048842595 < .05.

This applies when the first test passes. [Lean](moments/Gate.lean) checks the rational comparisons, integration and exclusion given the scalar conditions. Arb verifies the conditions including the order constants with radii 10⁻¹³. The photon integration and assembly over cells remain analytical. This does not rule out a fundamental metric or all laws of emergence.

The literal Planck question is different again. H1/H2 require ρ/M_P⁴=C⁻⁴≈55323.21 for k_c=M_P. The photon alone gives paired .063629 at M_P/2 and .183846 at M_P. Hence **k_g<M_P/2** for any such measure irrespective of intensity. This last inequality uses only B and the photon, without H1 or H2. Identifying the paired scale with the Planck mass would contradict this normalization.

## Changing only the rate in the relaxed class

**Certified existence by intervals and continuity.** Under H1′ set n=ρ/2, one event per two stress marks. Keep H2, B, the photon and the same unrestricted matter class. [Plan](alternative.md). At ρ=2, q=C² and h=D². Define u=(B/101−A(q))/b. For 0<x<1 set

    t₁=x(q/u−q),    t₂=m+(t₁+q)[u(m+q)−q]/[q−u(t₁+q)],
    p=(t₂−m)/(t₂−t₁).

Here u_q(m)<u<1, so 0<t₁<m<t₂. Matter weights b(p,1−p) give mean m and the first gate exactly by substitution. [Arb](alternative.py) brackets opposite paired signs twice, on [.01,.1] and [.1,.3], and refines each bracket. The last log displays midpoints of certified nonzero residuals. Signs are asserted on full intervals. Results rounded below.

| t₁ | t₂ | p | X_g(4) |
|---:|---:|---:|---:|
| .01999590 | 1.23507479 | .02057564 | .20885528 |
| .10646831 | 1.34399947 | .10822006 | .20550664 |

Neither realizes the old .1255113 wave or a specified charged field theory. [Microscopic mark covariance](../LAW-0212/review.md) distinguishes two marks per point from independent thinning if marks are observable. The wave roots alone also admit a changed smoothing scale. A physical density calibration and a dynamical prescription for what constitutes an event are still required.
