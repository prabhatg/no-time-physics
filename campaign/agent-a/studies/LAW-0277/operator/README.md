# Can changing the order kernel remove exponential growth?

**Yes for a mean retarded chain operator.** For every additive scalar mass and every 0 < ℓ/L ≤ .01 the repaired four-dimensional rule has no exponentially growing plane wave on the flat Poisson mean. Replacing its first two layer weights by ordinary links restores a growing mode at .01. The repair also removes the ordinary real low-energy massive poles. Stability alone does not recover particle physics.

[Protocol](design.md) · [Finite-density extension](extension.md) · [Proofs](Stability.lean) · [Axioms](Stability.log) · [Certificates](check.py) · [Numbers](check.log) · [Replay](replay.sh)

## Which family?

[Aslanbeigi, Saravani and Sorkin (ASS), §§3.5–4](https://arxiv.org/pdf/1403.1622#page=18) prove the two-dimensional case and explicitly report finding **no stable four-dimensional choice**. A stable member of their four-dimensional finite-layer class is an open target here. There is a further analytical restriction. For nonzero contact a, [ASS Eq. 3.16](https://arxiv.org/pdf/1403.1622#page=13) gives F(z)=a+O(z⁻²) at large positive spacelike z=L²p² in four dimensions. Thus y=−1/F+1/a is O(z⁻²). A positive unsubtracted spectral sum after removing the contact, with a unit massless pole, would imply y≥1/z. These contradict at large z (Lean uv). The result rules out this particular positive representation even for a putative stable solution. It allows other subtractions or loss of positivity and does not prove a growing mode.

We enlarge the class by allowing **paths**. Work with signature −+++, density ℓ⁻⁴, δ=ℓ/L, b=1/(2π√6), and define a matrix G on an order. For y preceding x assign bδ² times 3 if the open interval contains no points, −4 if it contains one and 0 otherwise. All other entries vanish. Compare [the ordinary link prescription](https://arxiv.org/pdf/2207.01080#page=16) with weights 1,0. Define Pᵢ=G(I+iG)⁻¹ for real i=1,4 and

    F = −2[I−P₁/3−8P₄/3] = −2(I+2G)[(I+G)(I+4G)]⁻¹ .

Use (F−xI)φ=0, x=(mL)². On finite orders the inverses are terminating retarded sums. The ratios are design inputs. They provide interlaced poles in the scaling limit. A four-event chain and a diamond with identical outer counts yield respectively .055122 and −.0396 for the outer element at bδ²=.01 in an algebra test. Thus the operator escapes the finite-layer restriction. The finite order needs source or boundary data for nonzero evolution.

In the infinite Minkowski Poisson mean, the products along each path use disjoint open intervals. Conditional on the path vertices the counts are independent. Integrating the ordered intermediate vertices with their Poisson densities consequently gives convolution powers of the mean one-step kernel. For large positive Laplace damping even the absolute precursor has transform norm tending to zero (bound the interval weight by 4 and integrate the damped cone). This justifies the geometric sums there. Use their retarded analytic continuation for the mode test. In particular the contact term and the resolvent poles must be checked separately. This statement does not replace the inverse of an arbitrary random matrix by the inverse of its expectation.

## Scaling limit and rival

The mean G tends to 1/z for fixed z away from the cut as δ→0. Then F=−2z(z+2)/[(z+1)(z+4)]. At x=0,

    −1/F = 1/2 + 1/z + (1/2)/(z+2).

Both poles have positive weights. For x≥0 the numerator of x−F is Q=(2+x)z²+(4+5x)z+4x over the same denominator. Lean checks reality of its roots, excludes growth for z=k²+(t+iw)² with real k,w and t>0, and checks the interlacing signs. For positive x the roots are in (−1,0) and (−4,−2) by continuity. The numerator of 1/(x−F) and Q′ agree in sign at each root, giving positive weights. The competing F=−(4/5)z(z+5)/[(z+1)(z+4)] restores O(z⁻²) contact approach. Its inverse with the same overall minus sign has a residue −1 at −5. This negative control has real poles.

## Finite-density proof

The additional test changes that conclusion about poles. Let w=δ²z, c=π/24. By the [parent transform](../../LAW-0276/operator/README.md), the precursor symbol G=δ² k(w) has

    k(w) = (4πb/√w) ∫₀∞ s² K₁(√w s) e^(−c s⁴) D(c s⁴) ds,

where D(t)=3−4t for the repair or 1 for plain links. The root condition is

    4xG²+(4+5x)G+(2+x)=0 .

Lean finiteReal and finiteNegative show every such G is real and ≤−1/4. The possible singularities −1, −1/4 of F obey the same test. For growing modes with real spatial momentum w is positive real or off the real axis. We exclude the forbidden G values there by splitting at q=.01.

* For |w|≥q, the [integral representation of K₁](https://dlmf.nist.gov/10.32#E8) gives |K₁(y)|≤√(π/(2|y|))+1/|y| for Re y≥0. Indeed write K₁(y)=√(2/y) exp(−y) ∫₀∞ exp(−t) √t √(1+t/(2y)) dt by substitution for positive y, then analytic continuation. Use √(1+t/(2|y|))≤1+√(t/(2|y|)). Integrate against 3+4cs⁴. The resulting gamma integrals in check.py give |G|≤.07275 by Arb.
* For 0<r=|w|≤q use the [K₁ series](https://dlmf.nist.gov/10.31#E1) as in the parent study. Both rules retain the same 1/w term. Write k=1/w+Σ wʲ[aⱼ log(w/4)+dⱼ]. In the parent's coefficients replace its b by the b here, omit the diagonal subtraction, and take P(u)=3−4u or 1 respectively. This follows by integrating the powers with u=1+j/2, and the log moment by differentiating the gamma integral. P(1/2)=1. For the repair a₀<−.389 and d₀>−2.
* For w=r exp(iθ), 0<θ≤π, the imaginary part beyond j=0 is bounded in absolute value by θ Σ qʲ[j(|aⱼ| log(4/q)+|dⱼ|)+|aⱼ|] over j≥1. Use |sin(jθ)|≤jθ and monotonicity of rʲ log(4/r). Arb gives a sum <.027. Thus Im k≤−sin(θ)/r−(.389−.027)θ<0. Use conjugation below the axis. On the positive axis the same sum bounds the absolute remainder and k≥100−2−.027>0.
* The code evaluates 40 terms. For j≥40 use Γ(u)≤j!, c^(−u)≤8·3ʲ, |P|≤3j, |P′|≤4, and absolute digammas ≤j+1 by recurrence. The angular sum tail or absolute series tail including the cut is below 2000 N⁴(3q/4)ᴺ/(N+1)! for N=40 by a geometric bound on successive majorants (ratio <.001). The same absolute bounds justify termwise integration by bounding the absolute log moment using |log t|≤t+1/t in the Gamma integral.

This proves the exclusion analytically with interval constants. It covers continuum mean plane waves, without a proof of bounded driven response at all times, stability of individual sprinklings or interacting quantization. At finite δ the positive-axis ultraviolet falloff of G is O(z⁻²) by the same integral after rescaling s and using exponential Bessel decay. The spectral objection therefore applies again. The two limits do not commute.

**Failure preserved.** For plain links the log coefficient changes sign. At δ=.01 the code encloses a zero of G+1/2 at z≈−2.00140739+.00049051934i. On a radius 10⁻²⁴ circle the truncated center residual plus radius times the slope variation on the circumscribed square plus the series tail is below 2×10⁻²⁴ times the linear term. Rouché gives one zero, hence a massless instability LΓ=.0001733637883 at zero spatial momentum. The finite-density repair was specified separately before this score.

## Particle benchmarks

Arb enclosures of [F(−x−i0)−x]/x rounded here, using the same inputs as LAW-0276. The mass shift is the fractional light pole mass change in the δ→0 theory. The massive rows are scalar diagnostics. At finite δ the imaginary part on the low timelike cut never vanishes for F because Im G>0 on its lower edge and each Pᵢ has positive imaginary part there. Hence **no ordinary real pole** anywhere in 0<−δ²z≤.01 for real additive mass. A cut value is not a measured width.

| Benchmark | 1/L TeV | Limit change | Limit mass shift | Repaired δ=.01 change |
|---|---:|---:|---:|---:|
| Photon | both | null | 0 | null |
| .05 eV neutrino | 10 | 1.875e−29 | −9.375e−30 | 1.88217e−29 + 3.06186e−33 i |
| .05 eV neutrino | 100 | 1.875e−31 | −9.375e−32 | 1.88262e−31 + 3.06186e−35 i |
| 125 GeV Higgs | 10 | .000117204 | −.000058590 | .000117305 + 1.91411e−8 i |
| 125 GeV Higgs | 100 | 1.17188e−6 | −5.85937e−7 | 1.17316e−6 + 1.91367e−10 i |
| 173 GeV top | 10 | .000224529 | −.000112220 | .000224714 + 3.66719e−8 i |
| 173 GeV top | 100 | 2.24468e−6 | −1.12234e−6 | 2.24707e−6 + 3.66556e−10 i |
| Gravitational wave | both | null | 0 | null |

F∼−z preserves the luminal branch if applied to transverse photons and tensors. No universal dispersive delay follows for Fermi or gravitational-wave detectors. The limiting second shell starts at √2/L and is absent as a real pole near that scale at finite density. Recoil, stochastic broadening, the Dirac equation, gauge transport, tensor variation and emission spectra would require additional laws. IceCube timing alone cannot measure the scalar inverse at a chosen off-shell invariant. The sign and scale of a calibrated multi-invariant line shape would test this extrapolation. There is no new top or Higgs mass prediction.

Run bash replay.sh with the parent environment. The eight Lean statements and six Z3 outcomes concern algebra. The transform, inequalities and Rouché application use analytical reasoning and Arb enclosures. The precursor series uses the parent Bessel method with changed coefficients.
