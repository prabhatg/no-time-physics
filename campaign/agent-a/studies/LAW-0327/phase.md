# From local stress to a four-pulse prediction

[Protocol](plan.md) · [Source results](source.log) · [Rays](rays.log) · [Lean phase identities](Echo.lean) · [Stress algebra](Stress.lean)

## A time-dependent source for the two parent spheres

Adopt the spherical Einstein equations, as in [Herrera et al.](https://arxiv.org/abs/gr-qc/0403006). Use G=c=ℏ=1, u=r/R, R=10, M=1, C=2M/R, F=1−Cu², ρ=3M/(4πR³). The spatial metric is fixed. Take ds²=−N²dt²+R²du²/F+r²dΩ² with regular center, exterior Schwarzschild normalization and N(1)=√(1−C). There is no radial energy flux. The lapse can vary with time without changing the slice geometry or its zero extrinsic curvature. In this sector the energy equation is satisfied by constant density. The radial Einstein equation and momentum conservation require, with pressures divided by ρ,

$$\nu_u=A+3A p,\qquad
p_\perp=p+\frac{u}{2}[p_u+(1+p)\nu_u],\qquad
\nu=\log N,\qquad A=\frac{Cu}{2F}.$$

Set a=.05(1−u²)/2, B=3Aa. Each element has proper frequency ω(u)>0, phase θ starting at zero and p=a(1−cos θ). At the surface p=0. Choosing this local constitutive law and initially aligned phases is an assumption. There is no external phase reset during evolution. Oscillating gravitational pressure is an established idea, for example in [ultralight scalar timing](https://doi.org/10.1088/1475-7516/2014/02/019). This specific sphere and pulse test are model calculations.

Differentiate θ_t=ωN with respect to u and integrate in local phase. The gradient D=θ_u satisfies

$$D=L\theta-B\sin\theta,\qquad L=(\log\omega)_u+A+B.$$

At every interior point u, the angular stress contains uaLθ sin θ/2. The rest is bounded. Sampling at π/2+2πj proves L=0 if stress remains bounded through arbitrarily many windings. Lean proves the unbounded-sequence implication and algebra, conditional on the differential equations. At u=.6 a constant proper gap exceeds unit angular stress at the sampled index 476, and a log-gradient error .001 does so at 32241. These are witnesses, not first-exit times. Finite duration, damping, additional support and changes to the waveform evade uniqueness.

Let I(u)=∫ᵤ¹B dv and Nₘ(u)=√(1−C)[(1−C)/F]¹ᐟ⁴ exp(−I). Then ωNₘ=Ω is spatially constant. The exact solution uses the continuous branch through each period,

$$\tan(\theta/2)=e^{I}\tan(\Omega t/2),\qquad
N=\frac{N_m}{\cosh I-\sinh I\cos(\Omega t)}.$$

This resembles Tolman scaling with the **mean** lapse. The oscillators are a prepared nonthermal state. The central cycle mean .8441948913 is the geometric mean of .8458970108 and .8424961969 from #693. The required center/surface proper-gap ratio is 1.0595032. The two original spheres now occur every half cycle. The central lapse and harmonic algebra were evaluated with 160-bit Arb balls. Independent radial integration on 201 radii and 128 phases reproduces the solution and a centered-difference angular balance residual below 10⁻⁷. The proper radius is always 10.36748. The exterior and mass profile are fixed.

For a bound valid between samples put q=u² and d=.05(1−cos θ)/2. Substitution gives

$$p_\perp=d(1-2q)+\frac{q}{20F}
 [1+4d(1-q)+3d(2d-.05)(1-q)^2].$$

The bracket lies between 1 and 1+.2075(1−q). For q≤1/2 this gives 0≤p⊥≤.05(1−2q)+1.2075q/16≤.05. For q≥1/2 the lower bound is .05(1−2q)+q/20≥0 and the upper is q[1+.2075(1−q)]/16≤1/16. At C=.1 and .02 the same radial drive needs some tangential tension. No stability to arbitrary perturbations has been established.

## Light follows a local phase map

On each outward or inward null leg,

$$\frac{d\theta}{du}=-B\sin\theta\ \pm\frac{R\omega}{\sqrt F}.$$

This uses local phases, with spatial profile and calibrated gaps as inputs. Let v=(sin(θ/2),cos(θ/2)) and h=±Rω/√F. Up to normalization v is transported by the matrix with rows (−B,h)/2 and (−h,B)/2. Its trace vanishes, so the transfer U has determinant one. Composition holds across a prompt reflection. Pair determinants are half-angle sines. Ray normalization cancels in

$$\mathcal C(1,2,3,4)=\frac{\sin[(\theta_1-\theta_3)/2]\sin[(\theta_2-\theta_4)/2]}
{\sin[(\theta_1-\theta_4)/2]\sin[(\theta_2-\theta_3)/2]}.$$

Thus three distinct phase pairs predict the fourth modulo 2π. Degenerate quartets are excluded. [Echo.lean](Echo.lean) proves determinant preservation through arbitrary finite link lists and cancellation of individual rescalings. The continuum lift is analytical. For a surface echo the received/emitted frequency ratio is ‖Uv‖², a constant plus first cosine and sine harmonic of **emission** phase. Their coefficients obey c₀²−c₁²−c₂²=1. An instantaneous endpoint lapse ratio is generally incorrect.

[Direct checks](rays.py) compare three methods, integrating coordinate time along the ray, phase along the ray, and the linear lift. Interval differences check the derivative independently. At Ω=.12, .37 and 1.1, all three return ratios reproduce 1.685943788211 to 10⁻⁸. At .12 the radar half-round-trip proper duration ranges 10.76645–10.78651 while proper radial length stays 10.36748. A fixed delay gives the invariant too, but misses the modulation.

**Rival.** Add 2aδ sin²θ to radial pressure with δ=.2. It vanishes at both endpoint configurations. The mean gradient is A+(1+δ)B and bounded stress now requires D=−B(sinθ+δ sin(2θ)/2). The conditional geometric-mean result changes to a weighted geometric mean. At .12 the ratio changes by −.000819478 and a second redshift harmonic .00065228 appears. At .37 and 1.1 the ratio shifts are only +.00001159 and −.00000341. The low frequency is the more discriminating apparatus.

## What a detector could distinguish

[Shot trials](readout.dat) assume repeatable quadratures and known launch phases. At half efficiency, 256 batches of 2²⁰ attempts per phase per quadrature give a batch SD .001756, SE .000110 on the mean. The single-harmonic simulated mean is .34 SE from the prediction. The rival mean falls 7.05 SE below that prediction in its own data. These are synthetic sensitivity calculations. A common 80% visibility costs precision.

[Additional instrument attack](bias.log) after the [separate freeze](systematics-plan.md) found a Y/X gain .9988580584 that copies the rival quartet. Swapping physical quadratures, undoing the permutation and averaging the two raw vectors cancels a stable linear gain exactly. A fifth launch at 2.40 radians gives the imitation a .00027252 discrepancy in the alternate quartet. This is below one batch SD. A .001 rad phase shift of the fourth return alone produces a .000604 error. Unknown phase-dependent delays or an arbitrarily warped clock can defeat the test. Use a programmable two-channel delay emulator with three calibration pulses, a fourth prediction, reciprocal channel swaps and a fifth phase before interpreting a deviation.

There is a scale degeneracy. R,M→kR,kM and ω,Ω→ω/k at fixed compactness and scaled density preserve the phase equation. Absolute duration needs a frequency standard. Absolute length needs, for example, a calibrated shell circumference measured in material units. A prescribed fundamental metric with the same solution has all these statistics.
