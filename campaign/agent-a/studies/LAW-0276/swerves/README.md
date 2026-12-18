# Can particle swerves receive the signed vacuum transfer?

**Ordinary positive massive diffusion fails as the sole compensator.** It heats the ensemble on average. A signed vacuum would also require cooling and, in general, independent spatial momentum transport. A different drift, state-dependent forcing or another reservoir changes this conclusion at the cost of further microscopic physics.

[Protocol](design.md) · [Calculation](audit.py) · [Output](audit.log) · [Lean](Shape.lean) · [Axioms](Shape.log) · [Replay](replay.sh)

## Massive particles and local conservation

Use signature −+++, ℏ=c=1. The continuum model follows [Dowker, Philpott and Sorkin](https://arxiv.org/pdf/0810.5591), especially Eqs. 22–24, with the positive diffusion constant κ normalized by the proper-time backward generator κΔ on the mass shell of radius m. See also the [diffusing scalar receiver studied by Calogero](https://arxiv.org/abs/1107.4973), with unit mass in the kinetic equation. We neglect collisions and other forces. In a local inertial frame put E=√(m²+|p|²) and use

    hⁱʲ=δⁱʲ+pⁱpʲ/m²,   √h=m/E,   Δf=(E/m) ∂ᵢ[(m/E)hⁱʲ∂ⱼf].
    L=(m/E)κΔ,    Δp^ν=3p^ν/m²,   LE=3κ/m.

Proper time is dilated in going to coordinate time. The same first moment gives, for a species with local phase-space density f,

    N^ν=∫ f p^ν d³p/E,      T^μν=∫ f p^μ p^ν d³p/E,
    ∇μ T^μν=(3κ/m) N^ν,     ∇μ N^μ=0.

The moment calculation assumes no boundary losses. It follows by integrating the transport equation against p^ν and using the backward generator. SymPy checks the differential operator. General covariance of the kinetic description and validity of the continuum limit are assumptions. The mass-shell diffusion preserves particle number and hence an assigned charge. The current of energy and momentum is a **mean** source.

A pure vacuum stress −λg^μν requires the sum of these sources to equal ∂^ν λ. A nonnegative sum of future causal currents is future causal, so in the local frame −∂ₜλ≥|∇λ|. Even a homogeneous rising interval violates this test. Also, lowering the index gives an exact one-form. A current with nonzero curl fails the line integral around a rectangle, even with the correct time component. For constant κ and m the divergence of this weighted sum is zero by number conservation. Taking one more divergence thus requires **□λ=0** distributionally. A homogeneous comoving population with conserved counts gives a³ dλ/dt constant and nonpositive. This rules out a white forced cone history as the prescribed mean exchange. Spatial gradients can still propagate as free waves subject to the current and curl conditions. Lean checks the homogeneous sign and Z3 checks a projected spatial component and loop equality. Individual random particle kicks can reverse the energy change. To enforce exact conservation on each noise history one would have to correlate those fluctuations with the vacuum increments, derive the opposite recoil and handle the mean heating as well. The free generator supplies none of these correlations.

## Even transfers with the right sign can be too hot

Let K=ρ−mn≥0 be kinetic energy density and P pressure. For each freely moving particle E−m≤|p|²/E≤2(E−m). Hence K≤3P≤2K. In ln a time, particle number conservation gives K′+3(K+P)=J, where J is heat received per physical volume per e-fold. Then K′+5K≥J. For J≥0 on the final h e-folds, integrating yields

    K₀ ≥ exp(−5h) ∫ J d ln a,    ∫ J d ln a ≤ 3 exp(5h) w₀ ρ₀.

This includes redshifting between heating and observation. With h=.1, a total received .1 of the present critical density and final massive fraction .26 imply w₀≥.07776. For a chosen cold tolerance w₀≤.001 the maximum transfer is .0012861 of present critical density. This bound concerns energy delivered to freely streaming particles, with no compensating cooling or removal. It does not equate a final positive vacuum fraction with previously transferred heat. Lean verifies the single-particle and energy inequalities. The integrating-factor step is analytic. Arb supplies the constants.

## Two scales and the missing law

The embedded nearest-rapidity prescription in [Sec. II of the diffusion paper](https://arxiv.org/pdf/0810.5591) chooses a future element within proper time τ_f. At fixed incoming tangent minimize the rapidity r relative to that tangent. For a **fresh** Minkowski Poisson region of density ℓ⁻⁴, integrate τ³dτ sinh²r dr dΩ. The exact first-step survival law is

    Pr(r_min > r) = exp[−π(τ_f/ℓ)⁴(sinh(2r)−2r)/4].

Proper step duration has independent density 4τ³/τ_f⁴ and mean 4τ_f/5. At τ_f≫ℓ the leading survival law is exp[−(π/3)(τ_f/ℓ)⁴ r³]. For independent renewals the small-jump moment E r²≈6(κ/m²) E τ yields

    γ = κ/m² ≈ (5/24) Γ(5/3)(3/π)^(2/3) (ℓ/τ_f)^(8/3) / τ_f.

The numerical prefactor is .18237764. This is a 3+1 dimensional estimate for the explicitly renewed toy. The [particle simulations](https://arxiv.org/abs/0911.5595) concern different finite simulations. Reusing a single order leaves excluded regions from earlier searches and correlations. The proper cutoff and tangent use continuum geometry. The intrinsic chain prescriptions in the same paper instead use an integer forgetting number and choices among candidate successors. There is no established identity τ_f=ℓ_k between this memory and the wave operator's nonlocality radius. Even imposing that equality in natural units is an extra postulate. Multiplying ℓ by s and τ_f by s^(8/11) keeps the leading γ fixed. A calibrated heating rate alone cannot read both scales or show that duration or length emerged. It measures γ times exposure in the following experiment.

For one neutrino mass eigenstate, the local energy quadratic variation rate is 2mγ(E−m²/E). Thus E[E_t]=E₀+3mγt and Var E_t≤2mγE₀t+3(mγt)² for monochromatic initial energy. The ultrarelativistic one-axis angular RMS proxy is √[2γt(m/E₀)³], at small spread. For static light travel over 1 Gpc, ℓ=10⁻³³ m and m=.05 eV, the following are leading renewal examples. Arb evaluates the inputs, without certifying the renewal approximation.

| cτ_f | γ per second | Mean gain in eV | Relative RMS ceiling, 1 TeV | Relative RMS ceiling, 1 PeV |
|---|---:|---:|---:|---:|
| 10⁻¹⁵ m | 5.47×10⁻²⁶ | 8.44×10⁻¹⁰ | 2.38×10⁻¹¹ | 7.51×10⁻¹³ |
| 10⁻¹³ m | 2.54×10⁻³³ | 3.92×10⁻¹⁷ | 5.12×10⁻¹⁵ | 1.62×10⁻¹⁶ |

This estimates stochastic broadening of on-shell particles. It gives no coherent change to E²−p²=m² or virtual Higgs and top propagators. A neutrino analysis at IceCube or KM3NeT would require source spectra and redshifts, mass and flavor mixtures, cosmological propagation, acceptance and energy reconstruction. These small examples do not imply detector sensitivity.

## Photon drift and a spectral discriminator

Use the distinct number-density equation of [Dowker et al., Eqs. 36 and 43–44](https://arxiv.org/pdf/0810.5591), for count density f=dN/dE in a static homogeneous frame,

    ∂ₜ f=−(k₁+k₂)∂E f+k₁ E ∂E² f
         =−(3k₁+k₂)∂E f+k₁ ∂E²(E f).

Thus the mean drift is a=3k₁+k₂. The energy variance from a monochromatic beam is 2k₁E₀t+k₁at² for a number-preserving process with the corresponding moment boundary conditions. For a=0 allow any boundary atom at E=0. Negative drift requires a boundary prescription for low energies and can remove photons. No random change of direction or polarization is specified. The massless generator cannot be inferred by inserting m=0 in the massive formula.

At the paper's illustrative one-parameter upper scale k₁=3×10⁻⁴⁴ J/s with k₂=0, 1 Gpc gives mean gain 5.78×10⁻⁸ eV and fractional RMS 1.96×10⁻¹⁰ at 1 TeV or 6.21×10⁻¹² at 1 PeV. With k₂=−3k₁ the mean gain vanishes and leading variance remains. This is an older CMB-based scale. The joint bound would depend on both parameters. The example ignores redshifting and absorption. For an expanding history the comoving energy a_scale E has an effective exposure ∫a_scale dt with this generator. A Fermi or higher-energy width test must separate the unknown intrinsic line width and detector response from the predicted variance proportional to initial energy.

**A shape test survives tuning away mean drift.** Put x=E/T in the Planck count spectrum x² Σ exp(−nx). At first order, dropping a common exposure divided by T, the response polynomial multiplying each exp(−nx) is

    k₁ n² x³ + n(k₂−3k₁) x² − 2k₂ x.

A temperature change has shape n x³, a chemical potential change −n x², and a Compton y distortion n² x⁴−4n x³ in these count conventions. An exact combination over a continuum would have to match the leading Wien term, hence y=0, k₂=0, temperature coefficient k₁ and chemical coefficient 3k₁. The n=2 cubic term then forces 4k₁=2k₁. Only the zero diffusion and drift pass. SymPy derives the response, Lean verifies the coefficient implication and Z3 checks incompatibility. A real CMB fit would project through frequency bands with foregrounds and calibration covariance. A polarization change needs another transport operator. This spectral residual is a possible independent diagnostic even though an adjustable photon drift could change the mean exchange sign.
