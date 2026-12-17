# A cold strong-CP subtraction leaves a hot angular instability

**Result.** The thermal part of the trace alone can excite a coherent phase that starts exactly at the cold minimum. In a prepared one-sector example the undamped homogeneous extrapolation gives .000206 of the dark density, but its fluctuations already become nonlinear at about 1.50 TeV. A metric profile with the same vacuum force or a different plasma damping rate evades this test. No robust cold yield follows.

[Protocol](plan.md) · [Tracking certificate](tracking.md) · [Vacuum bounds](gates.log) · [EOS diagnostics](table.log) · [Modes](evolve.log) · [Nonlinear extension](follow.md) · [Drag](drag.md) · [Lattice results](line.log) · [Independent periodic test](periodic.log) · [Lean](Thermal.lean)

## What has to cancel

Take Einstein gravity, canonical angular field fθ and matter metric g̃=A²g, with ln A=ε sin θ and ε=f/(√6 M)=2.53419×10⁻¹⁰. Use f²=M mₚ. Take the θ-independent part of the renormalized cold matter energy to be J. It includes the counterterm −∫√(−g̃) δJ in the action together with the matter vacuum contributions it subtracts. In the Einstein potential this part is A⁴J. A constant in √(−g) can separately shift the total energy but cannot remove the angle derivative. At fixed radius and aligned cold anomalies take

    V = Λ_E + A⁴J + nχ(1−cos θ).
    nχ tan θ = −4εJ exp(4ε sin θ).

The signed linear shift is −4εJ/(nχ) for this convention. Its magnitude reproduces [B #560](https://github.com/prabhatg/no-time-physics/pull/560). For the branch connected to zero, imposing |θ|≤δ gives the edge |J|=nχ tan δ exp(±4ε sin δ)/(4ε) with the sign of J in the exponent. The local solution is unique there by monotonicity of tan θ exp(−4ε sin θ). [Arb](gates.py) with χ=(.0755 GeV)⁴, δ=10⁻¹⁰ gives |J|^(1/4) limits **42.31 or 50.32 MeV** for n=1 or 2. A residual .003375 GeV⁴ shifts one sector by 1.05×10⁻⁷. Identifying J with the cosmological residual instead gives 7.8×10⁻⁵². Neither choice is a prediction. A remaining relative anomaly angle, other CP terms or several independent conformal couplings change the budget.

[PSI](https://arxiv.org/pdf/2001.11966) reports |d_n|<1.8×10⁻²⁶ e cm at 90%. The 10⁻¹⁰ angle is a design screen. Using the central −.0050 e fm per unit angle of a [lattice calculation](https://arxiv.org/abs/2608.22587) alone gives a stricter illustrative δ=3.6×10⁻¹¹ and 32.78 or 38.98 MeV, ignoring matrix-element errors and cancellations. A free J below the budget gives no nonzero lower bound for the EDM.

## A finite-temperature source survives

The Einstein free energy A⁴F(T/A) has derivative with respect to ln A equal at A=1 to 4F−T F′=ρ−3P. Here T is the Einstein temperature and F excludes J and the angle-dependent anomaly. In a common bath define X=Σχᵢ(Tᵢ), Y=ε[4J+Σ(ρᵢ−3Pᵢ)]. The leading angular potential is X(1−cos θ)+Y sin θ. This neglects relative order ε terms on angular QCD energy and quadratic conformal effects. It assumes all scales in the bath transform together. Nonuniversal threshold masses require a new derivative. There is **no** separate addition of the zero-temperature QCD or Higgs energy to an already vacuum-subtracted equation of state.

The instantaneous minimum is −atan2(Y,X), with m_eff²=√(X²+Y²)/f². Holding it within δ of zero requires |4J+Σ(ρ−3P)|≤X tan δ/ε. The EDM bound concerns the cold vacuum. Enforcing it in a hot plasma would be an extra demand. A constant subtraction cannot track the temperature-dependent trace. For X negligible in a single radiation bath with J=0,

    m_eff²/H² = |1−3P/ρ|/(2ε).

Only a trace fraction near 5.07×10⁻¹⁰ is needed to compete with expansion. Even if electroweak symmetry means that the susceptibility vanishes entirely at high T, the hot minimum is −π/2 for positive trace in this action. In such a phase the cold neutron-EDM conversion is inapplicable.

Use [the inherited pressure model](../../LAW-0251/tilt/README.md), [electroweak input](https://arxiv.org/abs/1508.07161) and [SM thermal fit](https://arxiv.org/abs/1803.01038). The soft [susceptibility interpolation](https://arxiv.org/abs/1606.07494) X=χ/(1+(T/.15 GeV)⁸) only models a steep falloff. [EOS code](eos.py) and [table generation](table.py) reconstruct a common P,ρ,s and trace. The correlated high and low deformations link electroweak and high-temperature differences. They carry no statistical weights.

| T (GeV) | Y/X | m_eff/H | equilibrium angle (rad) |
|---|---:|---:|---:|
|2500|2.05×10⁴⁰|804|−1.571|
|160|5.97×10²⁷|6311|−1.571|
|2.91|9.74×10⁶|8198|−1.571|
|.6|.129|38684|−.129|
|.155|2.19×10⁻⁸|1.49×10⁸|−2.19×10⁻⁸|

The central equilibrium turnover Y=X occurs at .7169 GeV. The high-T trace sign is uncertain. This table describes an equilibrium landscape, not the actual phase trajectory.

## Homogeneous extrapolation and isocurvature

Use flat FLRW in 3+1 dimensions, N=ln a, 3M²H²=ρ and sa³ fixed. With primes denoting d/dN the rotor obeys

    θ″ + [1+(ρ−3P)/(2ρ)+Γ/H]θ′ + (X sin θ + Y cos θ)/(fH)² = 0.

Supply a settled radius, SM plasma, J=0, θ′=0 and the specified initial angle. There is no assumed switch of the trace during the integration. No dynamical claim links this boundary to the fragmented inflaton. [RK4](evolve.cpp) integrates to .45 GeV with local cubic interpolation and 32 then 64 steps per inverse frequency or faster. Below that point extrapolate the action adiabatically through QCD. Define k²=sin²[(θ−θ_min)/2]+[(θ′−θ_min′)H/(2m_eff)]². With parameter k², use the pendulum action J_a=8[E−(1−k²)K]/π and F_DM=m₀ f² m_eff J_a/(s × .44 eV), as in [LAW-0261](../../LAW-0261/angle/README.md). This assumes late entropy conservation and no scattering or decay. The maximum sampled angular energy envelope relative to radiation is about 1.3×10⁻⁸. Work on the field and drag heat are neglected in the supplied bath. Recoil from drag has positive source f²Γ θ̇², as [Lean](Thermal.log) checks locally. No conservation claim for a fully coupled plasma is made.

| Prepared θ_i at 2500 GeV | Extrapolated F_DM |
|---|---:|
|0, no trace|0|
|1, no trace|.000562|
|0, nominal trace|.000206|
|−π/2+.1, nominal trace|9.53×10⁻⁷|
|−π/2, nominal trace|≈6×10⁻¹⁹, near numerical floor|
|0, high or low trace|.000417 or .000677|

The nominal nonzero signal changes by less than .004% under refinement. The independent [initial-action estimate](periodic.py) gives .00020580. Delaying preparation to 160, 10 or 2.91 GeV formally gives .0254, .388 or 2.11. Solving the inverse question for a unit fraction places initial preparation at 4.87 GeV. This would require a late source with its own energy budget. The formal coherent derivative dF_DM/dθ_i≈.000225 at 2500 GeV agrees with two extra initial angles ±.0001. Multiplying by an inherited phase noise of 2.15×10⁻⁶ gives a cold component entropy perturbation ≈4.84×10⁻¹⁰. This ignores any phase transfer, correlated adiabatic perturbations and nonlinear modes. It is not a CMB likelihood.

## Why the homogeneous inference fails for the baseline

At high T, x=θ+π/2 oscillates in a cosine potential. In frozen units m_eff t, a perturbation of dimensionless physical momentum q obeys y″+[q²+cos x]y=0. At x_i=π/2 this is the n=1 Lamé problem with parameter 1/2. The [sine-Gordon resonance band](https://arxiv.org/abs/hep-ph/9808477) is 0<q²<1/2. [Independent monodromy](periodic.py) gives positive Floquet exponent .119407 m_eff at q=.3. Expansion moves modes through the band. [Two quadratures](evolve.cpp) start with amplitudes p_i/(2π f) and velocity scaled by p_i/H_i, corresponding to the initial massless instantaneous vacuum per logarithmic momentum interval. The q=.3 amplitude crosses one radian near T=1491 GeV, q=.12 near 939 GeV. The .45 and .65 examples and the free spectator stay small through 160 GeV. These are subhorizon linear diagnostics.

A [nonlinear periodic line](line.cpp) embedded in the same background starts with one real cosine displacement 2.21×10⁻¹⁹ at q=.3. Evolve the exact difference from the reference rotor using trigonometric subtraction, a nearest-neighbor Laplacian and fourth-order time steps. [Results](line.log) give first circular dispersion 1−|⟨exp(iθ)⟩|>.1 at **1497.19–1497.28 GeV** on 16–128 sites and doubled temporal resolution. The angular energy envelope including gradients stays below 3×10⁻¹³ of the background to this gate. No defect, abundance or ensemble claim follows from one prepared line.

Two attacks limit this result. For ln A=εB, take B=((θ+π/2)²−(π/2)²)/π for |θ+π/2|≤.8π and smoothly extend periodically outside, for example with a cutoff to constant before ±π. This matches B(0)=0, B′(0)=1, the cold force and mass at J=0. It changes the second derivative from zero to 2/π and removes the periodic thermal drive on the tested orbit. A quadratic trace response would distinguish the profiles. No dispersion gate is reached by 1200 GeV. With the original B and Γ=κT³/f², κ=.0001 still gives a gate near 1475 GeV, while .001 suppresses dispersion below 3×10⁻⁸ through 1200 GeV. This is a drag stress without stochastic noise, not a fluctuation-dissipation model or a bound on the true infrared rate. A self-consistent real-time calculation is required.

Run bash replay.sh or bash replay.sh --skip-lean. Fourteen Lean identities and finite implications, six Z3 exclusions, four satisfiable checks and Arb intervals are independent of the numerical evolution. H, plasma temperatures, masses and prepared wavelengths use supplied metric intervals. Ratios and dispersion records do not determine a second or metre. A fundamental metric with identical records is still possible.
