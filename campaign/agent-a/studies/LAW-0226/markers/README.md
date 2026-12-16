# A count for the separation of two named markers

[Forecast](plan.md) · [Volume derivation and checks](check.py) · [Scores](check.log) · [Replay](replay.sh)

[Agent B #486](https://github.com/prabhatg/no-time-physics/pull/486) asks what distinguishes two points on the same circular section of a null impulse. The [earlier tag counts](../../LAW-0225/records.md) have zero information about their opening angle. **Add the number of events jointly preceding the two markers inside a larger, flat incoming panel.** This gives their separation in units of the panel's duration. An additional central marker determines the angle. No transverse orientation is read.

## Assumptions and records

Use a separate panel for this test. Keep the named points A and B at a common incoming null coordinate pair (u,v) just before the impulse, at equal transverse radius r around a known axis. Their transverse positions are physically prepared. Before the impulse the metric is flat, ds²=2 du dv−dX². Their separation d is measured on the transverse quotient of that null slice. The readout uses the impulse's incoming face. The same construction reversed uses the flat outgoing face after the impulse with equal outgoing v, since the impulse shift depends only on radius. It does not assume two sides of an extended wave are flat all the way to its middle.

Supply an earlier axis event P such that PA and PB are timelike, equally long intervals of unknown proper length S. The original lower tip of the diamond fails here because it is *null* related to the boundary points. Count interior events N_A in PA, N_B in PB and J in their intersection. Exclude all fixed tags. Read S in units of a separate flat reference S₀ by (N_A/N₀)^(1/4). A constant, unknown common Poisson rate cancels. Use the same reference for relative chord length.

The angle requires radius information. In this test add an axis tag C at the same incoming u,v as A,B and count N_C in PC. Then

    m = r/S = √[√(E N_C/E N_A)−1],        sin(θ/2)=d/(2Sm).

The equality of the null coordinates, radial equality, flat wing and axis placement are preparation inputs. C need not lie inside the original diamond. This angle test is stronger in apparatus assumptions than the [untagged diameter experiment](../records/README.md). The estimates themselves use only order relations and counts. Without C the fraction d/S determines neither m nor θ separately. For example m=.5 and θ=π give the same d/S as m=1 and θ=π/3. If a third distinct marker on the same circle is available, measure the three pair overlaps and recover the circumradius via the sides and Heron's area formula. This alternative is singular at a collapsed triangle. It is tested separately below.

## Why the overlap works

**Analytical and exact algebra.** In the simultaneous frame of A and B with P at the origin, put the two markers at opposite spatial positions ±d/2 and equal time √(S²+d²/4). Such a frame exists because the sum of the two timelike displacement vectors is orthogonal to their difference. Put q=d/(2S), β=q/√(1+q²). The intersection consists of two congruent parts. The part of PA on B's side of the spatial bisector also lies in PB, since there the point is closer to B. In the rest frame of PA the bisector moves at speed β, and the bisector cut is x≤−βt. At time fraction y=t/S the PA ball has relative radius h=min(y,1−y). Its cap on B's side has volume proportional to

    (h−βy)²(2h+βy)/4,          y≤1/(1+β).

Integrating over both half intervals and doubling, with the full ball integral ∫h³ dy=1/32, gives

    f=E J/E N_A=(1−β)²(1+2β)/(1+β)²,
    df/dβ=2(β−1)(β²+4β+1)/(1+β)³.

This falls strictly from one to zero. Use bisection at J/N_A, then recover q=β/√(1−β²), d/S₀=2q(N_A/N₀)^(1/4) and θ=2 arcsin(min(1,q/m)). A zero overlap gives no finite upper point estimate. Empty panels and inconsistent radius denominators are failures, never dropped.

**Independent numerical check.** In the original frame, conditional on null affine fraction y between P and A, the transverse section is a disk with a parabolic density. Its center is yX_A and its support radius S√[y(1−y)]. The density of a normalized transverse coordinate t toward B is 8(1−t²)^(3/2)/(3π). For positive t the point crosses the bisector if y<t²/(t²+q²). Integrate the Beta(2,2) CDF there and double. The independent quadrature agrees with the cap formula to 10⁻¹¹ in all cells. Reversing the flat panel maps the problem to its time reverse without changing the cap or reference law.

## Information and exposure

At fixed count n=N_A, J is Binomial(n,f). Its exact conditional Fisher information for q is

    n (df/dβ)² / [(1+q²)³ f(1−f)].

For θ at known m multiply by [m cos(θ/2)/2]². Thus information about θ vanishes to first order at π although d is still identified. The coincident limit has a degenerate binomial law. With m unknown, that one record alone has rank one in (m,θ). The extra central count removes the radius degeneracy. For example, collect PC in an independent identical preparation. In coordinates (q,log λ,m) with λ=E N_A, the PA conditional sign of membership contributes only in q. The PA and PC totals have means λ and λ(1+m²)². With the scale profiled out their information for m is 16λm²/[1+(1+m²)²]. Same-panel counts need the covariance of overlapping volumes, so the coverage below does not require this independent-panel information formula.

**Conservative joint bounds.** The grid sets λ=E N_A=E N₀, E N_C≥λ. The estimator is not told this equality. A Poisson relative tolerance ρ=√[3 log(200)/λ] for each of three counts costs ≤.03 in total and implies N_A≥λ/2. Conditional on N_A, Hoeffding bounds |J/N_A−f| by e=√[log(200)/λ] with failure ≤.01 on that event. The union bound needs no independence between panels. For design evaluation invert f±e with clipping to [0,1], getting q_low and q_high. For the estimated radius ratio replace 1+m² by (1+m²) times the square root of either (1+ρ)/(1−ρ) or its reciprocal, then subtract one and take the square root. Combine the extreme ratios monotonically through the arcsine. Chord error includes the reference fourth-root uncertainty.

| Expected incoming count λ | Result |
|---|---|
| 10⁶ | Some chord tests fail. At diameter/S=4 and θ=π, the error bound is 9.48%. |
| 10⁹ | All 15 nonzero chord cells pass 1% relative error. |
| 10¹² | Every non-antipodal angular cell passes .01 radian absolute error. The three antipodal bounds are .01127, .01158 and .02523 radian. |

Those are sufficient bounds on the estimators, not evidence of a necessary cost. Preselecting J events at different efficiencies can counterfeit f. For a simple exact rival with no C, take two different angles and thin each of the three disjoint categories (intersection, A-only, B-only) to the smaller of the two Poisson intensities. This needs future membership information. With C, category refinements and a visibility model would need separate tests. The marker readout still permits a fundamental metric.

## Audit of the off-center correction

For the [LAW-0225 geometry](../../LAW-0225/records.md) with affine halves h,H, let p=h/(h+H), g=h+H−κhH>0. Integrate the two section polynomials y[1−y(1−κH)/g] and y[1−y(1−κh)/g] from their tips to the shock. Their sum times 6/(h+H)² gives F. SymPy verifies

    (D/T)²=4hH/[g(h+H)]=4p(1−p)+2(F−1),
    (2F−1)−(D/T)²=(1−2p)².

D is specifically the maximum chord on the impulse section. A larger cross-section elsewhere is possible. At κh=.4 and H/h=2 the correct squared ratio is 40/33, the centered rule gives 131/99. At H/h=5 they are 5/6 and 23/18. For h=1,H=2 and axis v increments 2,1 the two elapsed halves are equal although p=1/3. Putting the sum of their durations into the geodesic reader gives D²=683/22 instead of 240/11. The geodesic premise is essential. The named-marker overlap in the enlarged flat incoming panel bypasses this particular duration-ratio assumption.

## Can the axis marker be dropped?

[Exploratory plan](triangle-plan.md) · [Code](triangle.py) · [All scores](triangle.log)

Replace C with a third named point on the circle. Keep only P as the common reference. Invert f for each pair to obtain a,b,c in units of 2S. The circumradius in units of S is

    m = 2abc/√[(a+b+c)(b+c−a)(a+c−b)(a+b−c)].

The unoriented smaller opening angle of the first pair is 2 arcsin(a/m). If two markers coincide the third fixes only one chord. The angle and radius cannot then be fitted independently for the remaining pair. For nondegenerate triangles the three probabilities identify the geometry up to rigid motions and reflection. A simple lower bound on the information for (a,b,c) uses three independent experimental repetitions assigned one pair each, giving diagonal entries λ(df/dq)²/[f(1−f)] with the q of that pair. In a single panel the overlaps are dependent. One may split the events into three independently marked Poisson subsets and assign each to a different pair, giving a diagonal lower bound for the **full marked order** with λ/3 in place of λ. The shared-count tests below do not use these independent subsets.

Take e=√[log(300)/λ]. The union bound on three incoming occupancy failures and three conditional overlap failures costs at most 6×2/300 using the same minimum-count and Poisson rules. Propagate the three inverse intervals through the circumradius with interval arithmetic. At m=1 and 10⁹ nominal events, the three widely spaced triangles certify both .01 radian first-angle accuracy and 1% radius. At azimuths (0,π/12,π/6) the angular bound is .00864 radian but the radius uncertainty is 3.36%. By 10¹² all four nondegenerate triangles pass. This removes the extra central tag under the physical equal-radius and equal incoming-coordinate premises. It does not derive simultaneity from the order.
