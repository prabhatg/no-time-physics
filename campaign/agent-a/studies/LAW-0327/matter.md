# Which matter can supply the pressure?

[Quantum experiment](quantum.py) · [Scores](quantum.log) · [Lean](Stress.lean) · [SMT](gates.py)

## Required operator content

Use the notation of [the phase derivation](phase.md). Write x=cos θ. The tuned angular stress in density units is

$$p_\perp=uA/2+[a+u(a'+aA+B)/2](1-x)+uaB(x^2-x).$$

The second harmonic uaB/2 is positive at interior radii. A single time-independent two-level Hamiltonian and a fixed Hermitian readout have only a constant and one Bohr frequency. Four evaluations rule out the required second harmonic at the same radial frequency. This is a scoped exclusion, allowing more levels, nonlinear readouts or additional oscillators.

A co-located pair starts in |+x,+x⟩ with H₀=I+ω(Z₁+Z₂)/2 per cell in chosen units. Replace x by (X₁+X₂)/2 and x² by X₁X₂. Define the two stress operators this way and use H=H₀−sᵣPᵣ−2s⊥P⊥ for infinitesimal strains at zero. The volume times density is normalized to one. This is constitutive engineering. The qubit Hamiltonian gives the expectation path without a time-dependent drive. It assumes prepared phase coherence, the proper-gap profile and specially chosen strain couplings. The support and geometry are closed at the level of these expectations only.

At u=.6 the angular second harmonic is .00001489655 and the third is consistent with zero. A sharp energy eigenstate cannot drive this motion under the same H₀. The product has mean energy 1 with SD .09854. The two Bell states (|01⟩±|10⟩)/√2 have exactly energy 1 and identical one-body states. They give the same radial pressure .016 and opposite angular excesses ±.0000297931 over the required stationary mean. This is an explicit reason that one-body records do not determine the complete stress.

**A general mixture obstruction.** At fixed mass profile νᵤ=A+3Ap. Angular balance contains u(1+p)νᵤ/2. Mixing conserved profiles with common density and weights constant across radius leaves a residual

$$\langle p_\perp\rangle-p_\perp[\langle p\rangle]
=\frac{3uA}{2}\operatorname{Var}_{\rm branches}(p).$$

Linear terms commute with averaging. The remaining quadratic term is positive wherever the profiles differ in the interior. For equally probable endpoints the residual is uaB. Any fixed linear stress readout fitting both endpoints inherits this discrepancy on a classical mixture if the same zero-flux constraint is applied to its mean. This is branch variance, distinct from an operator variance in one state. Keeping the stress and metric of each branch together restores the covariance term. The calculation cannot decide whether gravity must be quantized.

## Reading changes the source

At local phase π/2 an unsharp binary X meter of strength η on each qubit leaves contrast √(1−η²) in the perpendicular component after outcomes are discarded. At the next quarter turn, strengths 0, .5, .9 and 1 give radial pressures .032, .029856, .022974 and .016. Mean cell energy remains one in these trials. A sharp read increases pair entropy to ln 4. Copying a fair coherent record to a blank pointer gives pointer entropy ln 2. Meter preparation and deletion are external. Once the spin state is changed the synchronized branch cannot simply be continued with its old angular stress. A classical phase oscillator with the same harmonic coefficients also reproduces the ray test.

## Gauge, mass and singlet transfer

[Chain spectra](material.log) · [Implementation](material.py) · [Mass](mass.log). Inherit the open generators of #693. Work in the fixed-charge subspace or total SU(2) singlet subspace. Isotropic logarithmic dilation takes H=T+V+M to exp(−s)T+exp(s)V+M, P=T−V. The gap derivative equals minus the stress difference to 10⁻⁶. To reproduce a radial oscillator with one calibration, require the ratio |P₀₁|/gap to remain unchanged as well as the tuned frequency. Multiplying every term by a common radial factor succeeds by construction. For six sites fitting the center gap by varying only the bare mass shifts the ratio by +18.15% for U(1) and +29.80% for SU(2). Dilation alone shifts it by −6.46% and −6.34%. All four tested sizes and groups need further coupling information. The amplitude scale, angular interaction and stress orientation were not derived from these chains.

The separate zero-bare-mass Schwinger estimator subtracts the squared free finite-size gap. The 26-site, 10,400,600-state solve gives .31694513 against 1/π (−.429%). The linear 1/n fit on 20–26 gives .32036234 (+.645%) after +.792% on 18–24. Inputs 20–24 are printed in mass.log and inherited from #693, with the two oldest rounded to nine places. This is a window-dependent extrapolation. In a flat box the six-site singlet gap 1.987403 alone would give integrated active energy 3.748330 with its axial stress. A wall with assigned energy 2 and opposite dilation derivative returns active energy 3.987403 including wall energy. This is a constructed stationary virial check. A self-bound nuclear ground state is still missing.

## QFT domain test

[Untapered data](central.log) · [Estimator](central.py). The [massless diamond literature](https://arxiv.org/abs/1207.7101) motivates a central comparison. Here use a massive SJ field, the positive part of iD, and the existing weighted two-point moment from #693. Keep the state on the full order. Restrict the pair midpoints or both endpoints. Split independent hosts into halves for products, estimate delete-one errors within each half, and compare identical occupied bins against the massive continuum kernel. No taper was applied.

| n | mL | Midpoint half-width .08 | Both endpoints within .16 | Continuum for latter |
|---:|---:|---:|---:|---:|
| 1600 | 4 | 1.0058 | .8595, only 17 bins | .6427 |
| 1600 | 6 | .6990 | .6972 ± .0457 | .7439 |
| 1600 | 8 | .9040 | .8933 ± .0485 | .7429 |
| 2400 | 8 | .7657 | .7726 ± .0612 | .7426 |

The last comparison passes the .08 point tolerance. The 1600-point mL=8 comparison fails. The smallest central boxes omit much of the integral. Domain and sampling effects are unresolved. This proxy is not a renormalized local stress tensor for the star.

## Other sources and a second-order correction

[Controls](controls.log). In the static exterior F=1−2M/r+Q²/r²−Λr²/3, the radial lapse flux is M−Q²/r−Λr³/3. Electromagnetic stress gives ρ+S=2ρ_E, vacuum gives −2ρ_vac. Between 6 and 12 the flux changes are +.013333 at Q=.4 and −.0504 at Λ=.0001. At M=1.1 the charge raises the radius-6 lapse from .795822 to .798610. Removing the radial pressure drive from 40% of a fixed-density sphere raises the high-pressure endpoint central lapse from .842496 to .843855. Disabling it throughout gives .845897. Static pressureless dust alone cannot maintain this profile. Angular support remains, and equal total stress makes visible and dark copies indistinguishable.

For the old tension claim choose an exact static planar metric −N²dt²+dz²+f²(dx²+dy²). Define h=f′/f. The Einstein equations give 8πρ=−2f″/f−h², 8πp_z=h²+2hN′/N and 8πp_x=8πp_y=N″/N+hN′/N+f″/f. Impose p_x+p_y=−ρ exactly. Then N″+hN′=Nh²/2. For f=1−s zⁿ, N(0)=1,N′(0)=0, integration gives the limiting ratio (N−1)/(f−1)²=n/[4(2n−1)]. At s=.0001, z=1 the ratios .166684 and .142873 approach 1/6 and 1/7 at n=2,4. These are local supported solutions with nonzero p_z of second order, not isolated infinite walls. Demanding p_z=0 wherever h≠0 requires N′/N=−h/2, inconsistent with these regular profiles. A [straight string exterior](https://arxiv.org/abs/gr-qc/9512001) instead has constant lapse and angular deficit with a different stress orientation. No universal local GR coefficient exists from the transverse tension condition alone. The −3 and −4 coefficients in #693 belong to the specific saturation ansatz only. Withdraw them as general predictions.

## Neutron-star sensitivity

[Solver](star.py) · [Output](star.log). Use [SLy piecewise parameters, Table II](https://arxiv.org/abs/2110.08285), with a single low-density segment and [core cross-check, Table VI](https://arxiv.org/abs/1711.05694). Match pressures and energy offsets. Integrate dm/dr=4πr²ε and d ln h/dr=−(m+η4πr³p)/[r(r−2m)] in solar units for specific enthalpy h. Refit central density for 1.4 solar masses. The GR radius is 11.46035 km. Artificially disabling only the active pressure term gives 11.75352 km, a +.29316 km change. Step caps .2 and .05 agree within .01 km. EOS systematics are outside that numerical precision. This is a sensitivity experiment, not an alternative consistent theory or a fit to NICER data.
