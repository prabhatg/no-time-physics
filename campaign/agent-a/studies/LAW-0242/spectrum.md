# From conserved stress to a counted exit

[Forecast](plan.md) · [Calculations](detect.py) · [Output](detect.log) · [Independent stress derivation](stress/README.md) · [Algebra checks](Tide.lean)

## The source of the matrix element

In the [metric volume theory](../LAW-0239/action.md), matter sees γ=A²g, A=exp(−σ/(√6 M)), with canonical scalar mass m and reduced Planck mass M. At linear order the source is the trace of the complete stress tensor. Work in the apparatus rest frame, in natural units. The sign of the vertex depends on the trace convention. Probabilities below use its squared modulus. In the long wavelength limit ∫T⁰⁰ is the energy, diagonal for stationary states. This removes the common mass phase. The remaining operator Θ=∫ΣTⁱⁱ has nonzero off-diagonal elements even at zero spatial momentum. The binding stress is essential.

On including the supports, dropping boundary fluxes and integrating local stress conservation twice,

    I_E = ∫ r² T⁰⁰ d³x,       Θ = ½ d²I_E/dt².

Separate center of mass and take the leading nonrelativistic I=Σ m_i r_i² in internal mass coordinates. With H=K+V, standard quadratic kinetic energy and a coordinate potential, let D=Σ(r·p+p·r)/2 and L=Σr·∂r. Then İ=2D, Ḋ=2K−LV and Θ_n=−Ω_n² I_n/2 between the ground state and a positive-frequency excitation. These relations require a common operator domain and no anomalous boundary terms. They apply to the specified mechanical model. A relativistic bound state, nonlocal interactions and a constrained subregion need separate treatment.

## Two budgets

For Hermitian O, resolution of the identity in the ground-state double commutator gives Σ Ω_n |O_n|²=⟨[O,[H,O]]⟩/2. With O=I or D this gives 2⟨I⟩ or ⟨4K+L²V⟩/2 respectively. Define B=⟨4K+L²V⟩, the curvature of the energy under instantaneous logarithmic dilation of the state. It includes kinetic energy. It is generally different from the relaxed static bulk modulus times volume. Put b_n=2|Θ_n|²/Ω_n. Then

    Σ b_n = B,              Σ b_n/Ω_n² = ⟨I⟩.

This is a use of the familiar first and third energy-weighted [monopole sum rules](https://arxiv.org/abs/nucl-th/0311001). Continuum states require their spectral measure. The new comparison here uses both weights in a detector and an arm. No priority claim. [Nonlocal nuclear kernels](nuclear/README.md) directly challenge replacing the commutators by the local formulas.

For a cold small-strain harmonic network with mass matrix W, stiffness K_s, equilibrium positions X and W-orthonormal modes U_j, the affine displacement has components x_j=U_jᵀWX. Expansion of the elastic energy gives linear coupling f XᵀK_s u, where f=δ ln A and u is coordinate displacement. The transition on the ground mode has |Θ_j|=Ω_j²|x_j|/√(2Ω_j). Thus b_j=Ω_j² x_j², B=XᵀK_s X and I=XᵀWX for the **linearized** sector. The omitted quadratic fluctuation terms can excite more quanta. The sweep projects out translation and checks both sums on four heterogeneous chains. A uniform acceleration does not excite them.

On a symmetric uniform rod of full length D, total mass U and sound speed c_s, the active odd modes are sin(jπx/D) at Ω_j=jπc_s/D for j odd. Spatial integration gives b_j/B=8/(πj)² and inverse-moment fractions 96/(πj)⁴. Here B=U c_s² and I=U D²/12. The [independent local stress calculation](stress/README.md) checks the Ward identity and finite momentum dependence, and exhibits media with identical budgets but different first-line strength.

## Flux and absorption

Normalize a scalar plane wave by 1/√(2ωV_box). Fermi's golden rule for the trace vertex, multiplied by the number of incident quanta per frequency interval, gives in the narrow-line, negligible recoil limit

    rate_j = π |Θ_j|² (dn/dω)(Ω_j)/(6 M² Ω_j)
           = π b_j (dn/dω)(Ω_j)/(12 M²).

Here n is particle number per physical volume. No extra speed factor multiplies a number density. For sparse events with at most one retained tag per primary and efficiency ≤1,

    R_tag ≤ π min[B sup(dn/dω), ⟨I⟩ sup(ω² dn/dω)]/(12 M²).

The second expression assumes sharp modes. The first also works with unit-area nonnegative broadening of each line within the same effective coupling approximation. The result bounds a mean, not an arrival law. The [Lean sum](Tide.lean) checks the finite weighted bound after the physics reduction. This argument requires weak stationary, incoherent spectral illumination, a passive cold target, no stimulated gain, a common long-wavelength operator and complete energy accounting. A monochromatic delta function evades a finite density supremum. For appreciable spatial phase gradients use the full form factor, not the same B for every momentum. Damping reservoirs that respond directly to the field also carry stress. A constant spectral template need not fit a real sample.

## Where the physical bit goes

Quantize the scalar input, one mechanical mode and outgoing bath modes. In a resonant narrow band take the rotating-wave Hamiltonian Ωa†a + Σω_k b†_k b_k + Σ(g_k a†b_k + h.c.) for both continua. For the scalar leg |g_k|=|Θ_j|/(√6 M√(2ω_k V_box)), up to the spatial form factor. Include the momentum translation exp(i k·X_CM) for each absorbed quantum and its inverse for emission. The other leg is a material port with independently specified coupling. Energy and momentum flow into the outgoing packet and recoil. For target mass U, absorption at rest requires ω=( (U+Ω)²−U²−m² )/(2U), before final decay. Near threshold the vacuum emission width into scalar waves is proportional to k, and vanishes at Ω=m. The halo test tunes to kinetic energy above threshold. Do not extrapolate constant widths across it.

In the flat port approximation let Γ_s and Γ_b be energy widths, Γ their sum and d detuning. Solving the linear oscillator equation gives the unitary scattering matrix S=1−u uᵀ/(Γ/2−id), u=(√Γ_s,√Γ_b). The elastic phase convention is free. A degenerate blank can be flipped on the outgoing bath leg by a unitary conditioned on its occupation. With no re-entry a tag distinguishes that leg from the reflected leg without an incident signal phase. This uses a supplied blank, a port-selective coupling and a prepared wave. A one-packet scattering experiment has a physical denominator. At d=0, Γ_s:Γ_b=1:9 and .9 recognition, probabilities per incident bright-channel quantum are .324 recorded, .036 missed conversion, .64 elastic. No false clicks, revoked or pending outcomes in this ideal asymptotic model. For equiprobable empty/single packets, treating a missing click as empty gives .662 correct and .338 wrong. No pre-existing time gate or arbitrary arrival detector is derived. Empty slots need an independent herald to score. Reversal permits incoming bath waves to undo the process. The [output rival](inverse/README.md) changes timing while matching power. Reusing the tape incurs the [previous entropy costs](../LAW-0241/reset/tape.md). If phases are random and launches overlap this one-packet likelihood need not apply.

The conversion peak is 4Γ_sΓ_b/Γ²≤1. A unit peak is possible for a matched incident angular channel. It is not a unit capture probability for an arbitrary halo particle. The area is 2πΓ_sΓ_b/Γ. For a centered flat band of width W, the fraction of the 2πΓ_s area budget is

    (Γ_b/Γ) (2/π) atan(W/Γ).

Critical coupling gives at most half the budget. For Γ_s/W=10⁻⁶, Γ_b/W≈.0012523 reaches .998405 while peak conversion is .003189. Lorentzian integration is checked independently. Stronger coherence or a higher quality factor cannot multiply this integrated passive budget without changing its premises. Compare [resonant mass searches](https://arxiv.org/abs/1508.01798) and [haloscope integrated power bounds](https://arxiv.org/abs/1912.11467). On resonance, weak signal power scales with coupling squared, effective stiffness and storage time until bandwidth, losses or backreaction matters. A magnetic conversion region and this elastic device have different source operators.

## Numerical decision

Take m=.020 eV, ρ=.4 GeV/cm³ as an assumed local cold density, n=ρ/m, v=.001 and W=mv²/2. The cold benchmark takes a flat kinetic-energy interval [W,2W]. A second case has independent Gaussian velocity components of deviation v, giving density in u=kinetic energy/W of √(u/(2π)) exp(−u/2). In one kg year with **assumed** B/kg=(5000 m/s)² in ordinary units, the ceilings are .0050761 and .0012283 events. An isolated ideal first rod mode gives at most .0041145 and .0009956 respectively. Replacing the local density with the prior cosmic mean gives 1.60×10⁻⁸ in the flat case. The one-event target fails. Even without Poisson assumptions P(at least one) is bounded by the mean. At thermal equilibrium the occupation at this gap is .856 at 300 K and 6.33×10⁻²⁶ at 4 K. Background rates need the actual widths and number of active modules.

**Material limitation.** The formal fundamental rod length πc_s/m is .517 nm. Continuum elasticity there is uncontrolled. Treat the kg as a sum of small modules with a specified stiffness budget. No real material with this full strength on a halo line is claimed. An atomistic dynamical matrix, strain vertex, damping, spatial overlap, cooling and readout are needed. The kg ceiling is conditional even before these losses. For scalar coupling variations see the [force screen](phase.md).
