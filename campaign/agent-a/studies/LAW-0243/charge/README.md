# Which nuclear response differences survive a change of representation?

[Agent B #524 · finite momentum, experimental sensitivity and the composition null](silicon.md)

[Design](plan.md) · [Fourth phase extension](extension.md) · [Moments and phases](probe.py) · [Output](probe.log) · [Interval checks](split.py) · [Results](split.log) · [Lean](Current.lean)

**Rotating the probe together with a scattering-equivalent Hamiltonian cancels the apparent discrepancy exactly.** The smooth alternatives of [LAW-0242](../../LAW-0242/nuclear/README.md) match only selected phases. I find a new phase that separates them, then construct actual scattering equivalents with the very same bound states as those alternatives. This gives an internal control on inferring a stress response from calibration. The parent model's binding energy 2.76125 MeV already fails the physical 2.224575 MeV deuteron test. No new empirical nuclear prediction follows.

This independent review received the parent formulas and numerical results. Radial wave-function derivatives and units follow the parent. The reflection, scattering comparison and interval tests are additional calculations.

## A phase left out of the matching

Use relative momentum k, threshold length a, h=ℏc, t=140/√π MeV, y=p²/t², Y=k²/t², z=γ²/t² with γ the common binding momentum. For r measured phase inputs define d=r+3,

    J(y) = (y+z)² ∏ᵢ(y−yᵢ),     Wₑ(p)=exp(−y/4)+e A exp(−y)y J(y) L_d^(1/2)(y).

Here e=0,±1. The three previously matched lab energies are .625, 1.005 and 2.540 MeV. Use the same nonrelativistic lab conversion and A=6.103515625×10⁻⁶. The Hamiltonian on radial L²(dp) has free kinetic energy p²/(2μ) and the parent's attractive separable perturbation with vector p√Wₑ. Solving the scalar separable equation and subtracting its threshold value gives

    k cot δ = [−h/a − (2k²/π) PV∫₀^∞ Wₑ(p)/(p²−k²) dp] / Wₑ(k).

The change in ∫W dp vanishes by Laguerre orthogonality. In the change to the principal value, replace J(y) by J(Y) since [J(y)−J(Y)]/(y−Y) is a polynomial of degree d−2. After multiplying by exp(−y)√y L_d^(1/2), its integral is zero. The remaining integral uses polynomial division and PV∫₀^∞ exp(−x²)/(x²−Y) dx=−√π Dawson(√Y)/√Y. Pointwise and integral changes thus vanish at every fitted energy. This also preserves the pole and on-shell residue by the double zero at −z and the same orthogonality.

At **20 MeV** the difference in k cot δ for e=+1 minus e=−1 is **−.00577628846364 MeV**. The 4 MeV difference is only 5.54×10⁻⁷ MeV and fails the design separation target. The [log](probe.log) includes independent subtracted numerical quadrature. The new [four-phase rival](extension.md) also matches 20 MeV by increasing d to seven and adding one factor in J. Taking A=5×10⁻⁸, the 50 MeV difference is **+.01650776335035 MeV**. These are mathematical controls. Higher partial waves, tensor mixing, relativity and experimental precision are outside the screen.

Arb encloses the two displayed decisive differences conditional on the supplied constants and integral reduction. It brackets the Gaussian pole by bisection. Positivity follows from bounding the relative perturbation by .8 through y=128 on 1/128 cells. Beyond that, each root has magnitude below 2. The bound A · (sum of absolute Laguerre coefficients) · y^(d+1)(y+2)^(d−1) exp(−3y/4) decreases there. SymPy checks the vanishing weighted moments through d−1.

## A genuine equivalent pair, compared with the matched kernels

For the normalized real bound states uₑ define v=(uₑ−u₀)/‖uₑ−u₀‖ and R=1−2|v⟩⟨v|. This unitary involution sends u₀ to uₑ. Construct

    H′ₑ=R H₀ R,    Q′ₑ=R Q R,    Q=r²=−h²∂²/∂p².

The reference H₀ here means e=0, including its interaction. Let K denote the free operator. For either time direction ‖(R−1) exp(−iKt)ψ‖=2|⟨v|exp(−iKt)|ψ⟩| tends to zero. The overlap is a Fourier transform of an integrable density after changing variables to kinetic energy. Thus the incoming and outgoing wave operators of H′ₑ are both R times those of H₀. Their product defining the scattering matrix is unchanged. This is the short-range unitary argument of [Ekstein](https://doi.org/10.1103/PhysRev.117.1590). No scattering equivalence preserving the same asymptotic states can identify Hₑ and H₀, because their 20 MeV phases differ.

The original Q is a leading center-of-mass size probe. Take m_j=⟨Qu|(H+B)^j|Qu⟩ for j>0 and m₀=‖Qu‖²−⟨Q⟩². For a consistent transformation every moment and spectral weight is equal by unitarity. The transformed energy second moment μQ′ₑ induces the corresponding integrated transition stress through −[H′ₑ,[H′ₑ,μQ′ₑ]]/2 in natural units. This identity presumes a closed system with a conserved stress and appropriate domains. The [operator evolution of the deuteron](https://arxiv.org/abs/1008.1569) supplies related context.

| Hamiltonian and observable | √(m₂/m₀), e=−1 | √(m₂/m₀), e=+1 | Interpretation |
|---|---:|---:|---|
| H₀, Q | 7.06008 | 7.06008 | Baseline in MeV |
| Hₑ, Q | 7.44387 | 7.47960 | Previous assumed probe |
| H′ₑ, Q′ₑ | 7.06008 | 7.06008 | All moments invariant |
| H′ₑ, Q | 7.69943 | 8.07460 | Probe changed physically by retaining a bare operator |
| Hₑ, Q′ₑ | 7.04218 | 7.07559 | Identical size and variance, different energy weighting |

The last line transfers the same ground-state vector and probe to inequivalent dynamics. It is an adversarial operator assignment. No unique current for Hₑ is inferred. The projector defining R is finite rank and constructed from smooth odd radial states with finite moments. [Numerical checks](probe.log) compare 1024 nodes through 12 Gaussian widths to 2048 through 14. No rigorous quadrature or moment-tail enclosures are claimed. The e=0,±1 bare results agree with the parent.

## Gauge and gravitational consistency

In a fixed total charge sector a conserved forward charge q₀1 commutes with R. At nonzero spatial momentum use the convention k·j(k)=[H,ρ(k)]. Conjugating the entire identity gives the same continuity relation for primed operators. Keeping just a free one-body current instead omits [V,ρ(k)] for a nonlocal interaction whenever this commutator is nonzero. Its longitudinal correction is k[V,ρ]/|k|² for k≠0 when holding the density fixed. Additional transverse current is invisible to this test. No claim of locality follows from writing the longitudinal solution. The universal forward trace charge also continues to use the whole bound mass, including binding, as in [the parent](../../LAW-0242/nuclear/trace.md).

For four-momentum q and signature −+++, a symmetric addition

    ΔTᵃᵇ = (qᵃqᵇ − ηᵃᵇq²) F

is identically conserved. For a regular matrix element F it leaves the forward value unchanged. At zero spatial momentum it changes the spatial trace by 3ω²F. Its static energy-density slope changes the energy second moment by −6F, consistent with the same transition identity with F evaluated at the relevant frequency. Conservation alone therefore cannot choose the complete probe. A new curvature coupling of this kind would be an extra interaction in the microscopic theory. It cannot be freely inserted into the minimal action and counted as an independent prediction. A genuine new test needs an independently matched current or an independently measured matrix element, together with a held-out transition. Neither the model nor physical binding permits a single cold 20 meV scalar to break a nucleus in this ground-state channel.

**Emergence and verification.** Beam, binding and clock scales are supplied. Length uses a calibrated momentum conversion and the spatial metric. A metric yielding identical records survives. [Replay](replay.sh) checks six Lean reductions including arbitrary integer powers under a postulated isometric involution. Five Z3 exclusions and two witnesses test finite reflection, conserved improvements, charge continuity and the threshold. The spectral theorem, scattering limits and microscopic assumptions are analytical. Use the parent environment and optionally pass `--skip-lean`.
