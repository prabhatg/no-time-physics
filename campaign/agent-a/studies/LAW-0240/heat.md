# Can Planck-density records and the vacuum estimate coexist?

[Plan](plan.md) · [Transport and thresholds](heating.py) · [Numbers](heating.log) · [Cosmology](cosmos/README.md) · [Fisher information](scale.md)

**For the same local, Hermitian white-noise measurement with unit marks, no.** The conclusion changes for classical sprinkling, global records, altered marks, fixed Jordan cells, a dissipative bath or an active detector with different dynamics. A classical order density need not equal the rate of physically recorded quantum measurements.

## Cosmological transport of the added energy

Use ℏ=c=1, m=.02 eV, M=2.435×10²⁷ eV. Write R=νK for the intrinsic recording intensity with K=3M²m²/8=8.89384×10⁵⁰ eV⁴. [LAW-0239](../LAW-0239/quantum.md) hypothesized a local jump L=√R exp[−√(2/3)σ/M] per fixed Einstein cell. Its leading power per canonical mode is (L′)²/2=νm²/8. For a sharp physical three-momentum cutoff Q the source is νP, P=m²Q³/(48π²). This provides a concrete normalization, without deriving the jump from the action. Q=m is the lowest benchmark, not a physical lower bound.

Assume newly injected free excitations with momentum k, energy √(m²+k²) at scale factor a and energy √(m²+a²k²) today. Their number per comoving volume acquires a³. For constant power per mode per proper time, the present energy is

    ρ₀ = ν P F/H₀,
    F = ∫ da a²/E(a) ∫₀¹ 3u² du √[(1+a²u²Q²/m²)/(1+u²Q²/m²)].

Integrate from a=1/1000001 to 1. Take E²=.315/a³+.000092/a⁴+.684908 and H₀=67.4 km/s/Mpc as a fixed comparison based on [Planck VI](https://arxiv.org/abs/1807.06209). Instantaneous oscillator energy is here assigned to an incoherent particle distribution. This step requires free propagation, phase averaging and frequencies large compared to H. Vacuum subtraction, decays, stimulated occupation, interactions and reservoir dynamics can change this transfer. For a≤1 the ratio lies between a and 1, [proved algebraically](Record.lean) after squaring. Radiation and dust therefore bound F between .213398 and .267942. The two quadrature resolutions agree within 10⁻¹⁰. This is numerical convergence.

| Q | P in W/m³ | F | ν at ρ₀=ρcrit | Maximum R^(1/4) |
|---|---:|---:|---:|---:|
| 20 meV | 2.140×10⁵ | .250808 | 3.120×10⁻³² | 72.58 keV |
| 200 meV | 2.140×10⁸ | .215173 | 3.637×10⁻³⁵ | 13.41 keV |
| 1 eV | 2.675×10¹⁰ | .213481 | 2.933×10⁻³⁷ | 4.019 keV |

B's undiluted one-Hubble-time test gives ν≤7.83×10⁻³³ at Q=m. Dilution increases the ceiling. At a 1% critical budget ν≤3.12×10⁻³⁴, R^(1/4)≤22.95 keV. Reaching the full critical density would invalidate the fixed background. These are conditional consistency screens, not measured limits. Energy injection must be supplied by another sector. For a homogeneous source its balance has −νP on the donor side. Keeping a vacuum donor fixed while injecting energy would violate covariant conservation. The finite example in [apparatus](apparatus.md) pays the exchange explicitly.

## The 90-order mismatch

M⁴=3.52×10¹⁰⁹ eV⁴ requires ν≈3.95×10⁵⁸. Even at the most generous Q=m screen R/M⁴≤7.90×10⁻⁹¹. In the independent, zero-mean, unit-action mark law of [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274) the rms density on a fixed four-volume V is √(R/V). Keeping the same reference cone, the LAW-0167 value 3.314×10⁻¹¹ eV⁴ becomes at most **2.95×10⁻⁵⁶ eV⁴**. One cannot simultaneously use the same white local measurement to make the marks and the original normalization to explain dark energy. Thinning already generated records does not undo heat. Enlarging each mark by more than 10⁴⁵ imports another free normalization. Unobserved events with a separate record channel can evade the comparison, at the cost of dropping the proposed identity between the two rates.

The [feedback study](cosmos/README.md) tests gravitational histories separately. It does not assume the local quantum monitor. The frozen cone used to get the 1.31 estimate already contains the target vacuum fraction. The earlier 0/32,768 and this LAW's feedback filters have different denominators and predictions.

## Dissipation and non-demolition

For each oscillator take jump operators √[Γ(n_B+1)] a and √(Γ n_B) a†, with n_B=(exp(ω/T)−1)⁻¹. The rate equation is ṅ=−Γ(n−n_B). Its finite-temperature fixed point obeys detailed balance. At a fixed cutoff, the late energy above vacuum in a static bath is

    ρ_T = ∫₀^Q k² dk √(m²+k²) n_B /(2π²).

The static threshold ρ_T=ρcrit gives T≈5.50 meV (63.82 K) at Q=m and 4.735 meV at Q=1 eV. At 1 meV the first ratio is 7.52×10⁻⁹. With redshifting, zero initial excess, fixed physical band, incoming modes empty and a maintained bath, past Bose occupations on characteristics are no larger than the current n_B, so this static value bounds the instantaneous energy. A medium must still stabilize T and supply energy. No automatic relation to the old click rate follows. Matching only the integrated initial power would set Γρ_T=νP. Even a generous Γ≤.01m and ρ_T≤ρcrit would require ν≤.00109 at Q=m. The .01 choice is illustrative. Modewise matching is stronger. Other reservoirs and non-Markov dynamics are unrestricted by that equality.

[Dissipative CSL](https://arxiv.org/abs/1408.6446) and [dissipative Diósi–Penrose](https://arxiv.org/abs/1408.6460) introduce relaxation to avoid continual heating. Their coupling operators and spectra differ from these scalar modes. The [non-interferometric review](https://arxiv.org/abs/2203.04231) discusses a residual heat scale near 10 pW/kg. For a copper-like absorber of density 8960 kg/m³, assigning a fraction f_abs of all local scalar power to the absorber gives f_abs ν≤4.19×10⁻¹³ at Q=m under that ceiling. Even full capture is much weaker than the cosmic screen. Free escape makes this laboratory comparison blind. No direct experimental limit on ν is inferred. Energy eigenprojectors give nondemolition records, but a strictly local conserved observable needs special interactions as [tested here](detector.md).
