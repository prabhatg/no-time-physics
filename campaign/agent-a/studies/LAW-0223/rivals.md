# Matched calibration with different wave predictions

[Derivation](inverse.md) · [One and two tips](pair.py) · [Intervals](pair.log) · [Layer projection](layers.py) · [Bounds](layers.log) · [Lean](Layers.lean) · [Energy and sampling audit](endpoint/README.md)

A is analytical outside Lean. P is proved in Lean. C is certified by exact or interval arithmetic. A count at a tip excludes that tip. In this section n=100 is the expected interior count, not the sample size. A layer j counts points having precisely j events in their open subinterval with the chosen tip. All-pair interval abundances are treated separately below. Matching expectations alone does not match the complete probability law.

## 1 · Equal counts, links and ordering fraction

**A/C.** In the [inverse coordinates](inverse.md) put

    G(u²)=u²+2u²(1−u)[1+u(1−u)P(u)].
    P±(u)=.7 ± .5 (u²+a u+b).

The pair fraction is E F/3. The link ratio of means is ∫K(F)dG(F), K(F)=E exp(−nZ²F). Integrate each difference by parts. The two constraints reduce to orthogonality of the quadratic to 1 and K′(u²) with weight u⁴(1−u)². Define a,b by those linear equations exactly. Their approximations are −1.04429935327201, .236020429128339. [Arb](pair.log) bounds the solution by integrated Taylor series with remainder bounded by 100^401/401! before fixed factors. The independent link evaluation uses K(F)=2 M(1/2,3/2,−nF)−M(1,2,−nF), with M the confluent hypergeometric function, by integrating the density of Z.

| Common calibration | Plus | Minus |
|---|---:|---:|
| Mean N | 100 | 100 |
| Mean lower links | 38.66333583 | 38.66333583 |
| Comparable fraction | .0911111111 | .0911111111 |
| Required A | .59800779 | .64924526 |
| E R² | .008027406 | .008057251 |

The amplitude ratio is 1.08568. A second pair with .25±.2 instead gives .83694 and .85774. Both pairs obey null focusing in the exact null model. The second pair admits strictly expanding flat FLRW representatives in the thin limit. [Bernstein checks and energy caveats](endpoint/README.md) include the failure of a larger deformation and the limits of the FLRW interpretation.

## 2 · Even reading links at both tips

**A/P/C.** An independent construction imposes h(x)=h(1−x) directly. Thus the opposite link means agree by reflection. Start with h=.03+4.85x(1−x), W=1. In the polynomials of z=4x(1−x), project z² and z³ off the normalization and first variation of c, then change basis to j,k with j(0)=1 and k(0)=0. Exact coefficients are printed in [pair.log](pair.log). Take

    h±=h±b(j+s k),       −3.88≤s≤−3.86.

Here the ± labels denote two different densities. The pair probability is quadratic at fixed W, so the vanishing first variation gives exact equality for all s. **C** At b=.02 the lower link fraction difference has opposite signs +5.89795×10⁻⁷ and −7.62809×10⁻⁷ at the two endpoints. **P** Transport.matched gives an exact matching s for continuous curves. Both endpoint amplitudes are fixed regardless of s, namely √.05 and √.01, giving ratio √5. Transport.conflict rules out a common 1% multiplicative correction.

The endpoint signs persist at the formal boundary b=.03. One density there vanishes at the tips. Use it only for continuity of the integrated kernels. For b approaching .03 from below the ratio √[(.03+b)/(.03−b)] is unbounded, with each pair exactly matched internally. The common calibration may vary across these pairs. **C** Positive Bernstein coefficients or convex combination with the strict baseline give h>0 below the boundary. The polarized expression 5g′r′−2(gr″+rg″) is positive on [0,.5] for every pair of corner profiles of each sign, by exact Bernstein bounds. Convex interpolation and symmetry give 5h′²−4hh″>0, equivalently (h^(−1/4))″>0, throughout. These null backgrounds even admit local classical [Maxwell sources](matter/README.md).

## 3 · Agent B's four additional layers

**A/C.** Following [#481](https://github.com/prabhatg/no-time-physics/pull/481), the layer fraction of means is E Pois(j;nR). Its derivative in F involves nZ² times the difference of neighboring Poisson probabilities, taking the j=−1 term as zero. After integration by parts the four constraints are equivalent to orthogonality to E[Z² Pois(j;nZ²u²)] for j=0…3. Add the pair constraint. For a monic quintic this fixes five coefficients. The [interval determinant](layers.log) is approximately 1.54709×10⁻³¹, resolvably nonzero at 420 bits. Moments use the exponential Taylor remainder at order 420. Normalize the resulting polynomial Q by Q(1)=1, set P=.7±eQ. **P** Layers.projected checks the equality for any integrable projected kernel.

| e | Plus A | Minus A | Ratio | Energy caveat |
|---:|---:|---:|---:|---|
| .25 | .565109 | .672010 | 1.18917 | Minus fails focusing |
| .10 | .602305 | .644344 | 1.06980 | Minus fails focusing |
| .05 | .613493 | .634463 | 1.03418 | Minus fails focusing |
| .01 | .622090 | .626281 | 1.00674 | No sampled violation, inconclusive |

All have positive smooth profiles by Bernstein bounds on D and the factored CDF derivative. The displayed numerical separations alone do not furnish a positive-energy four-layer example. The next argument addresses that stronger question. Matching the individual layer means also matches every linear combination, including the constant-field four-layer statistic at that tip. No contradiction with a local continuum wave operator follows. The signal here is propagation over a finite null span.

## 4 · Exact rivals for each of the six thin chords

**A with P steps.** A fixed smooth positive reference profile can be used, including each of the [two original expansion histories](inverse.md) with all three spans measured from a common origin. Use the *limiting thin geometry* for the summary functionals, n fixed at its reference value on each chord. Match W too, so the calibration is at the same rate and tip scales. The per-chord six constraints are W, c, and four one-tip layer means (links are layer zero).

To show their derivatives have full rank on interior bump directions, use unit x on each chord. With W fixed, an arbitrary linear combination has the form ∫p(x)K(F(x))dx, with K a combination of 1, F and the four Poisson kernels. Terms from varying W are multiples of the W gradient, hence absorbed by the constant. The kernels are independent. In powers 2 through 5 of F the four columns after removing the nonzero row factors E Z^(2i) n^i have entries (−1)^(i−j)/[(i−j)! j!] for i≥j and zero otherwise. **P/C** Layers.independent checks the nullspace, and [exact arithmetic](shell.log) gives determinant 1/34560.

After division by 6t/W the gradient in the density at t is

    (1−t)K(F(t)) + ∫ₜ¹ (x−t)p(x)K′(F(x))/x dx.

This cannot vanish identically on any terminal interval. If the first nonzero Taylor coefficient of the analytic K at 1 has order k, the first term has nonzero leading order (1−t)^(k+1) because F′(1)>0. The integrand after removing (x−t) is O((1−t)^k) since p(x)=O(1−x). **P** Layers.remainder and separation prove the one-power gain and noncancellation once the bounds are supplied. Thus no nonzero combination vanishes on all compactly supported smooth bump directions in that interval. For multiple nested spans start at the longest, testing between the last two endpoints, then descend. This gives a surjection onto all 18 differential coordinates per history, even with directions kept away from the origin and each measured endpoint.

Choose 18 such directions forming a nonsingular matrix. At the common origin increase b=h^(−1/4) by a smooth convex decreasing pulse of height M supported on [0,ε], for example M exp(−3x/(ε−x)) before the cutoff, zero beyond. This changes h in L¹ by O(ε) uniformly for all finite M≥0. The incomplete moments are bounded linear maps from L¹ to continuous profiles (the kernel y(1−y/x) is bounded). The six statistics per chord are continuously differentiable in L¹ near the baseline by bounded smooth composition and W>0. The implicit function theorem therefore restores all constraints exactly by small coefficients on the fixed interior directions. These corrections do not touch any measured endpoint. The densities stay positive. Strict convexity of b and strict expansion b′<0 persist wherever they held uniformly, since the pulse has b-increment with positive second derivative and nonpositive first derivative, and the disjoint interior corrections are small in C². The linear scale-factor reference has both strict margins. The perturbed reciprocal reference has no global energy guarantee.

The required A changes by b(0)/(b(0)+M) on all three spans of each history. Thus **none of the six short-list predictions is guaranteed within 1%**, even though the full distribution succeeds on all six. This argument allows sharp endpoint variation and no fixed curvature bound. It is an existence proof, not a numerical solution of 36 equations. Finite-width FLRW moments are treated separately from these limiting identities.

## 5 · Any finite menu of ordinary order averages

**A, with the last derivative step P.** Consider a finite menu of expected bounded functions of the finite interior order with fixed tips, including fixed-size conditional pattern probabilities. Polynomial growth in total count is also allowed. In a fixed conformal chart these maps are smooth in the L¹ density near a positive baseline. Expand the Poisson series over tuples. Order indicators are fixed measurable functions, and absolute convergence of the series and its derivatives on bounded L¹ sets follows from the factorials. Conditional fixed-size denominators are positive. This includes all-pair counts and both tips. It does not include probes of endpoint fields, direct wave measurements or exact unbounded families of thinning rates.

Work in the open class of smooth positive profiles with strict focusing. Choose a baseline of largest differential rank r in that class, which exists since the possible ranks form a nonempty finite set. Choose r pivot outputs and r smooth interior bump directions with invertible derivative, possible by L¹ density. Use the same endpoint pulse and implicit correction as above for the pivots. With one sufficiently small width, the L¹ change is uniformly small for all heights. Invertibility persists and every corrected profile remains in the strict class. Along this smooth path the derivative of every other output is a linear combination of pivot derivatives by maximality of r. All are zero. **P** Transport.locked checks constancy on every finite height range from the differential span hypothesis. If rank is zero no correction is needed. Include W as an output. A can approach zero on this one calibration fiber.

This last result holds at **some** regular histories, without identifying which specific baseline maximizes rank for an arbitrary enlarged menu. It also applies to actual finite-width expanding FLRW diamonds for a target null chord from the same emission epoch, using the same one-dimensional density perturbation in conformal time. The measured timelike windows have bounded cross sections, giving bounded maps on L¹. For a normalized null-sheet error include the ray's W among the pivots or dependent outputs. There is no asserted degeneracy of the entire unbounded order law under complete observation. The [finite-exposure attack](endpoint/README.md) bounds its statistical distance instead.
