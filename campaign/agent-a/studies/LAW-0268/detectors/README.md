# Conditional tensor prediction and the laboratory test

**Numerical result.** Under prompt conversion the inflationary descent simulation gives 52.6 MHz and Ω_GW h² ≈ 1.36 × 10⁻²⁴ per unit ln f for its strongest measured shell. Halving the integration step moves the maximum to 86.8 MHz. The separate half-energy simulation peaks near 281 MHz but a larger box moves that maximum to 62.6 MHz. **The tensor peak has not converged.** These finite windows cannot establish the final stochastic background. Conversion and subsequent source phases remain unknown.

Run `./replay.sh` from this folder. It checks the design hash, Arb propagation, analytic controls and the published numerical bins. The first portion of `propagate.log` contains histories and an artificial calibration spectrum. The lattice transfer is in `bins.log`. Arb intervals cover arithmetic with the given decimal inputs only. Grid and source errors dominate.

### Comparing the runs

[Comparison table](comparison.md) lists prompt taper-20 results. Modes counts signed spatial Fourier vectors in the winning shell, MHz denotes its geometric center and Peak denotes Ω_GW h² per ln f. Band integrates Ω_GW h² over the same six log shells, q = .28650 to 1.28403. This additional check, chosen after seeing the bins, avoids unequal ultraviolet limits and the lowest sparse shells. ASD is the stochastic strain amplitude spectral density and Noise is the ideal 2 kHz pair's per-sensor noise threshold below, both in Hz⁻¹ᐟ².

For the descent (e = 1, s = 1780–2240) the fall peak has only 12 modes over 46.46–59.65 MHz. The next contender at 86.8 MHz wins in the half-step run. The 76.59–343.26 MHz integral is less sensitive to this step change, 9.90 versus 9.79 × 10⁻²⁵. Changing the launch and seed gives 8.61 × 10⁻²⁵. Large short-wavelength scalar power, coarse meshes and an ongoing source undermine continuum extrapolation. For the half-energy case (e = ½, s = 20–240) the corresponding band is 91.08–408.21 MHz and the base integral 1.54 × 10⁻²⁵. The finer descent mesh gives 7.46 × 10⁻²⁵ in the descent band. The wide descent run has no fragmentation by s = 2240. It is excluded from the detector estimates. These comparisons are conditioned on reaching fragmentation within the recorded interval. The missing onset prevents inferring either a general detector target or a lower bound.

## From fields to radiation

Use reduced Planck mass M = 2.435 × 10¹⁸ GeV, G = 1555848.307 GeV (energy scale), m = 9059.32 GeV, q = k_phys/m and e = ρ_total/G⁴. Expansion within the short windows is negligible for the transfer, H/m ≈ 4.48 × 10⁻¹¹ at e = ½. Even q = .35 exceeds H/m by 7.8 × 10⁹. For each transverse traceless (TT) polarization with unit tensor norm, assume linear Einstein propagation, no incoming tensor perturbation and source 2Π_TT/M². The canonical scalar gradient stress is 32 G⁴ times the dimensionless gradient products in `../lattice/spectrum.py`. With both signs of the spatial momentum in the Fourier sum and free final energy M²⟨ḣᵢⱼ² + |∇hᵢⱼ|²⟩/8, a shell gives

    B_bin = ρ_GW,bin / G⁴
          = [512 G⁴/(m² M²)] Σ_(q,pol in bin) |∫ ds W(s) Π̂_pol(q,s) exp(iqs)|² .

Here s = mt and Π̂ excludes the 32 G⁴. Pairing opposite momenta cancels the sine-cosine interference in the free energy. The coefficient agrees with 16 m_p/M at relative 1.5 × 10⁻⁷ using the rounded scale inputs. The executable tests the polarization sum against an independent TT projector on rank-two stresses. A longitudinal gradient alone gives zero. Tensor momenta arise from convolutions, so the scalar growth maximum q ≈ .35 need not survive projection. The central spatial derivative and continuum projector differ at finite spacing. The transfer cannot repair aliasing or missing modes.

The quoted result models a source multiplied by a window W and then freely propagating. For y″ + k²y = J, a constant source on [0,L] gives free energy 2 sin²(kL/2)/k² after abrupt switch-off. Convolving J with a unit-area box of duration τ preserves its time integral but multiplies that energy by sinc²(kτ/2). At kL = 31π the suppression is 0.005 for kτ = 9π and exact cancellation for 10π. A long static stress can therefore mimic a measurable signal at a cutoff. Window variation tests this effect without proving the physical decay law.

## Propagation through an unknown conversion

Let R = ρ_emit/ρ_conversion ≥ 1, N = ln(a_conversion/a_emit), p the fraction going to the observed thermal bath, D its subsequent comoving entropy growth factor and gρ, gs its energy and entropy counts at conversion. The benchmark takes p = D = 1, gρ = gs = 106.75, gs0 = 3.91. For a single constant w > −1 use N = ln R / [3(1+w)]. For successive stages add their N, or use the measured expansion directly.

    T_R = G [30 e p/(π² gρ R)]^(1/4)
    z = a_emit/a_today = exp(−N) (Tγ/T_R) [gs0/(gs D)]^(1/3)
    f = q m z /(2π ℏ)
    Ω_GW h²(f) = [B_bin/Δln q] G⁴ z⁴ / [3 M² (ℏ H100)²] .

Use the spectral mean over Δln q = .25. The initial fractional intensity is B_bin/e per bin. The transfer already includes the factor 1/e. It assumes a freely propagating, subhorizon relativistic tensor field with no later damping or production. For e = 1 the prompt frequency coefficient is 267.33 MHz and the multiplier on B_bin/Δln q is 1.606 × 10⁻⁵. At e = ½ they are 317.92 MHz and 3.212 × 10⁻⁵. Scalar q = .35 thus maps to 93.57 or 111.27 MHz respectively. This is a comparator. Transplanting the half-energy B_bin to e = 1 would require a new dynamical hypothesis.

At fixed bath properties define ΔN = (ln R)/4 − N. The frequency changes by exp(ΔN) and the spectral amplitude by exp(4ΔN). For w = 0, ΔN = −(ln R)/12, the same shift that affects the pivot. An R = 16 matter era mimics a subsequent entropy doubling. Equal density drops in matter and stiff eras cancel. The ratio Ω h²/f⁴ is insensitive to this common redshift. A single measured spectrum cannot recover the entire history. Taking gρ = gs = 190 as an extra-species stress moves the half-energy coefficient to 303.00 MHz. A precise result requires actual species thresholds and entropy flow.

| Window or history | Center MHz | Peak Ω h² per ln f | h_c | √S_h in Hz⁻¹ᐟ² |
|---|---:|---:|---:|---:|
| Base, taper 20 | 280.6 | 1.97 × 10⁻²⁵ | 2.00 × 10⁻³⁹ | 1.19 × 10⁻⁴³ |
| Half time step and snapshot interval | 280.6 | 1.97 × 10⁻²⁵ | 2.00 × 10⁻³⁹ | 1.19 × 10⁻⁴³ |
| Base, taper 40 | 280.6 | 1.83 × 10⁻²⁵ | 1.93 × 10⁻³⁹ | 1.15 × 10⁻⁴³ |
| Base, abrupt | 280.6 | 2.06 × 10⁻²⁵ | 2.04 × 10⁻³⁹ | 1.22 × 10⁻⁴³ |
| Base, matter R = 3 | 256.0 | 1.37 × 10⁻²⁵ | 1.83 × 10⁻³⁹ | 1.14 × 10⁻⁴³ |
| Base, matter R = 10⁸ | 60.4 | 4.25 × 10⁻²⁸ | 4.31 × 10⁻⁴⁰ | 5.54 × 10⁻⁴⁴ |

This table describes the half-energy ensemble. Centers are geometric means. The base peak bin contains 264 signed spatial modes. The resolved base integral is 2.35 × 10⁻²⁵. Additional stress histories can interfere coherently, so summing powers would require an independent argument about loss of relative phases.

## What instruments would need

Use the [one-sided stochastic convention](https://link.springer.com/article/10.1007/s41114-017-0004-1), h_c² = f S_h = 3 H100² Ω_GW h² /(2π² f²). For a weak Gaussian stationary isotropic background and two identical instruments with independent white noise S_n, let Γ be their absolute cross-response to S_h. Within a locally flat band of width b, SNR ≈ √(2 T b) |Γ| S_h/S_n. Achieving SNR 5 requires each noise ASD ≤ √S_h (2 T b)^(1/4) √(|Γ|/5). Take one Julian year and ideal |Γ| = 1. Real response, integration duty, trials and correlated noise may severely degrade this target. The lattice does not resolve a kHz band. The estimates assume local smoothness and negligible drift.

At the fall shell center the same one-year test requires ≤1.03 × 10⁻³⁹ Hz⁻¹ᐟ² for a 2 kHz band or ≤7.37 × 10⁻⁴⁰ Hz⁻¹ᐟ² for Q = 10⁵. Its inferred h_c is 2.80 × 10⁻³⁸ and √S_h is 3.86 × 10⁻⁴² Hz⁻¹ᐟ². At 100 MHz the corresponding fall shell gives Ω h² ≈ 2.88 × 10⁻²⁵, still a factor 2.08 × 10⁵⁰ below the historical limit. The comparisons below use the 281 MHz base and its 100 MHz shell.

| Concept | Required test and comparison |
|---|---|
| [Resonant electromagnetic cavities](https://arxiv.org/abs/2203.15668) | Tune a pair to ≈281 MHz. At Q = 10⁵, b ≈ 2.81 kHz, the optimistic per-instrument target is 3.46 × 10⁻⁴¹ Hz⁻¹ᐟ². A coherent-wave strain threshold cannot be used directly. |
| [Levitated superconducting sensor](https://arxiv.org/abs/2408.01583) | The proposed 1 kHz–1 MHz band misses the base shell. A design reaching it with b = 2 kHz needs ≤3.18 × 10⁻⁴¹ Hz⁻¹ᐟ² under the same ideal conditions. Its quoted ∼10⁻²⁰ in-band scale gives no sensitivity estimate here. |
| [Magnon resonance](https://arxiv.org/abs/1903.04843) | The cited 8.2 and 14 GHz examples miss the shell. A retuned pair needs the same 2 kHz target, with a fresh sample-size and polarization response calculation. |
| [Graviton to photon conversion](https://arxiv.org/abs/2312.17636) | The radio estimate Ω ≲ 10¹³ near hundreds of MHz assumes a 0.1 nG field. For h = .68 the base peak would require Ω ≈ 4.3 × 10⁻²⁵. Plasma, field coherence and foregrounds enter this comparison. |
| [Direct stochastic interferometry](https://arxiv.org/abs/0803.4094) | A historical 2 kHz band at 100 MHz gave Ω h² < 6 × 10²⁵. The corresponding eight-mode shell gives 3.96 × 10⁻²⁶ if smooth, a factor 1.5 × 10⁵¹ below that bound. The ideal pair target there is 6.70 × 10⁻⁴¹ Hz⁻¹ᐟ². |

See the [high-frequency review](https://arxiv.org/abs/2501.11723) for detector limitations. No demonstrated sensitivity in these examples tests this benchmark.

## Calibration and emergence

Use [Fixsen](https://arxiv.org/abs/0911.1955) Tγ = 2.72548 ± .00057 K, [CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) k_B and ℏ in GeV units, H100 = 100 km s⁻¹ Mpc⁻¹. The independent photon-density check gives Ωγ h² = 2.474 × 10⁻⁵. Replacing gs0 by [3.931](https://arxiv.org/abs/1803.01038) raises f by .179%, larger than the .021% temperature error. The standard ideal high-temperature bath assumes 28 bosonic and 90 fermionic degrees of freedom weighted by 7/8 for fermions.

Time and length remain separate inputs. Counting cycles can label a duration after specifying the evolution and calibrating m and detector clocks. Counting Fourier cycles yields a wavelength relative to the box. A length in meters needs a spatial metric, the scale m or its thermal calibration, and the redshift. This transfer assumes FLRW propagation and laboratory standards throughout. A fundamental metric realizing the same records remains allowed.
