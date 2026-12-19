# What a conserved record costs

[Protocol](gauge-plan.md) · [Charged chains](charged.log) · [Optimization and rivals](controls.log) · [Spectral follow-up](spectral.log)

## Common coupling

Use number-conserving hopping Tᵢ between adjacent sites. Gauge transporters may act on the bond. Other terms commute with the measured occupations, including the electric energy and density interactions used here. Rotate an initially pure qubit by exp(−iYΣαⱼnⱼ) with Pauli Y. Angles are in radians and all energies use supplied ħ and light speed equal to one. For one hop the pointer overlap is cos(αᵢ₊₁−αᵢ). This gives the exact change in field energy after ignoring the meter

$$W=\sum_i c_i(1-\cos\delta_i),\qquad c_i=-\langle T_i\rangle,\quad \delta_i=\alpha_{i+1}-\alpha_i.$$

Equivalently average the two opposite phase twists. A single signed phase kick in a current-carrying state can instead have either sign. The [control](controls.log) gives ±.8660 while the average vanishes. An active gradient with fixed transporter differs from a passive gauge change of both matter and link phase. The latter leaves all energies unchanged. Weak work equals half the expectation of the double commutator of the angle generator with H, checked separately on the ground state. Costs here exclude the pointer hardware.

With independent local pure probes rotating by the same angle α per occupation, a hop rotates two probes and leaves overlap cos²α. For a binary site, D=|sin α| distinguishes its two possible records by trace distance. Thus the cost is D²Σcᵢ. On the flat unit ring Σcᵢ=n/sin(π/n) grows as n²/π. At n=1024 a perfect local readout costs 333773 energy units, while the single smooth pointer costs about .12566. The latter carries at most one qubit's accessible classical information. At fixed work D must tend to zero like 1/n or faster for this independent local readout. This is distinct from increasing physical volume at fixed lattice spacing.

## Can work measure a distance?

For positive bonds, prescribe endpoint trace distance D, angle α=asin D, and a path of pure records with configuration-independent hop overlaps. The sum of projective angles is at least α by the triangle inequality. Real co-planar qubit rotations attain equality. Minimize the convex cost on [0,π/2] by setting δᵢ=asin(λ/cᵢ) and Σδᵢ=α. Let Rₛ=Σ1/cᵢ. The chord triangle inequality and weighted Cauchy–Schwarz, followed by a linear-in-resistance trial profile, yield

$$(1-\sqrt{1-D^2})/R_s\le W_{\min}\le \alpha^2/(2R_s).$$

Consequently 2W_min/D² tends to 1/Rₛ. [Lean](Record.lean) checks the weighted scalar inequality. At .01 radians the inferred resistance α²/(2W) on eight curved sites is 4.387817 vs 4.387816 for U(1) and 2.195957 vs 2.195956 for SU(2). These differ on the same geometry. Species and coherence calibration are essential. A shared pointer sampling distant sites requires transport or collective control.

**Independent counterexamples.** A mixed initial pointer (I+rZ)/2 gives exactly the same reduced field channel for every r and trace distance |r sin δ|. At r=0 the pointer alone holds no readable signal. Even pure pointers can agree on all one-particle states and every nearest-neighbor hopping work while disagreeing on distant configurations. For three binary sites compare angle a n₂+2a n₃ with the same function minus 2a n₂n₃. On 110,101,011 the angles are (a,2a,3a) and (a,2a,a). At a=π/4 the end distinguishabilities are one and zero.

A stronger four-site test fixes all conditional endpoint records. Two hard-core particles in order 12,13,14,23,24,34 have nearest hopping −1 and diagonal (2,3/2,3,3,3,1). The ground vector (1,2,1,1,1,1)/3 gives cᵢ=2/3. For cos(δ/2)=40/41, the additive site angles 0,δ,2δ,3δ cost .192742. Subtracting δ n₂n₃/2 changes only configuration 23, leaves the entire record ensemble with either endpoint occupied intact and saves exactly 1282/206763. Optimizing both unconstrained configurations gives .177797. Thus unrestricted many-body writes invalidate a universal resistance interpretation.

## Gauge, mass and color

Adapt the [parent generators](../LAW-0324/gauge.py), half filling and length √2. At link j on n sites define lapse L=1+A cos(2πj/n) and spatial factor a=1−.75A cos(2πj/n), A=0,.2. Dress hopping by L/a and electric energy by La. Add staggered mass .3 with lapse sampled at the sites. U(1) uses centered flux squared, SU(2) uses cumulative color Casimir in axial gauge. A number twist sums over colors and commutes with the charge constraints. Electric energy is unchanged, and the singlet residual is below 10⁻⁷.

Isolated .3-radian steps plus a separate reading of bond coherence infer L/a. Electric perturbations at the central link, normalized by the unweighted flux expectation, give La via a ground-energy derivative. In the curved case L=.8 and a=1.15, so **L/a=.695652 and La=.92**. The maximum ratio error is below 3×10⁻¹³ and the central product error below 10⁻⁸. The two determine positive L and a. This is conditional on known generators, drive, energies and normalization.

Hold out a profile with δⱼ=.12+.03 cos(2πj/n). All eight predicted work values agree with direct kicks within 10⁻⁷ relative. At eight sites the curved U(1) and SU(2) costs are .10240 and .20504. The weak approximations are .10255 and .20533. The gap inversion on [.2,.4] returns .3 on all eight synthetic cases. The bracket and sampled grid do not prove global uniqueness. Calibrating the same angle scale across groups tests transfer of the phase-per-action assumption. An overall rescaling of action and ħ leaves it free. A second calibrated carrier with known rest gap breaks a mass and spacing rescaling only with an independent phase or time standard.

The flat Schwinger extrapolation using 16–22 sites gives .321477 for the effective squared mass versus 1/π, +.995% compared with +1.29% previously. The direct 22-site value is .316365. Curved short-wave extrapolation remains open. In the prior zero-bare-mass color work test the missing weight lies primarily in the sixth excited level at six sites and fifth at eight, both singlets. Their gaps 3.952 and 4.118 supply .02814 and .02429 of the respective .03163 and .02678 weak work coefficients. The lowest singlet has effectively zero weight. The ten-site and 3+1 nuclear regimes are untested here.
