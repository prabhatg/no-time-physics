# Can mixed work be large while axial charge stays small?

[Action and numerics](dynamics.md) · [Lean](Mixed.lean) · [Arb and Z3](check.py) · [Results](check.log) · [Spectral attack](capacity/README.md) · [Coherent attack](kinetic/README.md)

## A common budget for both tests

Use physical GeV units and the expanding homogeneous solution. Let ρ include all energy received from the roll, including matter and its decay products. Require positive components, mean pressure ≥0, seed ≤δD, δ=10⁻¹⁰, D=π²106.75(170 GeV)⁴/30, d=D/A=.00579398. The scalar potential is V. Put e=(φ̇²/2+V+ρ)/A, μ=φ̇/f, and Mₓ=E₊·B₋+E₋·B₊. The signs of the helicities are chosen to give positive power μ〈Mₓ〉 into the fields. Until first arrival at D, d≤e≤e₀=1.000001 by total matter continuity. With ω=(a/a_hit)³,

    (1−δ)D ≤ ∫ω μ〈Mₓ〉 dt,    I=∫ω μ²dt,    T=∫ω dt.

Assume .8≤F=1+Y≤1.3 and 0≤H≤m. These loose envelopes can also be motivated from the Einstein frame. On its expanding branch with nonnegative total enthalpy, the initial energy in units 3M²m² is approximately u²/(1+4u²), including the scalaron potential (1−1/F)²/4. At u=.10670 this gives |1−1/F|<.21. The bounds are explicit hypotheses, including across preparation.

The positive Jordan constraint implies H★=H+Ḟ/(2F)≥H₀√(e/F). Integrate the derivative of ω(F/F_hit)^(3/2) to obtain ∫ω√e dt ≤ L/H₀ with L=(1.3/.8)^(3/2)√1.3/3. Thus, writing U=√(2e₀ A)/f,

    T ≤ L/(H₀√d) = 96.94/m rounded up,
    I ≤ U² L/(H₀√e₀).

This is why the long-duration result can be stronger than the unweighted 5200/m test. The weight uses the geometry supplied to the model.

## A local test which survives cancellation of the mean

Consider a homogeneous, isotropic, exchange-symmetric ensemble on a periodic slice. Each charge species has centered jointly Gaussian fields with zero self electric–magnetic covariance at the same point. In the equal linear response model this follows from the opposite helicities, equal independent preparations and deterministic mean stress. Averages include the ensemble. Write E and B for the total electric and magnetic energies per volume across both copies, so each species has mean squared electric strength E and magnetic strength B. For either self product S=Eᵢ·Bᵢ, Wick contraction and Cauchy give

    〈Mₓ〉² ≤ 4 E B = 12〈S²〉,    〈S⁴〉=5(EB)²/9,    ‖S‖₄ ≤ D/2,
    D²(1−δ)² ≤ 12 I ∫ω〈S²〉dt.

Demand the local equation ṅ+3Hn+div_phys j₅=κS−R, with κ=g²/(2π²), zero initial charge, ‖n‖₄⁄₃ and ‖j₅‖₄⁄₃ ≤ C D^(3/4), and ‖R‖₄⁄₃ ≤ Γ C D^(3/4). A local kinetic bound by C times local energy to power 3/4 would suffice. This is an extra closure for charge **and transport**. [The torus example](capacity/README.md) shows why its application to the vacuum-subtracted current cannot be assumed.

Multiply by S and integrate by parts in space and time. The derivative of ω cancels expansion in continuity. Hölder controls the endpoint, derivative, flux and loss. For physical momenta ≤P, product support is ≤2P, giving ‖∇S‖₄≤6P‖S‖₄ by the periodic Bernstein inequality on each axis. Alternatively impose this norm bound directly. Define bₛ=2∫ω‖Ṡ‖₄dt/(DT). A necessary condition follows.

    κ D^(1/4)(1−δ)² ≤ 6 C I [1+(bₛ+6P+Γ)T].

For the linear response, Maxwell gives RMS derivative bounds (2H+P+U+Ω)√D and (2H+P)√D per species using the equal energy of the two current copies. Isotropic Gaussian vector L8/RMS is (945/81)^(1/8)<1.4. Product differentiation and Hölder therefore give bₛ≤4(4m+2P+U+Ω). Use P=150m, Ω≤30m, C=1.4 and Γ=0. [Arb](check.log) bounds the ratio of the left side to the allowed right side.

| f/M | Duration ≤1/H₀ | Any duration with geometry | Extra Γ/m required at least |
|---|---:|---:|---:|
| .02 | 1308 | 160.7 | 365531 |
| .01 | 319 | 39.28 | 89614 |
| .005 | 76.5 | 9.40 | 20543 |
| .0025 | 17.6 | 2.16 | 3093 |

Entries rounded down. Thus the hot Gaussian trajectories cannot simultaneously obey these local kinetic assumptions. This does not exclude general quantum states. The unweighted 5200/m bound alone fails at every coupling. The standard band passes P, the wide and earlier controls need separate support checks.

**A concrete evasion.** Choose transverse standing fields E₊ along x proportional to cos kz, E₋ along y proportional to −sin kz and magnetic fields equal to the opposite electric fields up to a common sign. Both S vanish pointwise at maximal mixed work. Random orientation and translation yield isotropic one-point second moments, including the same cross correlations as a Gaussian pair with independent electric vectors and exchanged magnetic vectors. The fourth moments differ. The coherent case needs phase locking and still permits pair creation from the electric invariant. [Independent threshold, remnant and local switch tests](kinetic/README.md) quantify this alternative.

## A separate electric obstruction without Gaussian statistics

At fixed coefficients in a nonexpanding patch a growing mode obeys

    (λ+ν)[λ²−p(μ−p)] + Ω²λ = 0.

For ν=0, Ω≥|μ|/2 excludes positive growth. For ν>0 and 0<p<μ the polynomial changes sign between zero and infinity. Yet 4Ω²λ≤(λ+ν)μ², which can make growth extremely slow. A static Debye mass should not simply be added to the transverse dispersion.

For an expanding history use the equal Drude equations from [dynamics](dynamics.md). Collect both fields into vectors and let X interchange them. Substitute ΩE=ċ+(2H+ν)c, integrate by parts and use Faraday's law. With c initially zero,

    Ω ∫ω μ〈E·XB〉 = μ_f〈c·XB〉_f
      + ∫ω〈[(H+ν)μ−μ̇]c·XB + μ c·X curl_phys E〉dt.

The roll bounds |μ̇|≤3HU+3A/(Mf)+D/f² since |〈Mₓ〉|≤D. Each paired RMS product is bounded by D, with another factor P for curl. Set R₀=3A/(Mf)+D/f²+(ν+P)U. The dissipated radiation Q obeys ∫ων〈c²〉dt≤4D/3 from its redshift equation. Cauchy on c against fields of RMS ≤√(2D) yields

    Ω(1−δ) ≤ 7U/3 + R₀ min(T,√(8T/(3ν))).

Use T for ν=0. Neither a primordial thermal bath nor a DC approximation enters. At ν=1 GeV even the strongest drive requires Ω≤.00376 GeV. By comparison one equilibrated relativistic Dirac species at 170 GeV and g=.3 has [Debye scale](https://arxiv.org/abs/hep-ph/9508280) 29.44 GeV and [plasma frequency](https://arxiv.org/abs/hep-ph/0005223) 17 GeV. A constant hot response from the start fails by over 4500×. The comparison is conditional. A dynamically generated Ω would introduce a derivative term. A singular conductivity matrix can leave a free direction. For a purely Ohmic law with minimum σ, completing the square bounds the field energy increment by DI/(2σ) up to first hit. At σ=1 GeV the increment is below 2.02×10⁻⁷ D. The total work also obeys W²≤2DI∫ωσ|E|²dt/σ≤8D²I/(3σ) for scalar constant σ and a radiation sink.

## Chirality stress requested by B

These Dirac charges are new. There is no SM Yukawa coupling to assign to them without changing the action. For scale comparisons take [thermal estimates](https://doi.org/10.1007/JHEP02(2020)117) Γ=c y² T with c=.001 to .01, y_e=2.94×10⁻⁶ or y_t=1, held at 170 GeV. The electron gives Γ/m=.294–2.94 and the top 3.4×10¹⁰–3.4×10¹¹. These are stress scales, not a broken-phase calculation or a coupled spectator network. See [right-handed electron kinetics](https://arxiv.org/abs/1902.07220).

For the [single-field identity](../LAW-0250/bound.md), take |R|≤ΓCρ^(3/4). Then z=(ρ/A)^(1/4) at first hit obeys z≤d₁C(2W+3G²t/M+WΓt), d₁=G/(κf), W=√2+d₁C. At f/M=.0025 through 5200/m the electron-scale upper estimate gives ρ/A≤1.19×10⁻²³. Top-scale loss removes this veto and the local two-field veto. The passive electric test survives. Real charge exchange between species can conserve other anomalous combinations. Neither sink is a derivation of baryogenesis.

The continuum estimates here are analytical. Lean verifies the algebraic identities and final implications. The parameter substitutions are certified separately. The [spectral argument](capacity/README.md) concerns integrated charge and cannot substitute for the local norm assumption.
