# Why the Wilson transfer fails even on large orders

[310 action](../LAW-0310/action.md) · [Frequency protocol](review-plan.md) · [Exact checks](wilson.py) · [Raw orders](wilson.log) · [Asymptotic extension](crossover.md) · [Screening control](screen.log)

## What the six-case census missed

Condition on n uniform interior events in a 1+1 null rectangle with endpoints planted. In ascending first rank the permutation of second ranks is uniform. The upper path follows successive prefix maxima, the lower one all forward suffix minima. Both use only covers. Take independent Haar links and an arbitrary density depending only on the four-edge Wilson faces of LAW-0310, either the strict two-interior version or all pairs of two-cover paths. Normalize total probability separately on each order. The observable is the fundamental normalized real trace around the two paths. The benchmark here fixes σA=1 as n grows.

**Exact finite U(1) test.** A mod-two edge vector giving even parity on each face and odd parity on the chosen loop implements a sign change that preserves the action and reverses the observable. Thus the conditional expectation vanishes. We solve over the two-element field and check every resulting sign vector against the faces and loop. For a family of parallel arms, comparing each to the first spans all comparisons. The [log](wilson.log) columns after n, trial are edge count, planar-bound violation, loop support size, then rank, untouched-edge indicator and sign-witness indicator for strict and for all-pairs. The bit certificates regenerate from seed.

| n | √n | Nonplanar by edge count | Untouched loop edge, all pairs | Exact zero for each action |
|---:|---:|---:|---:|---:|
|64|8|25/64|63/64|64/64|
|128|11.31|64/64|64/64|64/64|
|256|16|64/64|63/64|64/64|
|512|22.63|64/64|62/64|64/64|
|1024|32|64/64|64/64|64/64|

All 320 strict cases have untouched edges. The sign check matters when every path edge lies on some face. The result holds at the registered β and all other couplings. At each size the simultaneous one-sided 95% upper bound on probability of a missing certificate is $1-(.05/10)^{1/64}<.0795$ by the binomial zero count and union bound. It also bounds the absolute ensemble mean at these five sizes. Zero bootstrap spread describes only the observed sample. The plateaus in the absolute discrepancy give C=1/e and p=0 there.

B's reported crossing counts motivate the test. Crossings of one drawing alone do not prove graph nonplanarity. Edges >3V−6 do. Neither argument excludes arbitrary actions with additional cycles, new vertices, or a different readout.

## Analytical result after seeing the finite tests

**For the specified path and any such face-only density, the annealed fundamental loop goes to zero**, even conditionally on n interior points. This argument also covers SU(3) with the fundamental trace. It uses one Haar link absent from *all* faces. The event below is deliberately inefficient. Its probability bound is far too small to explain the measured frequencies quantitatively.

Work in a unit Poisson quadrant in x,y, where x increases and y decreases to the future (reverse the second null coordinate). Prefix maxima become running minima of y. First consider an infinite quadrant. In the square [0,6]² put exactly one event in each box of coordinate half-width .002 about

* A=(2,4), B=(4,2),
* P=(1.98,4.25), Q=(3,5), R=(3.98,4.5),
* the coordinate reflections of P,Q,R across x=y.

Require no other points in that square. This event has probability $e^{-36}(.004)^{16}$. A and B are consecutive upper records. Q prevents A being a lower-path record. We must rule out both orientations of a four-edge face containing AB.

Consider X→A→B with a second two-cover route X→Z→B. Z must be incomparable with A. A's record excludes an earlier point with smaller y, so $x_A<x_Z<x_B$ and $y_Z>y_A$. For X inside the square only P qualifies. Q cannot cover to B because of R. P cannot precede R or any allowed exterior Z. If X is exterior and Z=R, Q intervenes. The planted minimum cannot be X because P intervenes. Thus any bad pair has both y coordinates beyond 6. P and R force the leftwards gaps $s=x_A-x_X,\ t=x_B-x_Z$ into (0,δ), δ=.04. Otherwise one would block its respective cover.

Let $U=y_X-6>V=y_Z-6>0$. Three disjoint empty strips are required. Below the square in the reversed coordinate convention these have x ranges X to A, Z to B, and A to Z, and y ranges [6,6+U], [6,6+V], [6+V,6+U] respectively. The last width exceeds one. By Poisson factorial integration the conditional expected number of bad pairs is bounded above by

$$\int_{(0,\delta)^2}\int_{U>V>0}e^{-sU-tV-(U-V)}\,dU\,dV\,ds\,dt
\le \int_{(0,\delta)^2}\frac{ds\,dt}{s+t}=2\delta\log 2.$$

Reflection interchanges A and B and reverses the order, covering the other orientation including the planted maximum. The union bound leaves a success probability at least $p_*=e^{-36}(.004)^{16}(1-4\delta\log 2)>8.85\,10^{-55}$. On success AB is free. Its single Haar integral kills the loop. [Z3](gates.log) checks the coordinate margins and [Lean](Readout.lean) the scalar void inequality. The probability proof is analytical.

**From one occurrence to high probability.** Let E be success and approximate it by evaluating the construction only in $[H^{-2},H]^2$. Removing the two thin margins of [0,H]² costs probability ≤2/H. Cover tests with internal endpoints depend only on the rectangle between them. A missed pair with U>H−6 costs O(1/H) by the same integral. Write h=H−6. Either V>h/2, integrating the gaps against exp[−(s+t)V] costs at most $2/h$, or U−V>h/2 with cost ≤$2\delta\log(2)e^{-h/2}$. Reflect for the other side.

Set $H=\exp(\sqrt{\log n})$ and apply area-preserving boosts $(x,y)\mapsto(e^j x,e^{-j}y)$ with j from 0 to log(n)/4 at spacing $4\log H$. The truncated boxes have disjoint x projections. There are $m\asymp\sqrt{\log n}$ independent trials. For sufficiently large n each succeeds with probability at least $p_*/2$. The chance of no actual success is bounded by $(1-p_*/2)^m+O(m/H)=O(\exp[-c\sqrt{\log n}])$ for some c>0. All boxes fit in the square of side √n eventually. Infinite success implies success there since internal intervals are unchanged, and P and its reflection block new faces involving the two planted corners.

For fixed count, the finite event that none of these guarded edges works is measurable on the union of the strips $x\le6n^{1/4}$ or $y\le6$ inside the square. All candidates X,Z and cover blockers lie there or in the reflected boosted strip for the other orientation. Its area fraction is O($n^{-1/4}$). Conditioning the Poisson experiment on total n multiplies this probability by at most the largest probability mass of the complementary Poisson count divided by the mass at n for Poisson(n). This ratio stays bounded by Stirling. The same conclusion follows. This proves vanishing Wilson mean, hence *nonvanishing discrepancy* from the fixed positive benchmark. It gives no useful crossover count.

## Can matter expose the missing flux?

Use [the signed field](records.md) in a frame with one unitary per cover. For an interval containing just one event use the unique two-cover product. For either Y=G or K=G⁻¹ write the Taylor coefficients in X as y₀ through y₃. On a pentagon the two endpoint amplitudes are

$$A=9\alpha^2 y_2,\quad B=-24\alpha^2 y_2+27\alpha^3 y_3,\quad \alpha=1/(2\pi\sqrt6\,r^2).$$

This follows from the two placements of a −4 step on the three-edge arm. On the diamond B=A. If the two path matrices are P,Q, the invariant endpoint intensity is

$$D_{\rm col}^{-1}\|AP+BQ\|_F^2=A^2+B^2+2AB\,\mathrm{Re}\,\mathrm{tr}(P^\dagger Q)/D_{\rm col}.$$

[Direct matrix calculation](transfer.log) gives pentagon amplitudes (−3.42439,9.14129) ×10⁻⁶ for G and (.840448,−2.260389) ×10⁻³ for K. Both see the missing holonomy with **opposite sign of contrast to the diamond**. Zero, π/2 and π tests and diagonal SU(3) agree. A charged K acting on a constant vector requires a frame, whereas the endpoint squared norm is invariant. This adds a possible observable. It does not generate the distribution of links. A triangular G also has a determinant fixed by its diagonal, so that determinant alone cannot supply the missing force. There is no derived gravitational stress.

## Strong-sector check

[Bali, Phys. Rev. D 62, 114503](https://arxiv.org/abs/hep-lat/0006022) tests static potentials in four-dimensional pure SU(3) and reports a 5% Casimir-scaling test up to about 1 fm. Large-distance screening is a separate representation and center-charge requirement. It is not a measurement of the present null loop. LAW-0310 A and B have σ₈/σ₃=1 and σ₆/σ₃=5/6 or 1. Exclude both as universal descriptions of strong-force tension ratios. For illustrative inputs √σ=440 MeV and ℓ=1.616×10⁻³⁵ m the minimal relative octet deficit σℓ²/2 is about 6.5×10⁻⁴⁰. This is not an accessible signature. The rate has dimensions of inverse area here, not a four-volume density.

**Independent marks cannot switch regimes.** Stationary independent central increments give a character mean multiplicative under area subdivision. With continuous positive means the exponential has a constant rate. No nonzero constant octet rate levels off. The finite path correction in 310 is subextensive for fixed positive single-jump mean. This argument leaves correlated or inhomogeneous dynamics open.

**One joint correlated control.** Divide an externally oriented rectangular chart into rows of thickness Δ. Each row independently chooses the center-only 310 law with probability ε and the sharp conjugacy law otherwise, sharing its flag over the entire width. Given a flag, each event gets its own independent group draw. Both laws have the same fundamental rate, with jump parameter p=σ₃/ρ. One joint law gives the conditional rates in units of σ₃ as

| Representation | Sharp | Center |
|---|---:|---:|
|3|1|1|
|8|9/4−9p/8|0|
|6|5/2−3p/2|1|

For width R and integer row count T/Δ, let $x=\sigma_3R\Delta$. The external rectangle mean is $[(1-\epsilon)e^{-u x}+\epsilon e^{-v x}]^{T/\Delta}$. The corresponding potential times Δ is minus the log of the bracket. The force ratio is its x derivative, a tilted weighted average of the two rates. With ε=p=10⁻⁴ the octet and sextet ratios at x=2 are **2.22982 and 2.49684**, within 5% over [0,2] by monotonicity. At x=20 they approach 0 and 1 to within 10⁻⁶. These are [Arb calculations](screen.py) in dimensionless coordinates. No conversion from x to fm was fitted.

**The cost is fatal for locality.** Two widely separated one-row octet rectangles of unit width in x have covariance $\epsilon(1-\epsilon)(1-e^{-u})^2\simeq8.00\,10^{-5}$, independent of their separation. This violates cluster decomposition for these loop variables. Global row flags, a preferred direction and conversion to a static transfer experiment are supplied. The example matches two limiting targets while failing an independent test. A worthwhile replacement must transport screening information locally.
