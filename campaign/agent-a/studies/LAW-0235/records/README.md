# Can static radiation records measure the ratio of space curvature to slow force?

[Follow-up on the minimum cosmic records requested in #504](pairs.md)
[Design](plan.md) · [Source follow-up](source.md) · [Evaluator](static.py) · [Numbers](static.log) · [Predecessor](../../LAW-0234/records/README.md)

**A differential clock and an independent spatial record can test a dimensionless gravitational response.** The clocks alone miss the static gravitational redshift. A calibration drift of about five parts in ten million in the charge counters can erase the distinction in both radial delays below. A second slow orbit can expose this rival.

## One site and three instruments

Use only the L metric, in a static patch outside a sphere. Write ds²=−A²dt²+B²dr²+r²dΩ² in areal coordinates and set c=ℏ=1. The X² material used in the cosmology is here a negligible test medium on a finite patch. Give it the steady solution φ=ωt, X=−(∇φ)²/2, P=C X². Its current J=−2CX grad φ has zero spatial flux and time-independent coordinate density. The proper phase rate v=√(2X)=ω/A and charge density C v³ vary in space. A finite medium needs boundary conditions, and cannot fill an asymptotically flat exterior at finite density. No autonomous construction of this support, the charge detector, or a storage device follows from the phase action.

* **Duration.** Count phase on a single static emitter between launch and reflected return. The one-way reading T is half the returned phase interval, assuming reciprocal radial propagation, negligible mirror delay and a static path. It equals the integral of dℓ=ωB dr/A. It needs no synchronization across radii. Inferred proper time at the emitter requires v there. For static proper clocks a common train of pulses gives ν_b/ν_a=A(a)/A(b). Counting those pulses relative to this same stationary radiation phase gives one at both sites because v carries exactly the same lapse dependence. A massive clock with an independently fixed proper rate supplies extra information.
* **Length.** On a uniform-phase slice read the charge N of an infinitesimal material cell with transverse side rθ, radial side s rθ, known small angular labels θ and aspect s from local diagonal angles. Then x=(N/(Cs))^(1/3)/θ=vr. This measures the optical circumference divided by 2π in phase units. No test-ray duration enters this instrument. A material thickness inferred from the radial echo itself would invalidate the independence. Grant calibrated C, geometry, and delivery of cell records. Spatial gradients require centered small cells or an extrapolation. Recovering r separately needs v.
* **Slow force.** A massive freely orbiting tracer is an additional postulate. Measure its angular slope dψ/dφ by recording repeated passages in the same annulus, in radians per phase. For circular geodesics h=(x dψ/dφ)²=rA′/A by the radial geodesic equation. This is the squared speed measured by the static observer. The monotone optical region has h<1.

For continuous, calibrated rings the light and spatial comparison gives

    D=dx/dℓ=(1−h)/B,
    Γ=(1−D²/(1−h)²)(1+2h)/(2h).

This is an exact dimensionless local metric diagnostic for h>0. It equals one for Schwarzschild. At weak field it compares the spatial potential to the acceleration scale. Generally interpreting Γ as a constant post-Newtonian parameter requires a specified metric family. Estimating a derivative in the presence of noise is difficult, so the worked test uses finite intervals.

## Finite radius challenge

Write M for the slow gravitational length GM_source, not a Planck mass. Use the templates A²=1−2M/r, B⁻²=1−2γ M/r for γ=1 and [the parent unscreened ratio](../../LAW-0234/epochs/README.md) γ=(2+p)/(4−p)=.503252404. The second template is an extension of first-order coefficients for instrument design. It is not a nonlinear solution of the tree. The weak-field comparison presumes the extra modes remain light across the apparatus and the short-distance slow normalization applies. Higher-order terms in an actual solution have to be recomputed. The two templates have exactly the same circular frequencies at fixed r and the same redshift. Here Γ=γ.

From the first ring recover the dimensionless mass μ=ωM=x h/(1+2h)^(3/2). This follows from h=M/(r−2M). Invert x=ωr/√(1−2M/r) on r>3M at other rings. All radii quoted below are generator labels. Only orbital phase, cell, angle and echo records enter the inversion. In units μ=1 take a source radius 500000 M, and r₀=10⁶ M. No delay is fitted. Use the phase residual T−[x(b)−x(a)]. The leading response on a doubled radius interval is (1+γ)μ ln 2.

| Radii | Schwarzschild residual | Unscreened template | Difference |
|---|---:|---:|---:|
| r₀ to 2r₀ | 1.38629711 | 1.04197711 | .34432000 |
| 2r₀ to 4r₀ | 1.38629574 | 1.04197614 | .34431960 |

[Arb enclosures](static.log) integrate (1−2M/r)^(-1/2)(1−2γM/r)^(-1/2) through cubic order. The positive tail is bounded by the geometric series starting at (2M/a)⁴ times the interval width and phase frequency because each coefficient is at most its γ=1 value. The Schwarzschild enclosure includes the exact integral ω[b−a+2M ln((b−2M)/(a−2M))]. All four first-order predictions pass the frozen 10⁻⁵ relative tolerance. At the main study's compactness 2.12×10⁻⁶, take r₀ twice the source radius. The phase gaps are .34432005 and .34431962. The independently calibrated proper redshifts are 5.30×10⁻⁷ and 2.65×10⁻⁷ in either template. This radial design is distinct from a near-conjunction light-deflection or frequency experiment.

## Failure controls

**An exact photon rival.** Set g′=Ω²g, preserve φ, and relabel r′=Ωr. All angles, null paths, causal ordering, phase and charge flux records coincide. The current rescales as Ω⁻⁴ and the coordinate volume density as Ω⁴. A proper-volume event process can also be matched by compensating its intensity. For σ=d ln Ω/d ln r one gets B′=B/(1+σ) and h′=(h+σ)/(1+σ). Hence D is unchanged. An orbital measurement fixes the conformal slope at its own radius. It cannot fix that slope everywhere.

Choose ln Ω=−(M/2r)(1−r₀/r)². Both the value and derivative agree with the identity at r₀, and the scale agrees asymptotically. The first orbit is identical. At 2r₀ the held-out h ratio is .87500018 and the reconstructed local Γ changes from .50325 to .71800. The second orbit distinguishes the rival. This is a kinematic alternative with the same test-field equation. The metric need not solve the tree or have the same asymptotic gravitational charge. Even complete orbital slope data permit a constant overall change of the metric units in the absence of an independent dimensional standard.

**A faulty ruler can also hide the delay.** Keep the first radius intact. For each outer ring of the unscreened template solve T_GR(r₀,r′)=T_true(r₀,r) with the same fitted μ. Choose the mark response gain [x(r′)/x(r)]³. The two enclosed gains lie near .999999483521. These give exactly the GR prediction on both arms by additivity. This alternative spends two station calibrations and does not match the entire optical data set. It predicts an angular frequency in phase units about 2.58×10⁻⁷ higher than the true one at the next ring. The comparison needs control of nongeodesic accelerations, ring identity, and clock and shape errors to that precision. A drifting C, aspect calibration or unmeasured reflection latency supplies other systematics.

**Exposure.** As a design bound, use independent unbiased Poisson samples with equal mean total accepted count K at each end, noiseless phase and known first-orbit normalization. Linearizing x in the counts gives one-way variance (x_a²+x_b²)/(9K). A one-sided 3σ test with 90% power requires a gap of about 4.28155 standard deviations, or K≈8.59×10¹³ and 3.44×10¹⁴ per ring on the two arms separately. For equal phase and ruler variance contributions double those counts and keep one-way phase rms below .05687. For a single global fit sharing a ring the two residuals are correlated. The tolerated fractional systematic per radius if two opposite biases consume one nominal rms is just 2.68×10⁻⁸ and 1.34×10⁻⁸. These calculations grant independent marks, fractional phase, complete delivery, no discarded trials, negligible orbital error and controlled shape. There is no such count or loss law implied by X².

In a conditional energy check assign 10¹⁵ units of actual charge to a cube with θ=10⁻⁵ at one station. Its energy is 3vN/4 since ρ=3Cv⁴/4. The stress ratio 8πGρ r³/M is 6πN(ℓ_P/M)²/(Aθ³) for μ=1 and ℓ_P²=G. For this local estimate M/ℓ_P above 4.35×10¹⁸ suffices for a ratio below 10⁻⁶. Charge is continuous in the action. This estimate supplies neither 10¹⁵ independent samples nor energy accounting for the supports, finite bath, orbit preparation, storage and return channel.

Run **bash replay.sh**. Seven Z3 checks give six unsat and one sat. They check the stipulated algebraic relations. The test-field model, post-Newtonian interpretation, measurement feasibility and statistical assumptions are external to the solver. A fundamental metric with identical joint records remains possible.
