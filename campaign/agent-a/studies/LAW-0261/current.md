# One current for the cold mode and the gas

[Design](plan.md) · [Kernel](kernel.cpp) · [Dynamics](evolve.py) · [Direct checks](checks.log) · [Proofs](Current.lean) · [Review extension](review.md)

## Fixed action and what it determines

Take the [fixed-basis action and first-order proof](single/basis.md), canonical scalar kinetic term and [calibrated potential](single/README.md). The carrier couples to two right-handed fields with identical gauge charges. The signed mismatch of their radial profiles supplies an off-diagonal derivative of magnitude hQ/f. At 60 TeV this is 3.970×10⁻⁵ for h=1. A change of variables does not select h. Zero mismatch is the parsimonious baseline after the new controls. There is no independently adjustable connection within this action. The response normalization assumes the weakly mixed quarks are equilibrated, with negligible chemical potentials.

For radial mass m, Γ₀=m³/(32πf²), phase a and Higgs-like radial fluctuation σ, the shared kinetic term gives σ(∂a)²/f. For each bath i split the greater and lesser scalar self-energy into absorption A and emission B in rate units. In thermal equilibrium A/B=exp(E/Tᵢ). The occupation equation then has source

    (1+n)B − nA = (A−B) [n_B(E,Tᵢ) − n].

For a macroscopic mode the coefficient A−B damps it. For a gas this same coefficient replenishes it. For σ+d↔Q take A proportional to n_d(1−n_Q) and B to n_Q(1−n_d). The difference is n_d−n_Q. For gg↔σ or aa↔σ the difference is 1+n₁+n₂. [Lean](Current.log) verifies the occupation algebra, boost, spin positivity, transfer and work identities. The continuum reduction assumes quasistationarity and molecular chaos.

### Explicit momentum integration

Write E²=1+p² and t=Tᵢ/m in m units, x=Q/m>1, u=x²−1, v=4c²t², r=√(u²−v). Take light and heavy invariant squared masses c²t² and x²+c²t². In the radial rest frame the incident light particle has energy u/2 and momentum r/2. Its plasma-frame energy is l=(Eu+pr z)/2 for z uniform on [−1,1]. The chiral trace 2p_d·p_Q gives u+v/2. Including colors and antiparticles define

    K_Q(p,t) = 12h²x²r(u+v/2) ⟨n_F(l,t)−n_F(l+E,t)⟩.
    K_g(p,t) = 4(.08/π)² ⟨β³ [1+2n_B((E+pβz)/2,t)]⟩.

Set K_Q to zero for v≥u². As in the parent, multiply by min(1,r²/(.02u²))² to round the edge. Use β=√max(0,1−v) in the blocked seed and β=1 for the retained seed. The β³ law and fixed logarithmic derivative 3 approximate the gluon response. For the axion decay use β=1 with unit prefactor. The general rate is Γ₀ K/E, the zero-mode rate is Γ₀ K(0,t). For a gas with temperature R in units of m the net physical power into σ is

    Fᵢ = m⁴Γ₀ ∫ p² dp K(p,t) [n_B(E,t)−n_B(E,R)]/(2π²).

The time-dilation factor cancels the energy weight. Every integrand has the thermal entropy sign. Evaluate angular averages by Fermi and Bose log primitives, then integrate in log momentum with 160 or 320 midpoint nodes on [.001,10000], cutting at E=45 max(t,R). [Adaptive double integration](checks.py) using direct angular occupations agrees in the five [checks](checks.log), including vanishing power at equal temperatures. Occupations and momenta near a pole can invalidate instantaneous equilibrium. These integrals do not include every contribution of the action.

## Continuous release, inverse reactions and entropy

Use a 3+1 spatially flat FLRW metric with signature (−+++), proper time, N=ln a_scale and reduced Planck mass M=2.435×10¹⁸ GeV. Supply D₀=G⁴=m²f²/32 and initially empty baths. Define V,W,U,S as the physical visible, copy, axion and thermal radial energies times a_scale⁴/D₀ and D as the massive reservoir times a_scale³/D₀. Take 3M²H² equal to the sum of all physical energies. With dots in proper time and all densities below physical, use

    Ḋ_phys + 3H D_phys = −D_phys Σ Γᵢ(0)
    ρ̇ᵢ + 4Hρᵢ = Γᵢ(0)D_phys − Fᵢ − Jᵢ       (i = v,w)
    ρ̇_a + 4Hρ_a = Γ_a(0)D_phys + Σ Jᵢ − F_a
    ρ̇_σ + 3H(ρ_σ+P_σ) = F_v + F_w + F_a.

Γ_a(0)=Γ₀ coth(m/(4T_a)). Use [LAW-0260's grey opacity](../LAW-0260/bridge/README.md) with [local code](opacity.py), Jᵢ=k(Qᵢ/Tᵢ)Tᵢ³(π²Tᵢ⁴/30−ρ_a)/f². The tabulated k includes real carrier scattering and a gluon interpolation. This assumes a number-averaged rate describes energy transfer even for unequal temperatures. Trial phase factors scale the whole k. The fixed g=106.75 in both radiation baths excludes carrier entropy and changes of relativistic content during early heating.

The [primary histories](evolve.log) set R=T_a/m by rapid internal equilibrium, add the last two equations and invert the Bose energy integral including one massive species. The [separate-temperature histories](split.log) instead integrate all four and invert each energy separately. Neither resets temperatures at m, 2m or 4m. No scalar trajectory is obtained from the fluid initialization. The [field test](turn.md) challenges that initialization. Reducing to a thermal bath supplies an entire distribution and zero chemical potential. The separate-temperature run retains that assumption within each species.

The work identity in comoving variables is

    d(a_scale D + V + W + U + S)/dN = a_scale D + a_scale⁴(ρ_σ−3P_σ)/D₀.

In the common gas convention U includes S. The physical entropy source per volume is the sum of D_phys Γᵢ/Tᵢ for coherent deposition and Fᵢ(1/T_σ−1/Tᵢ), Jᵢ(1/T_a−1/Tᵢ) for exchange. Each is nonnegative at positive temperatures. Use the limit for empty initial baths. Entropy is coarse grained. The rare negative energy at numerical zero in a stiff solve is retained in the work check, clipped only in the thermal inversion and entropy diagnostic.

### Scores and failures

The [paired tests](evolve.log) give .05954 and .06648 on the inherited radiation convention. The shifts −ln(V)/4 are −.06906 and +.000575 against −.08410 and −.02385. Both pass the frozen .10 and .05 tests. For these examples the extra change between 160 and 320 nodes with tightened integration settings is below 10⁻⁸ in extra radiation. The work residual stays below 10⁻⁷. The [separate gas](split.log) gives .05949 and .06642. [Late propagation](joint.md) slightly changes the comparison. The apparent precision says little about common physical assumptions.

The [scan](scan.log) uses no copy, 17 log-spaced Q from 30–120 TeV, keeping the slope and pivot calibration fixed in the reduced release test. All 17 h=0 samples pass both screens, including 60 TeV. At h=1 ten pass, through 65.43 TeV. Seven fail the pivot because release is too early. Midpoint-bin shares are 100% and 59.375% of ln 4. They depend on the chosen interval. This is no continuous certification of viable particle physics. Q-dependent threshold matching in the potential would require a refit.

At 60 TeV, removing both h and the copy gives .05380 or .05101 for the common and separate temperatures. Reducing the grey rate to 10% gives .05520 or .04485, to 1% gives 1.181 or .164, and to .1% both exceed one. See [extra](extra.log), [controls](controls.log) and [split](split.log). Reducing the occupancy only at the daughter momentum independently ruins the pivot in a [simpler release model](single/README.md). The apparent success is conditional. Neither thermalization nor the action selects the needed population.

## Spectral challenges beyond isolated poles

The [hard scattering review](spectrum/README.md) replaces the ignition test by a positive subset of the real σ+d+g→Q process including both gauge diagrams. The finite comparison certifies reaching 2m throughout Q=60–90 TeV even though the isolated pole fails to reach m for 65–90 TeV under the same direct loss cap and absence of return or outflow. That comparison uses m=9059 GeV. Do not apply it to the stimulated reservoir with fast interbath currents. The [hard=1 control](controls.log) adds the same restricted zero-mode response times 1/(1+(5T/Q)⁸), cutting it off smoothly outside the hard regime. It is an exploratory early-source stress only, without the corresponding moving radial collision integral. Its small effect in this already hot history does not restore the pole-only cutoff.

Independently compute part of the retarded spectral convolution at rest. Use the [HTL angular self-energy](https://doi.org/10.1016/j.physletb.2022.136963), extrapolated to a soft bare mass Mᵢ in the propagator, neglecting it in the internal hard loop. In units of T let z=ω/k, L=atanh(z)−iπ/2 inside the cut, μ²=g_s²/6 and

    A=ω−μ²L/k,    B=k+μ²(1−zL)/k,
    (ρ₀,ρ_v)=−Im[(A,B)/(A²−B²−Mᵢ²)]/π.

These functions result from integrating (γ⁰−γ·v)/(ω−v·k+i0) over unit velocities. The chiral projection removes the scalar numerator. Write e=m/T. The contribution to Γ/Γ₀ with one spectral density of each flavor is

    192 h² x²/e² ∫ k² dk dω [ρ₀ρ′₀−ρ_vρ′_v] [n_F(ω)−n_F(ω+e)].

The primed frequency is ω+e. Normalize with the free positive-energy test, for which the two residues give (1−k/E_Q)/4 and the delta-function Jacobian cancels 1−k/E_Q in m units. Restrict both frequencies to magnitude <.8k, k<.8g_s and Q/T≤.25. The [computed soft piece](soft.log) at 60 TeV and T=300 TeV is 149.64 Γ₀, 4.35 times 4H₀ρ_v/D₀. At 500 TeV even with the isolated pole closed it is 260.42 Γ₀, .98 of the same local threshold. These compare to the initial ceiling, not the evolving density. [Code](soft.py) varies the angular support and coupling. Quadrature agrees across orders. The soft-hard hierarchy is modest, and the HTL resummation here omits vertex and pole-cut contributions. Do not add it to the hard subset without a subtraction. A full timelike and spacelike current at moving momentum with consistent vertices, finite widths and a nonthermal occupation remains open.
