# Which Higgs background and how much running?

**With the inherited tree action the Higgs stays broken.** Seven new flavors are light at the origin below the up-quark threshold. Ten flavors apply briefly in the running. Giving the extra fermions enough mass enhancement to restore the inflationary source also destroys the assumed seven-light-flavor expansion over the inherited approach. A new Higgs portal provides a different, transverse source at a quantitative price.

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/568) · [Design](design.md) · [Domain extension](domain.md) · [Calculation](phase.py) · [Results](phase.log). Run `bash replay.sh`. GeV units. Arb checks inequalities at 160-bit precision, Z3 checks a dimensionless sum and counterexample. Running and prior propagation are numerical. Printed digits are rounded.

## Higgs selection and an exploratory transverse force

Let h be the neutral Higgs amplitude with |H_SM|²=h²/2. A deformation of the [parent action](../../LAW-0262/README.md) has Higgs mass coefficient

    −μ² + κ(r²−f²) + ξ R,    R ≈ 12H²,    μ²=125²/2,   λ=μ²/246².

Here r=|Φ| and κ is a portal distinct from the parent quark decay mixings. This tree test uses the cold-matched quartic λh⁴/4 and assumes a settled Higgs. For κ=ξ=0 the origin vacuum retains v=246, with m_h/H about 2.18×10⁸. The de Sitter temperature scale H/(2π)=91.35 eV is far below the electroweak scale. No prior thermal bath, metastable high-field excursion, threshold-induced shift of μ², or finite switching time is modeled. At κ=0, ξ≈1.98×10¹⁵ would be needed for restoration. At ξ=0 the critical κ is −3.42×10⁻¹⁵. Both coefficients require independent matching. Even a positive κ=3.42×10⁻¹⁵ gives a local curvature shift of 1256 H² at the broken origin. The minimal choice is a boundary condition, with no demonstration of radiative stability.

**An alternative that matters for the two-field path.** Place the portal in the matter metric as in the parent Higgs action. For ξ=0 put z=κ f²/μ², D=μ²v²/4, A=exp(Y/(√6 M)), w=1+z(1−r²/f²). Eliminating h at its minimum gives

    ΔV_H = A⁴ D [1−max(0,w)²].

This subtracts the cold Higgs vacuum energy in the matter frame. At fixed r=f the term vanishes for every angle, although the radial minimum will require rematching. The separate Einstein-frame vacuum subtraction cannot remove the Y derivative. In the restored branch the force from this term alone is −39492 S along Y, with S=3H²a. The broken branch gives

    F_Y/S = 39492.019 [(1+z)²−1],
    δm_X²/H² = κv²(1+z)/H² = U.

The corresponding Y curvature adds 16ΔV_H/(6M²H²) to U, negligible here. The shift from the quartic coefficient −D z²/f⁴ is also negligible compared with 2G⁴/f⁴ at these small portals.

| F_Y/S | z | κ | U | Required b for effective .017553846 |
|---:|---:|---:|---:|---:|
| +1 | +1.266071×10⁻⁵ | +4.329325×10⁻²⁰ | +.00795328 | .02020494 |
| −1 | −1.266087×10⁻⁵ | −4.329380×10⁻²⁰ | −.00795318 | .01490279 |

The fitted b changes by U/3, about 15.1% of the previous value. These two choices cost a signed portal and impose a relative Higgs mass-squared displacement of about 13 parts per million. The latter is a small coupling, with no specified probability of tuning. At fixed H and prescribed central speed set only by the tilt, d ln P/d ln |κ|≈−2, so a 1% power tolerance corresponds to about .5% on |κ|. This estimate excludes trajectory transfer and loop matching. Independent variation of G or other sources creates degeneracies. This mechanism supplies an orthogonal force without establishing the field orientation or any initial distribution. It does not by itself sustain the old signed X trajectory.

## Flavor counting and the missing enhancement

Use the [parent one-loop step formula](../../LAW-0264/flavors.md) for a reference Λ₇=10.4791 keV with interval 5.2505–17.2186 keV under the parent light-mass and Λ₃ variations at fixed DUUQQL masses. Even its upper end is below the smallest input up-quark mass 1.5 MeV. The massless approximation at that scale includes only the new seven. With h=0 the formal Λ₁₃=2.288×10⁻¹³ GeV is far below H. None of these one-loop scales measures a phase transition.

For a separate perturbative stress take t=ln μ_RG, p=α_s/(4π) and the [MS coefficients, Eqs. 7–9](https://arxiv.org/pdf/hep-ph/0406305#page=4),

    d ln α_s/dt = −2p [(11−2n/3)+(102−38n/3)p],
    d ln m/dt   = −8p − 2(202/3−20n/9)p².

The two-loop zero is formally α*=2.208 at n=10 and .4679 at n=13. It is absent for n=7. None is evidence of a nonperturbative phase. In lattice simulations of **ten massless flavors**, [Hasenfratz et al.](https://arxiv.org/abs/2306.07236) report a gradient-flow zero at g²=15.0(5) and γ_m≈.6 there. This is empirical information on that lattice theory. A gradient-flow coupling cannot be compared directly to a strong MS coupling. Neither the mass spectrum nor the running time here matches the massless fixed point.

Use continuous step matching and α_s⁻¹(91.19)=8.47±.10 in the cold vacuum, retaining only QCD. Evolve through the top, five new 45 TeV and two 300 TeV thresholds. Match the UV coupling at 300 TeV and run down with all seven extra species active at the origin. Set SM thresholds at fixed 173, 4.18, 1.27, .093, .00467 and .00216 GeV. Threshold positions ignore mass running and finite jumps, and the new Yukawas are normalized at the high endpoint for this stress. No full evolution of the Higgs sector, electroweak terms, pole-to-running conversions, gravitational effects or nonperturbative errors enter. The independent input α_s and the one-loop Λ₃ box serve different estimates.

* At v=246 the ten-flavor window spans charm to strange. The central α_s goes from .0830 to .09694. Concentrating all enhancement there would need γ=3.087 and γ=.6 gives a factor 4.80. A constant γ=.364 across the entire 45 TeV to Λ₇ range would give the desired factor, but the theory spends most of that interval outside the ten-flavor regime.
* Running the masses from 300 TeV with the two-loop formula yields factors 5.05 at α_s=.3 and 7.72 at .5. Extending to α_s=1 gives 15.24, an uncontrolled stress. Halving the log step changes all outputs by less than one part in 10⁸. This tests integration error only.
* In the restored branch all thirteen remain active down to H and α_s(H)≈.1184 centrally. The perturbative evolution supplies no strong-coupling source there. No proof of the absence of a condensate follows.

## Why a large mass enhancement alone is insufficient

At the same low renormalization scale write Σ=C Λ₇³ and mᵢ(X)=yᵢ|X|. The condensate and mass have inverse running, so use the enhancement only once. To match the forward force require S=Σ sum yᵢ. If every mᵢ(X)≤.1Λ₇ then

    S |X| ≤ .7 C Λ₇⁴.

The dimensionless factor .7 is sharp for arbitrary ratios. For fixed DUUQQL ratios the bound improves to .275. At |X|=a=.002030978105 and central Λ₇ this allows .002071 or .0008135 of the target at C=1. With the threshold box and even C≤10, arbitrary ratios still fail for |X|≥a/4. An initial stronger guess extending this last assertion to .000254 GeV fails at the largest Λ₇ with arbitrary ratios, where up to 1.207 of the target is allowed. The fixed-ratio ceiling there is .4742.

For a universal mass enhancement K, the central S requires C K≈3196. At C=1 this means m_U(a)/Λ₇≈123, so the linear chiral expansion only reaches |X|≈1.65×10⁻⁶ GeV under the .1 rule. A large low-energy constant C at fixed small masses has a different interpretation. That case remains open. The .1 rule and formal Λ₇ are modeling choices, and the bound does not exclude genuinely different strong dynamics or a larger confinement scale.

## Prior transfer and freeze radius

Use equal prior weights at z=0 and −2, ξ uniform in [−1,1] independent of γ uniform in [0,1]. Use ξ only to test the branch sign. Assign a chiral phase with the inherited Dashen condition if broken and none if restored. This assigns a cusp weight of .5 **by hypothesis**, falling to .5p if the conditional phase probability is p. There is no measured prior on the portal. The restored branch fails the transverse tilt control unless separately matched.

For C=1, Fπ=Λ₇ and K=lever^γ the U-pair curvature reaches H² in magnitude at |X|=H² f/(600000 K Λ₇). This is a local scale, with no guarantee of dynamical freezing. For fixed calibrated mass ratios, U, Q and other modes need not freeze together. Radius and chiral limit scale as 1/K. Conditional on the broken phase,

| Lever for this alternative prior | U radius 5%, 50%, 95% in GeV | Pr(force ≥ S) | Pr(chiral at a) |
|---|---|---:|---:|
| Charm to strange | 6.61×10⁻⁶, 2.14×10⁻⁵, 6.95×10⁻⁵ | 0 | .3655 |
| 45 TeV to Λ₇ | 5.59×10⁻¹⁴, 1.21×10⁻⁹, 2.61×10⁻⁵ | .6362 | .0431 |

Multiply conditional weights by .5 for the stated phase prior. Both priors give zero probability to simultaneous slope success and chiral control at a. Even the K=1 U radius is only .00007919 GeV versus the .000254 GeV stopping benchmark. Matching the slope at C K=3196 reduces that radius to 2.48×10⁻⁸ GeV at fixed Fπ. A different Fπ rescales the result quadratically. These sensitivity calculations have no posterior or measured likelihood attached.
