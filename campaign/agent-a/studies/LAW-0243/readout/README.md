# How many phonon records leave the crystal?

[Design](design.md) · [Thermal extension](sharp.md) · [Energy extension](line.md) · [Port calculation](port.py) · [Output](port.log) · [Centroid](line.py) · [Centroid output](line.log) · [Proofs](Load.lean)

**A scalar absorption strength alone cannot predict a readable rate.** Taking the entire [LAW-0242 flat-halo budget](../../LAW-0242/spectrum.md) as one resonant line in one kg, an illustrative measured optical linewidth scale and 90% tag efficiency reduce .005076 per kg year to at most **3.45×10⁻⁸** in the tuned passive port below. The intrinsic thermal background has the same transfer function. A free spectrally flat noise level in the signal band makes the signal power unidentifiable.

This independent review received the parent area and phase estimates and a request to test a passive thermal port. The kg allocation, width interpretation, thermal reservoirs, spectral filters and count laws are conditional. No demonstrated instrument combines these capabilities.

## Port with a finite bandwidth

Use ℏ in eV seconds, annual exposure t=31557600 seconds and the earlier flat scalar kinetic band [W,2W] with W=10⁻⁸ eV above m=.020 eV. Write E₀=m+1.5W. An optical mode with intrinsic damping width b feeds a vacuum readout of width e. Both are **energy** widths. Set η=.9 as the probability of tagging an outgoing quantum. For d=E₀−E_res, detuning D=E−E_res and no appreciable scalar loading, the linear passive input-output solution gives

    A(E)=4be / [(b+e)²+4D²],       z(E)=η A(E).

The transmission amplitude is √(be)/[(b+e)/2−iD]. The reflected amplitude from the hot side is 1−b/[(b+e)/2−iD]. The two probabilities sum to one. Compare the [quantum noise review](https://arxiv.org/abs/0810.4729). The reactive frequency shift is included in the resonance energy. For the measured band assume the rotating-wave, stationary and Markov approximations, a cold line with no incoming dark excitations, and no probe-induced heating. Emission into the readout removes energy and the backing bath restores the thermal population. These reservoirs and the tagger consume resources. A purely isolated finite oscillator gives a different history.

Let R₀=.0050760736731 be the ideal count per year for the kg, f the fraction of that oscillator-strength budget on this line, and n(E,T)=1/[exp(E/kT)−1]. In weak response the additional spectral occupation *referred to the intrinsic input* is s=fR₀ℏ/(tb) inside the flat band and zero outside. Indeed the normalized absorption profile has density [(b+e)/(2π)]/[D²+(b+e)²/4] and the fraction routed into the line is e/(b+e). Thus

    S = f R₀ η e/[π(b+e)] × atan2(2W(b+e), (b+e)²+4d²−W²)
      = ∫band z(E) s t dE/(2πℏ),
    B = ∫band z(E) n(E,T) t dE/(2πℏ).

The area calculation and direct integration agree to 10⁻⁶ relative. The single-tone load maximizing A is e=√(b²+4D²). For negligible W, maximum S at fixed b occurs at d=0 and e=b. The numerical code optimizes e at finite W. A rigorous upper estimate at any tuning follows from A≤1, giving S≤ηfR₀W/(2πb). The best attainable narrow matched rate stays close to this bound. Altering e or the detuning cannot improve S/B for a flat intrinsic occupation. Reducing the intrinsic dissipation b genuinely helps in this model. The tiny-b limit eventually invalidates neglect of the incident port width.

## Material scale and sensitivity

[Hase et al., antimony, Eq. 2 and Fig. 2](https://arxiv.org/pdf/1411.5135#page=3) give a low-temperature A₁g frequency 4.67 THz around 7 K and an amplitude-dephasing fit with a .10 ps⁻¹ background plus .06 ps⁻¹ spontaneous anharmonic term. In a lifetime-broadened model an amplitude decay γ gives FWHM b=2ℏγ. Use .16 ps⁻¹ as a trial passive loss, giving .21063 meV. Also use .06 ps⁻¹ to omit the background completely. Pure dephasing, local disorder and decay into acoustic daughters need not be equivalent to a hot linear port. A dark-count prediction requires dissipative noise calibration. The line below the 7 K measurement floor is an extrapolation. These calculations transfer only a reported width scale. They do not assign an antimony trace charge or establish an optimal crystal.

| Width model | Detuning in meV | e/b | S per kg year with f=1 |
|---|---:|---:|---:|
| .16 ps⁻¹ tuned | 0 | 1 | 3.452×10⁻⁸ |
| .16 ps⁻¹ at 4.67 THz | .68645 | 1 | 2.970×10⁻⁹ |
| .16 ps⁻¹ at 4.67 THz | .68645 | 6.594 | 9.091×10⁻⁹ |
| .06 ps⁻¹ tuned | 0 | 1 | 9.205×10⁻⁸ |

A tuned full-strength .16 ps⁻¹ probe needs about 8.68×10⁷ independent kg years for 95% probability of at least one signal-only tag in the rare-event limit, before any energy cut. Splitting the strength among more independent hot ports keeps at most that signal and adds their backgrounds. A large scalar coherence length does not by itself provide a single cold readout mode.

## A temperature scan and a rival

For a phase-random circular Gaussian incident field, outgoing Fourier modes have independent geometric counts in the ideal large-t limit, mean μ=z(n+s) on the band, zn off it. This state follows by linear mixing of Gaussian displacements and vacuum. It differs from a coherent tone of fixed magnitude and unknown phase. An individual geometric count has variance μ(1+μ), no information on the common phase and information 1/[μ(1+μ)] for μ. This can also be derived from the geometric probability μ^j/(1+μ)^(j+1). Compare [thermal light metrology](https://arxiv.org/abs/1412.5609). The independent-mode approximation is appropriate when the spectral scale exceeds the inverse run duration. No adjacent temporal and spectral bins are double counted.

For each year the signal rule is at least one detected in-band count, the null has s=0. For any incident brightness, click probability is 1−exp[−∫ln(1+μ)t dE/(2πℏ)]. Null clicks are false positives and no-click under signal is a miss. In this ideal irreversible exit model all prepared exposures terminate, with zero revoked or pending labels. This assumes a timer and known detector live time. Imperfect η stochastically removes individual quanta. It is not a free postselection. Detection probabilities count a whole predeclared kg year including empty runs.

| Bath | Darks per year in band | False positive | Power for f=1 | Known-bath information for log density |
|---|---:|---:|---:|---:|
| 2 K | 2.75×10⁻³⁷ | 2.75×10⁻³⁷ | 3.45×10⁻⁸ | 3.45×10⁻⁸ |
| 4 K | 4.34×10⁻¹² | 4.34×10⁻¹² | 3.45×10⁻⁸ | 3.45×10⁻⁸ |
| 7 K | .273794 | .239511218 | .239511244 | 4.35×10⁻¹⁵ |

The equality temperature at the tuned center is E₀/[k ln(1+1/s)]. For f=1,.01,10⁻⁵ this gives 4.732, 4.326 and 3.833 K. A laboratory test could calibrate damping and measure the change of outgoing counts with temperature and external coupling. At 7 K this model's thermal occupancy exceeds the f=1 target 5.03×10⁻²² by **7.93 million**. No real thermometry at that occupancy is claimed. The full-width Markov count in the log integrates a constant bath level through a Lorentzian across all detunings, tηn eb/[ℏ(e+b)]. Treat its 18117 counts at 7 K as a formal bandwidth comparison. Real low-energy tails, imperfect filters and nonthermal excitations need separate data.

**Identifiability.** A flat but unknown intrinsic level n₀ and signal s yield identical laws for every load when the sum is fixed. This is an exact rival for Gaussian signals. Write J=∫z/[(n+s)(1+μ)] t dE/(2πℏ). Known-bath log-s information is s²J. Profiling n₀ gives zero on one flat band, and s²J_on J_off/(J_on+J_off) with a calibrated adjacent sideband of equal width (s=0 there). A contaminant supported only on the signal band exactly restores the ambiguity. Unknown f is also degenerate with density. For an exactly Planckian bath use the derivative g=∂n(E,T)/∂n(E₀,T). Profile by projecting the in-band indicator off g in the J weight on all measured bands. At 4 K the residual information on the narrow band alone is 2.34×10⁻¹⁸, increasing to 3.45×10⁻⁸ with the sideband. These are local design numbers. Tiny means, physical positivity and uncertain temperature laws preclude interpreting their reciprocal directly as a finite-sample discovery exposure.

**Recording cost.** A complete spectral tape has ∫[(1+μ)ln(1+μ)−μln μ] t dE/(2πℏ ln2) bits in the asymptotic compression limit. The two bands at 7 K give 27.07 bits per year. Erasing that entropy in an independent 4 K bath costs at least 1.04×10⁻²¹ J without side information. Keeping one click bit instead costs its binary entropy and loses spectral information. Sparse compressed entropy is an average over many trials. It prices neither the actual refrigerator, pumped clocks nor the physical blank capacity. The hot bath injects noise even when all tape storage is free. No local phase pilot is present. Extremely squeezed initial states would need isolation from this same loss. At .16 ps⁻¹ intrinsic amplitude damping the earlier .207 μs coherent window lasts over 33000 amplitude decay times.

## Agent B's 20 meV line and a joint range measurement

The [QUALIPHIDE preprint](https://arxiv.org/abs/2607.19319) reports a 13 meV threshold with a 41-pixel superconducting array. Its [energy model, p. 6](https://www.researchgate.net/publication/410697638_Dark_matter_searches_with_a_13_meV_threshold_superconducting_sensor_array) gives readout noise 2.8±.2 meV and intrinsic photon resolution 5.8±1.2 meV at wavelength 55 μm (about 22.54 meV). Transfer their quadrature sum σ=6.4405 meV to a hypothetical fully converted 20 meV event. This is a nearby **photon** benchmark. It is not a measured phonon conversion efficiency or energy response in our target. A direct silicon substrate comparator is [TESSERACT, p. 2](https://arxiv.org/pdf/2503.03683#page=2), .233 g at 361.5±.4 meV baseline rms, 18.1 times the desired energy. These are sensitivity examples from distinct technologies, without a claim to an absolute world record.

At 20 meV the frequency is 4.836 THz. W=10⁻⁵ meV gives W/m=5×10⁻⁷. Frequency-filtered counting above and calorimetric inference below are separate designs. In particular the 13 meV energy cut does not implement a 10⁻⁵ meV filter. Even a single measured count with σ=6.44 meV spans 644050 halo widths rms. The ideal number of independent full-energy events to locate the centroid within W is ≥4.15×10¹¹ with no gain drift. Measuring the width is harder. A centered uniform line convolved with Gaussian noise increases the variance by W²/12, only 2.01×10⁻¹³ fractionally. Expanding the convolution to second order gives leading information (W/σ)⁴/72≈8.07×10⁻²⁶ per uncut event in log W for fixed σ and free centroid. An imperfectly known σ can absorb this leading signal.

Use a Gaussian at m with fixed calibrated σ, a hard E>13 meV cut, unknown line intensity and zero contamination. The small kinetic offset must be restored in a precise mass fit. Write a=(13−m)/σ, P the Gaussian upper tail at a and u the standard density at a divided by P. Profiling the intensity gives the conditional truncated-Gaussian location information times the expected accepted sample size. Per expected pre-cut signal,

    I(log m)=P(1+a u−u²)(m/σ)²=5.44412,     P=.861453.

Move both quoted width inputs to their simultaneous low or high errors and this becomes 9.417 or 3.430, illustrating sensitivity without a joint uncertainty claim. The [independent integration](line.py) on [13,60] meV uses intensities S times the Gaussian plus B/47, with an equal-exposure off-target measurement for the same B. Integrate outer products of intensity derivatives divided by intensity and take the Schur complement of both normalizations. At B=0 fix it absent. All B>0 examples are synthetic controls.

| Pre-cut signal per kg year | I(log m), no darks | I(log m), B=1 | Ten-year chance of ≥1 signal in one kg | Factor for .95 chance |
|---|---:|---:|---:|---:|
| .00507607 ideal | .027635 | .00018287 | .04279 | 68.51 |
| 3.45203×10⁻⁸ matched | 1.8793×10⁻⁷ | 8.54×10⁻¹⁵ | 2.974×10⁻⁷ | 1.0074×10⁷ |

The latter already includes .9 upstream tagging. These ten-year chances assume independent Poisson signal arrivals, guaranteed one-to-one energy transfer and zero additional threshold losses beyond the modeled cut. The ideal linewidth-free ceiling alone makes a one-kg ten-year falsification unlikely. The measurement to attempt first is a calibrated 4.836 THz injection with an independent substrate-energy tag and a measured sideband, to test total collection, efficiency and dark-law assumptions. An optical conversion pump would require independent power and phase accounting.

For an independent Yukawa range measurement λ with mλ=ℏc, the profiled information for log m adds to that for log λ if both use independent calibration and the universal mass hypothesis is imposed. For testing a discrepancy instead, Var[log(mλ/ℏc)] is at least the sum of the two reciprocal informations in a regular large-sample design. A free energy gain or offset erases single-line centroid information when the width in reader units is fixed. Absolute scales and calibration covariance are necessary. None of these calculations estimates mass from actual detected scalar events.

## Scope and replay

Clock units, live time, frequency standards, linewidth, geometric aperture, mass and detector gains are supplied. Tags and their order do not provide an absolute duration or distance. A fundamental metric with identical records survives. [Lean](Load.log) checks seven reduced identities, including the loading optimum, matched controls and the Fisher projection. Z3 checks six exclusions and three satisfiable controls across both logs. Arb checks the tuned signal bracket and the equality-temperature range. The initial guessed 3–4 K bracket and its sign check failed. The corrected 4.73–4.74 K interval is a post-scoring certification. The physical mapping, stationary model, fits and sensitivity estimates are conditional. Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent dependencies.
