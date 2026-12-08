# G26 · Can one gravitational coupling predict clocks, rulers and free fall?

**Research checkpoint, 7 December 2026.** G25 found that a particular spatial response makes atomic clocks, atomic rulers and light propagation agree with weak-field general relativity (GR). It set that response using the GR benchmark. G26 asked whether the earlier G06 linear field operator selects the same response after calibrating only the attraction between pressureless masses. A further test changed the internal stress of the source while holding its mass and energy-density profile fixed.

The G06 field gave the correct coefficient for both a Coulomb pair and a pair bound by a quadratic-plus-quartic potential. Both probes passed all six comparisons on all 20 source-and-path configurations. A density-only rule passed 12 of the 20 configurations for each probe. The eight failures all involved paths sampling the interior of a stressed source. These are deterministic cross-checks within an assumed weak-field theory. The established-physics comparator solves the same linear theory by a different route.

## What was fixed before scoring

G06 supplies a symmetric massless tensor on a flat, 3+1-dimensional spacetime of signature (−+++). Its five-term, local two-derivative operator obeys the linear gauge and divergence identities. Both the background and universal coupling to conserved stress-energy enter as assumptions. An exact rational inversion used the archived operator and imposed four harmonic gauge conditions. A unit density mode set the overall attractive strength once. Four wavevectors, including oblique directions, and four density and transverse-stress assignments gave 16 exact solutions of all ten field equations and four gauge conditions. A conserved null probe also checked the optical contraction. [G06 experiment](G06_operator_experiment.zip) · [G25 experiment](G25_kinetic_response.zip).

For a static Fourier mode with squared wave number $k^2$, energy density $\rho$ and transverse stress $T_{ij}=\tau(\delta_{ij}-k_i k_j/k^2)$, the normalized isotropic potentials are

$$
k^2\Phi=\rho+2\tau,\qquad k^2\Psi=\rho .
$$

The first potential sets the held clock and slow-release response. The sum of the two sets the coordinate optical delay. A competing exchange formula replaces the trace coefficient 1/2 by 1/4. Calibrating this alternative against the same mass datum gives $k^2\Phi=\rho+2\tau/3$ and $k^2\Psi=\rho/3+2\tau/3$. A pure pressureless calibration leaves the alternatives distinguishable. The independent GR calculation uses the static linearized Einstein equations, with potentials vanishing at spatial infinity. It integrates the spherical density and principal stresses directly. [Carroll, *Lecture Notes on General Relativity*, chapter 6, equations 6.20–6.22](https://sites.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=154).

The material readout is a two-body Schrödinger calculation in a locally uniform field. Write $H_0=S+K+V(r)$ for the unperturbed total energy, including constituent rest energy $S$. Virtual work under a uniform spatial dilation supplies the integrated stress $D=2K-rV'(r)$. At source strength $M$, the assigned universal vertex gives the perturbation

$$
\delta H=-M\Phi H_0-M\Psi D .
$$

In a stationary bound state the virial identity gives $\langle D\rangle=0$. To first order a pure spatial bias dilates the eigenstate, shifting its mean radius in the fixed coordinates while leaving its energy unchanged. The energy bias rescales the transition and total energy. In the common dust field $M\Phi=M\Psi=q$, a Coulomb interaction consequently acquires the G25 kinetic and potential multipliers $1-3q$ and $1-2q$. A mixed-power interaction has a different $rV'$ and supplies a separate test of the response. Finite-difference spectra, wavefunctions and an independent zero-bias perturbation calculation checked these statements. The optical probe uses conserved null stress and geometric optics. A macroscopic emitter, guide, full detection-energy budget and registered clicks are outside this calculation.

## Changing the source at fixed mass

A unit-energy ball has radius 48 and constant density. Its compact stress generator is $F=(a/48)[1-(r/48)^2]^4$ inside the ball and zero outside. The tensor $T_{ij}=(\partial_i\partial_j-\delta_{ij}\nabla^2)F/(4\pi)$ is divergence-free. The three stress amplitudes are −0.06, 0 and +0.06. With the positive Newtonian potential $U$, the primary predicts $\Phi=U+2F$ and $\Psi=U$. The density-only candidate predicts $U$ for both. Reversing the stress should change the interior clock gradient and optical delay, preserve the first-order local spatial response, and leave the exterior field unchanged.

The largest principal stress was 0.32 times the local density, the normalized numerical divergence was at most $2.5\times10^{-10}$, and the magnitude of the integrated trace was below $4.6\times10^{-18}$. Independent integrals over the spherical shells agreed with the closed-form potentials and derivatives to $1.4\times10^{-17}$. The source is a prescribed transparent equilibrium distribution at leading order. The model does not generate a material that sustains those stresses. A fourth configuration, a hollow shell of radius 40, provides constant-potential interior nulls. Five pairs of supports include interior, boundary-crossing and exterior paths. All masses, supports and probes were enumerated deterministically.

## Results

For each path we compared the outer-to-inner supported-clock tick ratio, outer-minus-inner release acceleration, radial light echo, guided arc echo, the gap inferred from radar and two ring circumferences, and the local bound-state radius expressed as a rod count. The score uses signed zero-source derivatives with respect to $M$. Relative tolerance is 1% for nonzero targets and absolute tolerance is $10^{-7}$ for nulls. Each table entry requires all six observables to pass. The 40 probe/path rows share 20 physical configurations. The stress-reversal comparisons reuse the same data.

| Field and material coupling | All cases, out of 40 | Fixed-density stress reversal, out of 10 |
|---|---:|---:|
| G06 tensor, full binding stress | 40 | 10 |
| Quarter-trace exchange, same dust calibration | 0 | 2 |
| Density-only source, full binding stress | 24 | 2 |
| G06 source, binding stress omitted from probe | 0 | 10 |
| Imposed linearized GR comparator | 40 | 10 |

For the Coulomb clock on the path from radius 18 to 29, going from negative to positive source stress changes the clock-ratio slope by **+0.00191424 per unit mass**. The quarter-trace model gives +0.00063808 and the density-only model gives zero. The radar gap on this path has zero stress contrast in GR. The full model gives a numerical residual of −5.9 × 10⁻¹⁰, while the quarter-trace model gives +0.0147543. Thus a supported clock and an independent length comparison discriminate between calibrated field rules. Both probes see an exterior null.

The omitted-binding-stress control passes every stress-reversal comparison because the omitted term couples to the spatial potential and that potential is unchanged by reversal. Its absolute joint score is zero. In the common dust field, the two clock sensitivities become −1.00000 and +2.20841 and the two rod-count sensitivities become 2.00000 and 0.41380. With full stress both instruments have unit clock, release and rod sensitivities to within $3.25\times 10^{-7}$. The absolute tests expose a composition dependence hidden by stress reversal alone.

## Numerical checks and reach

- Independently frozen continuum predictions for two exchange laws agreed with 480 numerical slopes to a maximum absolute discrepancy of $1.50\times10^{-7}$. The frozen bound was $2\times10^{-5}$.
- The direct finite-field atomic solves cover source-off and three nonzero masses. At $M=0.0005$, the largest relative discrepancy in the local transition frequency, total energy and mean-radius slopes was 0.0253%. The finite path calculation uses an illustrative exponential completion of the first-order fields. Its largest fractional discrepancy at that mass was $1.53\times10^{-5}$.
- A supplemental check recalculated total bound-state energy at four nearby positions around each support and took its spatial gradient. It uses the stipulated unloaded ground-state energy as center-of-mass inertia. At $M=0.0005$, all 36 nonzero differential accelerations agreed with the benchmark to a maximum fractional difference of $9.50\times10^{-6}$. The four hollow-interior nulls and every source-off shift vanished numerically. This tests initial release and does not integrate trajectories.
- Time and radial coordinates, the flat signature and interval unit, asymptotic reference clock, constituent Hamiltonians, source profile and universal stress vertex remain input. Calculations use $G=c=1$ in the gravitational sector and $\hbar=c=1$ in the bound-state calculation. One atomic length unit is assigned $10^{-4}$ reference lengths. The relative response of a ruler follows from its Hamiltonian, while the absolute interval scale is supplied. The calculation neglects tides across an atom, backreaction, radiation and higher orders in $M$. Synthetic agreement with the weak-GR benchmark provides no new experimental evidence for gravity in nature.

## Next research question

**G27. Can local matter exchanges determine the stress that actually couples to the tensor?** Freeze a finite-momentum source constructed from local energy and momentum exchange before using any gravity observable. Require a discrete conservation identity and test the actual sourced field against an independent matter-response calculation for a second binding interaction. Include a divergence-free change in the internal stress that preserves total mass and all conservation checks. G26 shows that such a change can shift an interior clock. If distinct local stress assignments survive those checks and predict different clock readings, report the ambiguity and identify the additional physical measurement or postulate it requires. Deriving time, distance and the nonlinear Einstein field equations from events remains open.

The accompanying archive contains the protocol, predictions committed before path scoring, raw spectra and energy stencils, field equations and solutions, complete scores, replay commands and checksums. The supplemental release calculation was added after the primary score.
