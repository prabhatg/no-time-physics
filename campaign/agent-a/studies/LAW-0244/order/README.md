# What fixes a span, and can a force profile serve as the ruler?

[Design](plan.md) · [B #526 extension](extension.md) · [Agent B](https://github.com/prabhatg/no-time-physics/pull/526) · [Evaluator](test.py) · [Output](test.log) · [Lean](Echo.lean) · [Proof log](Echo.log)

**A span becomes identifiable relative to a reference when a calibrated observation connects them.** Timing and unlabeled mechanical counts in the [four chains](../../LAW-0243/arm/README.md) lack that connection. A differential echo can supply it. A spatial force profile can do so too, with different assumptions. This is an independent mathematical attack on the previous examples and the proposed force and line comparison. All numerical examples here are synthetic.

## Minimal record theorem

There is no model-independent minimum list of record types. One could encode a complete coordinate map into one record. Here is a precise result for **ratio data**. Associate positive unknowns with vertices, e.g. spans, reference range, or clock periods expressed as light lengths if a propagation law has been supplied. A usable record fixes the ratio for one pair. Assume consistent exact readings, both edge orientations available, and no other constraints on the positive unknowns. Include the endpoints and reference of every desired comparison.

For any two solutions x and y, an edge ij gives yᵢxⱼ=yⱼxᵢ. Along a path the equality propagates by cancellation of the positive intermediate scale. Thus the ratio of any connected pair is unique. Conversely independent positive rescalings of each connected component preserve all readings. Every span relative to one reference is determined exactly when all belong to its component. On n required vertices a spanning tree suffices and is minimal, since removing a tree edge disconnects it and a cycle contains a redundant ratio. With additional nuisance vertices only paths between required vertices are essential. In noisy data, cycles test calibration and the error along a path can accumulate.

Lean checks path propagation and rescaling algebra. Z3 independently tests all 64 labeled simple four-vertex graphs with one fixed reference and planted values 1,3,7,13. There are 38 connected cases including 16 trees. The other 26 have an explicit doubled component. This theorem applies after instrument inversion. It does not count the many raw records that can be required to construct an edge.

| Record family | What identifies the edge | What can break it |
|---|---|---|
| Clock ticks during a mechanical trial | Duration relative to clock period | Unknown clock law, missed ticks or launch delay. No endpoint connection in the four chains. |
| Number of intervening bonds | Ratio to a common pitch if all pitches are identical | Unknown rest lengths. All four chains have three bonds. |
| Expected cone counts | A fourth-root duration ratio under stable homogeneous volume sampling of flat 3+1 diamonds | Independent intensities can absorb any ratio. Requires suitable tips and a spatial propagation law for a span. |
| Echo difference | Round trip relative to period, with fixed port latency removed | Delay specific to a particular path, motion or changing optical speed |
| Static force attenuation | Step relative to range after background removal | Additional poles, gap-dependent geometry, uncalibrated backgrounds |

## Two clocks and a free return

Keep the earlier M, K, phase-blind strengths and equilibrium preparations. Compare separate ideal clock streams with rates 10000 and 13000 marks per mechanical time, arbitrary start phases. The inherited first extremum at .62092127384–.62092127385 gives 6209.213 and 8071.977 nominal marks, each within one integer mark of the count. All four chains remain indistinguishable. The two streams check a rate ratio. A common rate drift can escape both.

For a separate equilibrium exposure use point mirrors released at rest with the endpoint separation and negligible recoil during each flight. The emitter's clock gates from launch to return. Subtract a local return with the same electronic delay. Vacuum speed is 1000. The count difference deviates from 2L times the rate divided by speed by at most two marks even with unrelated phases. In increasing span order the first stream predicts 223, 237, 243, 257 and the second 289.9, 308.1, 315.9, 334.1. Each stream alone distinguishes all four. The stronger equal-span pair remains tied on the external return. An internal mirror at the first bond gives 35 versus 85 in the first stream. The separation information entered through optical propagation.

An unmeasured extra reflection delay 17/5000 on the short path equates the 11.15 and 12.85 echoes exactly in both streams. A second traversal count can remove a fixed once-per-shot delay, but a per-bounce delay still accumulates. Independent reflector calibration is essential. Decisions assume one accepted launch with all marks and endpoints registered, negligible disturbances and local memory. Success is certain within the ideal disjoint envelopes. With delivery probability p and missing shots marked unresolved, success per preparation is p. No resource-free generator of the clock, impulses or markers is assumed.

## Force and line test using the same comparison clock

Take identical uniform parallel slabs with fixed thicknesses and areal densities. Integrate a weak static potential proportional to −exp(−r/λ)/r over the transverse infinite plane. The radial integral is 2πλ exp(−d/λ) at normal distance d. Differentiation gives the attractive pressure magnitude per product of areal densities as 2πGα exp(−d/λ) for thin sheets. For finite slabs average over both depths. The Newtonian constant is removed along with any affine offset. This idealization requires controlled parallelism and negligible edges. It is distinct from the historical torsion geometry.

At gaps d₀+jΔ, take Fⱼ=b+cj+Σ Aᵢ xᵢʲ with first-gap amplitudes positive and xᵢ=exp(−Δ/λᵢ) strictly between zero and one. Define Mⱼ=Fⱼ₊₂−2Fⱼ₊₁+Fⱼ. For one pole, four raw readings fix z=M₁/M₀ with M₀>0, hence Δ/λ=−log z. Three cannot do this with unknown amplitude and affine background, since each candidate x can use A=M₀/(1−x)² and then fit the first two readings by b and c. This identifies the step. The absolute initial gap still trades against amplitude. A span must participate as a step or known multiple of it to be ranged this way.

A rest line at ν cycles per second gives the common-speed prediction z=exp(−2πνΔ/c). For clock rate r and K vacuum round trips, a differential count N gives exponent π(ν/r)N/K. This prediction uses only ratios after supplying the wave, echo and stable clock laws. The inferred scalar speed relative to light is that exponent divided by −log z for a single relativistic pole with its own speed. No kinetic spread, dispersion or unknown line assignment is included.

At λ=36.3296113 μm take Δ=λ log 2=25.18177 μm. Echo difference is 167.995 fs and the rest frequency is 1.31335 THz. With two marks of count error and assumed relative ratio error 10⁻⁴, a 100 THz counter gives |δz|≤.0431 for one traversal pair and ≤.000076 for 1000. The 120 THz control gives ≤.000070 at 1000. These are hypothetical coherent counters, lossless mirrors and stationary gaps. A THz line is not a demonstrated phase standard.

## A fifth gap challenges hidden poles

Set wᵢ=Aᵢ(1−xᵢ)². The fifth reading supplies the exact null

    Q(z)=M₂−2z M₁+z² M₀=Σ wᵢ(xᵢ−z)².

Thus Q=0 forces every visible positive pole to have the same x. The weight at distance at least h in attenuation factor is bounded by Q/h². Infinite-range constants are invisible. Signed residues evade the theorem.

At z=1/2 the target Fⱼ=2⁻ʲ ties exactly at j=0…3 with

    −11/9+j/6+(2/9)(1/4)ʲ+2(3/4)ʲ.

At j=4 they give 1/16 and 5/64. At this z the coefficient absolute sum in Q is 9. Errors bounded by .0005 of the first amplitude give disjoint intervals of half-width .0045 around zero and 1/64. Even at |δz|≤.0001 the coefficient sum stays below 9.002 and the two noiseless Q values both shift by M₀ δz². A quadratic background restores the tie through j=4 with coefficients −85/27, 47/72, −1/24 and amplitudes 4/27, 4. A sixth gap breaks this tie. In general a polynomial background of degree p needs p+1 successive negative forward differences before taking the three positive moments. Z3 solves the ties and the evaluator substitutes the witnesses back into the force law.

## When four suffice even for a positive mixture

The first rival spends additional total coupling. If the absolute pressure gain, slab geometry, areal masses and sum of positive strengths are independently known, the same four readings already suffice. Let R=d₀/Δ≥0 and let T,U be thicknesses in step units. Divide by the known common pressure scale. Then wᵢ=αᵢ f(xᵢ), where

    f(x)=xᴿ(1−x)² E[x^(u+v)],    u,v independent uniform on [0,T],[0,U].

The reciprocal 1/f is strictly convex. To see this, set s=−log x. With moments in the exponentially tilted depth distributions,

    x²(log f)″=−R−2x²/(1−x)²+Σ_depth (Var(u)−E u).

For thickness T the tilted mean is 1/s−T/(exp(sT)−1) and variance is 1/s²−T² exp(sT)/(exp(sT)−1)². For s≥1 the variance is at most the squared mean by sT coth(sT/2)≥2, and the mean is below one. For 0<s<1 the finite-thickness correction to variance minus mean is nonpositive because 1−exp(−sT)≤T. Its infinite-thickness limit (1−s)/s² is strictly below 1/(exp s−1)² since exp s≤(1+s/2)/(1−s/2) by integrating the logarithmic derivative. Zero thickness follows directly. Hence log f is strictly concave.

For a single pole at z the two measured moments give Σwᵢ(xᵢ−z)=0 and Σwᵢ=M₀. The calibrated total requires Σwᵢ/f(xᵢ)=M₀/f(z). Equality on the strict supporting line forces every xᵢ=z. Lean checks this last implication given the supporting line. The calculus and instrument reduction are analytical. Independent depth quadrature gives a required total 1.709 times the nominal value for the four-gap rival at R=T=U=1. Unknown pressure normalization removes this extra constraint.

Run `bash replay.sh` in the parent environment, optionally with `--skip-lean`. Twelve Lean results cover algebra, bounds and path propagation. Z3 covers 45 exclusions and 29 satisfiable controls, including the 64 tiny graph checks. The ratio test never derives an absolute temporal or spatial scale. A fundamental metric generating the same records survives.
