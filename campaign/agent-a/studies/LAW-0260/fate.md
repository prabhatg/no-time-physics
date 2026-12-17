# The price of retaining a second anomaly

## A heavy threshold still heats the copy

[Detailed balance](inverse.md) · [Rates](inverse.log) · [Late protocol](leak.md) · [Checks](leak.log) · [Continuous exchange](return.md) · [Solver](return.py) · [Results](return.log)

There are two effects missing from a cold branching ratio. The carrier can return an on-shell radial particle, and a thermal radial particle can decay through a very heavy virtual carrier. At h=1 a 60 TeV Q has Γ(Q→dσ)=8.98×10⁻⁷ GeV, about 7.5 million times its tiny Higgs-mixing width. The 90 TeV value is 3.11×10⁻⁶ GeV. The 1.512 PeV unrotated mirror has no such decay. The mixing width κ² Q/(16π) for κ=10⁻⁸ gives a lifetime 2.19×10⁻¹³ s there. [Survival bounds](burst/README.md) assume unblocked decays before nucleosynthesis and no late sources. Removing the mixing with h′=0 risks stable colored relics. A triangular real mixing preserves the tree determinant. Neither a baryon asymmetry nor an exact CP symmetry follows.

### A useful integral

For a thermal radial gas of mass m and Maxwell-Boltzmann density n=m²T K₂(m/T)/(2π²), the time dilation cancels the energy in the decay current. The g′g′ channel transfers m Γ_g′ n. Assume a radiation background at fixed g, T proportional to inverse scale factor, an initially empty copy and no backreaction. Write x=m/T and r=Γ_g′/H_SM(m). Then

    ρ′/ρ_v → [15 r/(π⁴ g)] ∫₀^∞ x⁴ K₂(x) dx = 225 r/(2π³ g).

The integral is 15π/2 by the gamma-function identity and is [checked by quadrature](leak.py). At α_s′=.08 and p′≈3 the two fits give ratios .00247 within rounding. Even with a Boltzmann-suppressed mirror carrier, the virtual threshold remains. Its height depends on p′, α_s′ and the radial population. The number is not an unconditional floor.

### Detailed balance with a massive species

The [first calculation](leak.py) splits the baths at prescribed m/T. The [second](return.py) determines the heat flow. Both model an internally equilibrated radial plus axion gas at temperature A, retaining the massive heat capacity. Keep the two radiation baths at T and T′. For the carrier channel use a dilute gas with Q and d at T. In the rest frame average over the scalar emission cosine u. Write z=E_Q/T and k=√(z²−Q²/T²). Then e=E_σ/T=[z(1+m²/Q²)+ku(1−m²/Q²)]/2. With 12 states the net power into the scalar gas is

    12 Q Γ_Q T³/(2π²) ∫ dz k ⟨e exp(−z)[1−exp(e(1−T/A))]⟩_u.

This is the difference between forward and reverse occupations at the actual bath temperatures. It vanishes at T=A and changes sign with T−A. For each gluon bath include mΓ_g[n(T_i)−n(A)] with a simple thermal mass factor. Also test the grey axion opacity. The Friedmann equation includes all fluids. At a matching temperature near 2m on the descending history, conserve the sum of visible and scalar energy when sharing it between visible radiation and thermal axions plus a massive equilibrium population. Keep the mirror energy. The solution replaces the later segment of the earlier calculation. No additional decay share is added on top of the earlier axion prediction. The assumption that the gas has reached internal equilibrium is challenged by varying the matching point from m to 4m. The calculated inverse rates greatly exceed H around m but do not guarantee momentum equilibrium.

| Visible Q | T_a/T | T′/T | Axion ΔN | Mirror ΔN | Sum | Additional pivot shift |
|---|---:|---:|---:|---:|---:|---:|
|60 TeV|1.07036|.23803|.03514|.02391|.05905|+.00078|
|90 TeV|1.09487|.24675|.03847|.02761|.06608|+.00112|

The results following join 2 for each mass in the log include the matching correction. Moving the join gives totals .05868–.05911 and .06573–.06613. For prescribed initial temperatures at 2m, reducing the carrier power by ten gives .06323 and .06906. Altering radial decoupling and the gluon width in the simpler model spans .0268 to about .10. Constant g and equilibrium heating, the shapes of both colored spectral functions, low-temperature axions and mirror neutrino decoupling matter. The .06 boundary cannot be decided from these examples. The 60 TeV example would require another factor .11/.059≈1.86 in radiation precision for unit signal to noise. Resolving the .007 difference needs about 16× plus much better theory.

## Radiation or cold mass?

The primary radiation test assumes a duplicate SM with the same light spectrum and independent late entropy conservation. Use the usual photon and neutrino temperature ratios as an approximation. A pure glue sector is a different model and would change the susceptibility and pressure matching. For final visible V, mirror W and free axion U fractions with equal early bath degrees,

    ΔN_eff = (7.44720 W + 2.85792 U)/V.

[Arb](check.log) gives V>.905001, .966193, .979437 for thresholds .3, .1, .06 when **all** the extra energy redshifts freely. The corresponding mirror-only values are .961276, .986750, .992008. Distinguish these from shares at first production. Stable heavy matter cannot use this conversion.

The laws here preserve net baryon numbers. With zero initial values both final asymmetries vanish. Annihilating symmetric hadrons can heat mirror photons and neutrinos. Their residual freeze-out, recombination, baryon acoustic effects and light nuclei have not been calculated. With negligible symmetric remnants the cold density ratio is (m′_B/m_B)(N′_B/N_B), where N counts net baryons in the same comoving volume. An exact copy needs 5.4 times the net number. At the 60 TeV late temperature ratio it needs a mirror yield per mirror entropy of roughly 3.4×10⁻⁸ for ordinary yield 8.6×10⁻¹¹. Equal yields fail. The large yield ratios in [the earlier stress](stress.log) apply before late transfer.

[The hadron challenge](chiral/README.md) increases the confinement scale by 5.4. At leading chiral order equal χ then requires light masses smaller by 157.46, giving a pion around 25 MeV and a baryon near 5 GeV. This needs another mass pattern and an asymmetry. For an isolated gapped gas under the stated Gibbs hypotheses the maximum thermal energy ratio at 37 versus 106.75 degrees of freedom is 3.49×10⁻⁸. Even the small early heavy-copy ratios exceed it if imposed on that model. Late leakage of order .002 would be worse by over four orders of magnitude. Cooling a closed gas through number-changing reactions is insufficient under those assumptions. A pure glue theory with a different mass gap needs a fresh calculation, including possible [glueball decays](https://arxiv.org/abs/2406.18635). No empirical overclosure bound on an unspecified copy is inferred.

The common phase's primordial rms near 2.15×10⁻⁶ permits an uncorrelated cold log-yield response of only about 3.8 per radian at the .031 screening fraction. The aligned even response vanishes to first order. Strings, coherent misalignment, perturbation conversion, thermal restoration, a baryon source and an actual yield remain open. No abundance was used in the pivot fit.
