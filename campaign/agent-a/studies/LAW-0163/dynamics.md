# Gravity, quantum dynamics and operational clocks

**CONDITIONAL truncation.** Work on a smooth branch, away from changing stabilizers. In units ℏ=c=1 use the reduced Planck mass M, Einstein signature (−+++), and real dimensionless coordinates q. The action is
$$
\int\!\sqrt{-g}\left[\frac{M^2}2R-\frac{M^2}2 G_{AB}\partial q^A\partial q^B-V(q)
-\sum_a\frac{\Re f_a(q)}4 F_a^2+\cdots\right]-\sum_i\int m_i(q)\,ds_i .
$$
The last term represents dilute matter after matching. Do not double count those particles in the gauge-sector stress. A single normalized direction χ has Gχχ=2 and canonical φ=√2 Mχ. Matter derivatives include binding and matching. A truly free kinetic mode has no required scalar charge. A nonzero gradient is an additional interaction.

## Field-space metric

**CONDITIONAL large-radius approximation.** With K dimensionless take real line element Gdq²=2Kᵢⱼ̄ dzⁱd z̄ʲ and pull it back by the branch Jacobian, including induced odd shape and bundle motion. For complex structure set
$$
\Omega=\mathrm{Res}_{P=0}\frac{\omega_{amb}}P,\quad
\Pi=(\int_{A^I}\Omega,\int_{B_I}\Omega),\quad
D=i\bar\Pi^t\Sigma\Pi>0,\qquad
g^{WP}_{i\bar j}=\frac{D_i D_{\bar j}}{D^2}-\frac{D_{i\bar j}}D .
$$
Use the product of homogeneous projective volume numerators and orient the symplectic basis for positive D. Derivative periods are residues with numerator −ωₐₘᵦ ∂ᵢP and denominator P² transported by the Gauss–Manin connection. Use 74 periods on the tetraquadric quotient and 24 on the bicubic quotient. This specifies the metric by integrals, without a numerical period evaluation. Cover normalization changes the log by a constant. These are distinct spaces.

**VERIFIED intersection algebra.** The classical cubic prepotential convention is ℱ=−κᵢⱼₖ XⁱXʲXᵏ/(6X⁰), up to polynomial conventions. On the bicubic cover κ₁₁₂=κ₁₂₂=3 with pure cubes zero. The volume is 3v₁v₂(v₁+v₂)/2. On the tetraquadric cover only three distinct indices survive, each with κ=2, so the volume is twice the sum of the four triple products. In pullback coordinates divide the cover integrals by nine and two respectively on the quotients, with no claim that every coordinate divisor gives an integral downstairs basis. Use Tⁱ=vⁱ+i bⁱ and
$$
K=-\log(S+\bar S)-\log \mathcal V-\log D+K_{bundle},\quad
K_{i\bar j}^{T}=\tfrac14(\mathcal V_i\mathcal V_j/\mathcal V^2-\mathcal V_{ij}/\mathcal V),
\quad K_{S\bar S}=1/(4(\Re S)^2).
$$
[Exact reference matrices](metrics.log) are positive with radial contraction 3/4, over Q with two reduction checks. For example the bicubic at (1,1) gives diagonal 5/16 and off-diagonal 1/16. This uses classical intersection data in a heterotic leading kinetic ansatz. It does not assert an exact heterotic special geometry.

**CONDITIONAL bundle metric.** For horizontal harmonic representatives aᵢ take the positive L² form c/𝒱 times the integral of gᵐⁿ Tr(aᵢₘ† aⱼₙ) over X with the Riemannian measure, c positive of order α′ in consistent length units. Freeze it at the reference point and whiten it to the identity in a local complex frame. Use a horizontal frame for shape changes, ignoring higher α′ corrections and constant-frame errors away from the point. [Heterotic moduli metric](https://arxiv.org/abs/1605.05256). Canonical lengths of polynomial parameters are not known. In particular t is neither proper time nor a canonically normalized field.

## Coupled equations

**VERIFIED consequences of the action.** Let H=ȧ/a in proper time, βᵢ=d ln mᵢ, and take homogeneous cold species with number densities proportional to a⁻³ and uncoupled radiation. In a spatially flat expanding patch,
$$
3M^2H^2=\tfrac12 M^2|\dot q|^2+V+\sum_i\rho_i+\rho_r,\quad
-2M^2\dot H=M^2|\dot q|^2+\sum_i\rho_i+4\rho_r/3,
$$
$$
D_t\dot q^A+3H\dot q^A=-M^{-2}G^{AB}(\partial_B V+\sum_i\rho_i\beta_{iB}),\qquad
\dot\rho_i+3H\rho_i=\rho_i\beta_i(\dot q).
$$
The exchange terms cancel in total energy conservation. Radiation scales as a⁻⁴ in this approximation. Finite-temperature trace anomalies and changing degrees of freedom would source the scalar. A massless, source-free momentum redshifts as a⁻³ in a parallel frame. Extrapolating a local free velocity to the early universe can make its energy dominate.

**VERIFIED weak-field implication.** Varying the worldline action gives a nongeodesic acceleration −(gᵘᵛ+uᵘuᵛ)∂ᵥ ln m. For long-range light eigenstates the force relative to Newton is 2G⁻¹(βᵢ,βⱼ), restricted to those eigenstates. For one χ this is bᵢbⱼ with bᵢ=∂χ ln mᵢ. At finite mass the point-source acceleration has an additional (1+mr)exp(−mr) factor. An extended Earth requires a form factor. [Composition and ranges](data/README.md). The single-direction velocity costs Ωkin=χ̇²/(3H²). Thus even allowing a free initial momentum, the free-fall upper bound on the charge sets a **lower** bound on the kinetic cost of a specified nonzero drift in that model.

## Hamiltonian constraint and relational time

**VERIFIED classical reduction.** Take a fixed comoving cell of coordinate volume V₀, lapse N, x=√6 ln a and B=M²V₀a³. Treat the homogeneous fluid densities as functions of conserved comoving particle counts, masses and a. Set U=(V+Σρᵢ+ρᵣ)/M². Ignoring spatial gradients and the gravitational boundary derivative gives
$$
L= B[(-\dot x^2+G_{AB}\dot q^A\dot q^B)/(2N)-NU],\quad
p_x=-B\dot x/N,\quad p_A=B G_{AB}\dot q^B/N.
$$
The dots here refer to the chosen coordinate label. The Hamiltonian is N𝒞/(2B), with
$$
\mathcal C=-p_x^2+G^{AB}p_Ap_B+2B^2U=0.
$$
The lapse equation is the Friedmann constraint. [Symbolic check](metrics.py) and [Lean implications](Gravity.lean) cover the local orthonormal algebra.

**CONDITIONAL quantum formulation.** Quantize the displayed densitized constraint in one chosen ordering, taking G independent of x. With ΔG the Laplace–Beltrami operator use
$$
[\hbar^2\partial_x^2-\hbar^2\Delta_G+2B^2U]\Psi=0.
$$
Factor ordering, the inner product, quantum state, boundary conditions and applicability of minisuperspace are inputs. In a free flat patch, plane waves satisfy pₓ²=|p|². On one expanding branch pₓ<0, evolution in x is given exactly by iℏ∂ₓΨ=√(−ℏ²ΔG)Ψ on the associated positive-frequency Hilbert space. With one free normalized modulus q and p_q>0, dq/dx=−p_q/pₓ=1 if no other momenta are excited. It is a clock on that branch. With spectators, a scalar clock needs nonzero p_q and nonnegative pₓ²−|p⊥|²−2B²U. Zero momentum is an explicit failed clock.

**CONDITIONAL semiclassical regime.** For a rapidly varying phase S₀ and slow light factor, the principal symbol gives the Hamilton–Jacobi equation. After absorbing the transport amplitude the directional derivative along the classical background is
$$
\partial_{\tau}=B^{-1}[-(\partial_x S_0)\partial_x+
G^{AB}(\partial_B S_0)\partial_A] .
$$
The cross derivative with the light factor yields the leading Schrödinger equation in proper time τ when background and light scales separate and branch interference is negligible. For an x-dependent squared frequency Θ, simply imposing iℏ∂ₓΨ=√Θ Ψ introduces a term proportional to iℏ∂ₓ√Θ upon squaring. The free exact reduction does not carry over unchanged. [Quantum cosmology context](https://arxiv.org/abs/gr-qc/0604013) and [time review](https://arxiv.org/abs/2211.09173).

**VERIFIED observable consequence.** On a monotone expanding solution d ln α/d ln a=A( q̇ )/H. For a clock transition the cycle count is the integral of ν(q) d ln a/H, and the ratio of two contemporaneous cycle increments is ν₁(q)/ν₂(q). Both the lapse and a separate evolution label cancel. A changing α can change the clock frequencies themselves. Quoting slopes per laboratory year still uses an operational standard. In the retarded solution the scalar starts at rest and the matter and vacuum forces can oppose one another. Use x as clock, not a globally monotone bundle modulus.

**UNRESOLVED interpretation.** These conditional predictions require no additional external coordinate-time observable. They still assume a Lorentzian gravitational action, a branch, initial records, a ruler and the relation of phase to detector readings. The same ratios follow in a conventional proper-time description. A time-reversed branch and different entropy boundary data are available. Neither the thermodynamic arrow nor a fundamental versus emergent duration is experimentally identified.

**VERIFIED in the specified rolling solution.** The possible force reversal can be located explicitly. The sign of the comoving drive after choosing d>0 is the sign of NL a³−cₚΩb. The root is about 0.00631, below the chosen starting scale factor 0.01. Thus χ is monotone on (0.01,1] for nonzero d and can also label this history after its initial zero-momentum endpoint. The free plane-wave example uses q=√2χ. The sourced trajectory is a separate semiclassical example. Relaxing the state, coupling or starting assumptions can destroy monotonicity.
