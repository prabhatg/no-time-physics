# Can the angular anomaly pay for the radiation?

**At most 7.34×10⁻¹⁶ of G⁴ can appear as angular kinetic plus gauge radiation at first arrival** under the monotone, closed energy assumptions below. This bound includes backreaction at the level of homogeneous energy exchange. It applies even if each gauge helicity is unstable at some point. Later radial contractions, external sources and transfer from other matter sectors are distinct tests.

[Challenge (c), B #571](https://github.com/prabhatg/no-time-physics/pull/571) · [Design](design.md) · [Arb calculation](bounds.py) · [Log](bounds.log). Run `bash replay.sh`. The continuum reasoning is analytical. Arb checks evaluations, with no numerical extrapolation of an occupation spectrum.

## Available work without assuming a rate

Take a homogeneous complex field r exp(iθ), angular kinetic density K=r²θ̇²/2 and nonnegative gauge radiation R. Use the [lighter matched fall](../../LAW-0266/fall/README.md), G=1555848.307, M=2.435×10¹⁸, f²=.938272 M, GeV units. Isolate the exchange through θ with a constant anomaly coefficient. The topological interaction carries no independent metric energy. Include only traceless radiation with no sources other than the angular field. Assume a positive excitation energy description with vacuum subtractions incorporated in the matched local action. Neglect gradients in the *source* field. The scale factor a increases to one at exit. Dots are Einstein proper-time derivatives.

For angular work Q into radiation, including stimulated transfer or return of energy,

    K̇+(6H+2ṙ/r)K = −θ̇ ∂θV − Q,     Ṙ+4HR=Q.

On a monotone passage from positive r to f the radial term removes kinetic energy. Hence

    d[a⁴(K+R)] ≤ −a⁴∂θV dθ = −d(a⁴V)+V d(a⁴)+a⁴∂rV dr.

Use only the angular part of the potential in this identity. With z=r²/f², l=4/(√6 M), χ=(.0755 GeV)⁴ and W the parent portal plus −C z² ln z, C≈5.761×10¹⁸ GeV⁴, take

    V=(exp(l r sin θ)−1)W(z)+χ z²(1−cos θ)−S d h(r)(1−z)² g(θ).

Here S d≤3×10⁻¹⁵×.00042 GeV³, |g|≤1 and h is the nonnegative monotone chiral envelope ≤r. The aligned branch must be continuous along the path without unaccounted jumps. At f, V≥0. Write P=sup|V|, U=∫dr supθ|∂rV|. For b=1 or 1.2 and r≤bf let X=lbf. Use the bounds

    Wmax=2993+C/(2e)+C b⁴ ln b²,
    Wvar=2×2993+C/e+C b⁴ ln b²,
    P≤(exp X−1)Wmax+2χ b⁴+S d bf,
    U≤X exp(X)Wmax+(exp X−1)Wvar+2χ b⁴+3 S d bf.

These follow from the single peak of −z² ln z below one, the monotone tail above one, and the portal derivative. The factor (1−z)² has supremum one and total variation below two on both intervals. The use of b=1.2 beyond the first hit presupposes continuation of the same local potential. At b=1 the limits on P and U are 1.075×10⁹ and 3.223×10⁹ GeV⁴.

Assume at least 30 e-folds of monotone growth to the first hit with starting K+R≤2G⁴. This is a history condition motivated by the 32.93 e-fold trajectory. The result is

    (K+R)exit/G⁴ ≤ 2exp(−120)+(P+U)/G⁴ < 7.34×10⁻¹⁶.

For a shorter pass keep the actual initial redshifted energy. The bound controls the sum for **all** such gauge species. It does not require small θ̇. A rapid turn near small r can have very little energy. Radial transfer to a varying gauge kinetic term or directly to charged particles would add independent sources.

## Radial reversals can reopen the problem

Put L=∫max(−ṙ/r,0)dt and y=a⁴ exp(−2L), now using L accumulated from the start to each time. Multiplying the energy equations by y removes the potentially positive contraction term since ṙ/r+L̇≥0. On m monotone legs with r≤1.2f, ∫|dy|≤(1−aᵢ⁴)+(1−exp(−2L)). Including the endpoint terms gives

    (K+R)exit/G⁴ ≤ exp(2L)[2exp(−120)+(3P+m U)/G⁴].

This also assumes at least 30 e-folds since the starting state. To reach .95 on at most three legs would require L>16.0549. For a single contraction the radius would have to shrink by a factor exceeding nine million. For 201 legs the necessary L is only 14.1369 in total. The bound loses power for repeated pumping. It does not establish a resonance. Crossing r=0 invalidates polar effective dynamics.

## Independent helicity check

In conformal time η use the Abelian interaction −c θ F F̃/4. In Coulomb gauge the transverse circular modes solve

    A±″+[k²±c k θ′]A±=0.

One sign can be tachyonic at k/a<|c θ̇|. The sign selects helicity. See [Domcke and Mukaida](https://inspirehep.net/literature/1679252) for the importance of simultaneous charged particle production. To obtain a frequency-independent bound, vary the coefficients α,β of the free waves exp(∓ikη), imposing zero contribution from coefficient derivatives to A′. The diagonal terms of the resulting first-order equations are purely imaginary, and the off-diagonal magnitude is |c θ′|/2. With |α|²−|β|²=1 and vacuum start, d asinh |β|/dη≤|c θ′|/2. Thus for total excursion Dθ=∫|θ′|dη,

    n± ≤ sinh²(|c|Dθ/2).

This handles a variable speed and sign changes. At intervals of constant θ̇ it does not assume a fixed unstable momentum band. For two vacuum helicities of one species, integrating k³ n/(2π²) per helicity up to physical momentum Λ at exit gives R≤Λ⁴ sinh²(|c|Dθ/2)/(4π²).

| Vertex | abs(c) | Per-mode bound at Dθ=π | Necessary Dθ for .95 G⁴ below Λ=G, one generator |
|---|---:|---:|---:|
| Cold photon | .000868 | 1.86×10⁻⁶ | 5791 rad |
| Hypercharge | .002736 | 1.85×10⁻⁵ | 1836 rad |
| Weak | .005351 | 7.07×10⁻⁵ | 939 rad |
| Color | .009549 | 2.25×10⁻⁴ | 526 rad |

The cold value uses [the photon benchmark](../../LAW-0264/controls.md) 5.74×10⁻¹³ GeV⁻¹ times f, including the low-energy hadronic subtraction. The unbroken stresses instead use [anomaly weights](../../LAW-0264/flavors.md) (5/3,1,1) multiplying gᵢ²/(8π²) with gY=.36, g₂=.65 and α₃=.06 as [illustrative couplings](../../LAW-0264/thermal/README.md). Non-Abelian entries refer to linearization only. The band at G is a mathematical stress, well beyond some charged thresholds. One must resolve massive carriers, screening, conductivity, plasma masses, interactions and the loss of a local angular action as charged masses vanish. The excursion bound alone gives no ultraviolet-finite total energy and is not a thermal calculation. Neither a cold photon vertex nor vacuum initial conditions may be extrapolated blindly into hot matter.

## A settled hot angle draws energy from an existing bath

With r=f, neglect the cold potential and take a separate bath B with constant trace fraction 0≤ξ≤.03, no other exchanges and T=ξ f sin θ/(√6 M). From [the work equations](../../LAW-0266/heat/README.md), B=Bᵢ exp[−(4−ξ)n+T−Tᵢ] at n=ln(a/aᵢ). Use primes here in n. For outgoing free radiation R and any internal angle-to-gauge transfer,

    [exp(4n)(K+R)]′ ≤ −Bᵢ exp(−Tᵢ) exp(ξn) [exp(T)]′.

Integrate by parts using |T|≤D=ξ f/(√6 M). The additional energy divided by Bᵢ exp[−(4−ξ)n] is bounded above by exp(2D)−1<1.521×10⁻¹¹ after subtracting the redshifted starting K+R. This does not apply if the same radiation re-enters the bath and alters its dynamics. The [angular instability](../angle/README.md) can be fast while this energy budget remains tiny. Neither bound yields a reheating temperature or relic abundance. Helicity and phase records still require a supplied background history and calibrated momentum scale. A fundamental metric with the same records remains allowed.
