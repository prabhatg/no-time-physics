# G40 · What does a shared action scale predict on a second material?
**Private research checkpoint · 7 December 2026**

One action calibration on simulated material A predicted the fringe rates, free photon absorption and emission lines, mechanical recoil per wave number, and signed excitation-sourced tide for two held-out transitions of material B. The largest relative error in a held-out fringe-rate prediction was 0.04493%, against a frozen 1% tolerance. This is a transfer test of supplied physical laws. The phase update, photon conversion, relativistic mass shell and gravitational source weight each enter the simulator explicitly.

There is a precise obstruction to inferring their common origin. Three local effective rules agree on every A instrument and the ordinary-mass calibration. On B they can change the clock alone, the optical line at fixed mechanical impulse, or the tide at fixed optical and recoil readings. Even a fully gravitating excitation yields zero stationary swap signal when its local pump loses the same energy at the same location. The measurements discriminate specified alternatives in simulation. No physical excitation-sourced tide was measured.

## Calibration and held-out readings

A resting light clock defines a tick by a round trip of duration .25 in the supplied units. Each Ramsey interrogation uses two transverse read phases. The detector records binomial output-port counts, the local tick count and the drive phase. At each of 25 endpoints the generator takes 200,000 trials per quadrature. Mechanical spectroscopy inputs consist of independent, ideal rest-mass assignments, with c=1. The single A one-tick scan gave an angular frequency of 0.79983961 ± 0.00024959 and a reduced action of **0.80016042 ± 0.00024969** from its .64 gap. Quoted uncertainties are one standard error under the supplied shot model; the mechanical standards, drive, and cavity are exact here. No B reading enters this fit.

| Common rule, no B refit | B transition 1 | B transition 2 |
|---|---:|---:|
| Mechanical rest gap | .93 | 1.47 |
| A-based fringe prediction, radians per model time | 1.16227 | 1.83713 |
| Ramsey reading, one-tick cadence | 1.162789 ± .000256 | 1.837477 ± .000250 |
| Ramsey reading, three-tick cadence | 1.162634 ± .000083 | 1.837505 ± .000084 |
| Free absorption / emission angular frequencies | 1.245663 / 1.089746 | 2.045279 / 1.668044 |
| Harmonic mean of the two optical lines | 1.162500 | 1.837500 |
| Signed absorption / emission recoil, model momentum | +.996531 / −.871797 | +1.636223 / −1.334435 |
| Mechanical impulse magnitude / spatial wave number, either line | .800000 | .800000 |
| X minus Y differential acceleration, centrally powered cells | +2.654803×10⁻⁷ | +4.196302×10⁻⁷ |
| Optical-normalized gravitational ratio | .999800 | .999800 |

Tide rows use the 0° source, .125 gate and four excitations per loaded cell. The calibrant swap of three mass units per loaded cell gave +2.140970×10⁻⁷. For B2 the inner probe changed by −9.692022×10⁻⁷ and the outer by −5.495720×10⁻⁷, so the outer-minus-inner result is positive. Rotating the source 90° changed the sign. The 45° orientation was a symmetry null. Reversing subtraction order uses the same two endpoint records; it is a sign check, not an independent exposure. The two gate durations, both individual probes, empty-drive baselines, and every orientation are in the raw and scored tables.

## What the competing rules predict

All rows below use B2, one tick, the same A calibration and the same central energy store. The rows are different simulated worlds. In all four the free absorption impulse was +1.636223. Matter and light have distinct detector ports but share the reference clock and ruler. A reported ratio can therefore be algebraically redundant.

| Rule on B | Ramsey / optical harmonic mean | Absorption impulse / wave number | Absolute signed tide | Optical-normalized gravity |
|---|---:|---:|---:|---:|
| U · common action and ordinary gravity | .999987 | .800000 | +4.196302×10⁻⁷ | .999800 |
| P · material phase action ×1.25 | .800078 | .800000 | +4.196302×10⁻⁷ | .999800 |
| W · packet action ×1.25 | 1.249984 | 1.000000 | +4.196302×10⁻⁷ | 1.249749 |
| H · excitation gravitational weight ×.75 | .999987 | .800000 | +3.147226×10⁻⁷ | .749850 |

W shows why the mechanical calibration and the absolute tide matter. The optical normalization alone registers a 25% gravity discrepancy even though both the impulse and the actual tide equal U. H gives the opposite diagnostic: the photon lines, Ramsey fringes, and recoil agree with U while the absolute tide falls by 25%. The H law is an effective static source alternative. Requiring a divergence-free, universal spin-two source through a fully resolved exchange constrains such weights, as G38 showed. H is not proposed as a covariant completion. Similarly, W labels radiation conversion within isolated transition trials. Transporting the same mode between unlike absorbers would further constrain W.

## From one excitation to three instruments

For a ground target initially at rest, the absorption update adds the four-vector of one collinear null packet. The outgoing target must have mass M_e. For emission an excited target starts at rest and loses a null packet, leaving a ground target with opposite recoil. The forward code solves the unsquared energy residual for each packet; the analytical comparison squares the shell equations. With D=(M_e−M_g)c²,
    
    E_a = D(1 + D/(2 M_g c²))
    E_e = D(1 − D/(2 M_e c²))
    2/(1/E_a + 1/E_e) = D.

Separate free trials are necessary. The emitted photon from an initially resting identical donor lies below the free absorption line of a resting receiver. This experiment supplies a pump at the absorption resonance; it does not silently transfer that recoil deficit between resting atoms. For each emitted or absorbed packet, a calibrated ruler reads adjacent equal-phase positions; a mechanical reader infers v and p=γMv from two positions and reference ticks. A frequency scan reader fits the center from neighboring intensities. Neither the analytic root nor the harmonic mean is passed to those readers. The simulated spectral profile, coherence rotation and wave dispersion have been prescribed. A driven electromagnetic Hamiltonian generating its own resonance is a distinct experiment.

Stored B excitations are prepared by the same absorption update, with opposite incident directions on separate atoms. Four captures at a loaded cell store 4D in rest energy and 4(E_a−D) in recoil. Balanced cooling radiation removes the latter after pooling opposite impulses; the central reservoir recovers that radiation. The inverse sequence unloads a cell. Unloading X and loading Y transfers the stored energy between pairs with equal total and zero center-of-energy shift. In the ideal compact endpoint accounting the central store loses 8D for either two-cell load. The individual null beams carry momentum, while opposite packets at a cell give zero net momentum. The load table records every stage and its reverse, including cleared radiation, support and binding terms. The vertex audit reconstructs signed four-vectors from the mechanical port. Numerically the largest shell residual was 8.89×10⁻¹⁶ and the largest energy imbalance in a loading stage was 1.34×10⁻¹⁵ model units.

The transfer apparatus is idealized. We supplied routing, reversible cooling and final placement. There is no simulation of the transient stress in mirrors, counterbeams, cooling medium or mounts, and no delayed field of the transfer itself. Excited rest mass is read only after radiation and motion clear. In the empty control the full drive returns and the stationary sources equal the unloaded background. An unknown residual stress, heat load or displaced support component with the same swap pattern can imitate the excitation.

## Identifiability proof and independent checks

Write the B matter and packet actions as aκ and bκ. Let η be the B stored-energy active weight relative to ordinary mass, and f the fraction of the net pump energy drawn from ordinary reservoirs colocated with the loaded cells. The remainder comes from the common central reservoir. Let L denote the signed, nonzero differential acceleration for a unit-mass-per-cell swap in the weak static geometry. With ideal instruments and reference calibration κ, the observable equations are

    ω_R = D/(aκ),       Ω* = D/(bκ),       |p|/k = bκ,
    ΔT = L ND(η−f)/c²,                      Q_g = b(η−f).

The last line is exact for the linear initial-acceleration experiment with the same compact spatial patterns. The numerical finite-gate values additionally integrate the trajectories. Under the fixed free null laws (|p|=E/c, k=ω/c), the ratio of recoil action to clock action equals ω_R/Ω*=b/a. Two distinct instruments can check readout integrity while yielding only one independent dimensionless constraint. Multiplying both B actions by the same factor preserves that ratio. Separate mechanical D_B, spatial/temporal calibration, and the absolute A transfer break this degeneracy. A common rescaling of every action and its unit preserves all phase-only probabilities. A whole fringe measures 2π times the radian action scale.

Calibration on A imposes a_A=b_A=η_A=1 and puts no constraint on the positive B coefficients in this class. U and P give the same full probability distribution for all A records but different probabilities for a B Ramsey observation. U and H agree even after *all* optical and recoil records on B are known. Any procedure whose inputs are restricted to those common records must return the same predicted tide for both worlds; the true predictions differ by .25 LND/c² at f=0. This proves nonidentifiability on the stated class, independently of shot count or fitting algorithm. U and W likewise conserve every endpoint four-vector while assigning different angular frequencies to the same energy. A free classical wave packet of suitably chosen energy, wavelength and direction also passes the impulse/wave-number check. Single-packet preparation, independently certified occupation statistics or another nonclassical test is necessary to exclude it.

Changing (η,f) to (η+s,f+s) within the admissible domain preserves the signed swap even when its sign and both probe swaps are known. E.g., a .75 active weight with central supply and a unit active weight with 25% local supply give the same swap. Common-mode fields relative to an independently characterized empty apparatus can supply additional information. For U with f=1 the whole stationary density equals the baseline and the computed tide vanishes at both gates. This is cancellation between two physical sources in the static model, not insensitivity to a gravitating excitation. For H the local reservoir overcompensates and the sign reverses. The post-score audit tabulates 15 explicit pump placements/weights; exact algebra verifies the degeneracy.

An extra postulate can restrict this class. If an autonomous exchange conserves both the additive mechanical energy and a separate additive phase generator with coefficients 1/κ_i multiplying the exchanged sector energies, a nonzero resolved transfer q requires q(1/κ_i−1/κ_j)=0. Thus the coefficients agree along connected transfers. The premise includes the common continuous phase translation, the chosen generator, a stationary interaction with both conservation laws, and complete accounting for participating reservoirs. Event order and energy conservation alone provide none of these additional conditions. The argument does not fix the overall dimensional scale or gravity source. Equivalently, one can test each conversion with independent mechanical, clock and optical records and determine the active swap with a characterized pump and independently calibrated gravity probe. That is a measurement route rather than a derivation.

## Supplied structures, calibrations and limits

| Component | What the computation receives |
|---|---|
| Time, synchrony and phases | Flat 3+1 inertial background, signature convention (+−−−) for the shell, stationary simultaneous preparations and common time unit; .125 cavity length, perfect mirrors and light speed 1 imply a .25 tick. Ideal gate times .125 and .25 include a half tick with supplied timing. A phase-stable external oscillator supplies the .19+.07t read phase and quadratures. There is a bounded-frequency prior for unwrapping; a regularly sampled clock alone admits aliases. |
| Spatial and mechanical standards | Euclidean lab ruler and fixed positions, rest masses and gaps, inertial momentum-to-velocity law and flight duration .5. Gap inputs act as independent ideal mechanical standards, with no weighing instrument or uncertainty modeled. No absolute length is inferred here. |
| Material clock and quantum readout | Two specified stationary internal levels per trial, coherent balanced Ramsey pulses, unitary phase increment D Δt/κ_m per segment, Born quadrature probabilities, contrast .89, ideal count/phase efficiency and independent shots. Differential drive shift and recoil are zero by preparation. Pulse generation and the physical establishment of coherence remain open. |
| Radiation and recoil | One null packet, collinear energy-momentum conservation, assigned E=κ_γ ω and k=ω/c, Gaussian scan width .035, exactly known scan settings, ideal spatial phase crossings and zero sweep noise. The pulse width here parametrizes the frequency-response profile. Charge, fine structure, dipole strength, Maxwell polarization, emission rates and photon statistics are not derived. |
| Storage and active stress | Four target atoms per loaded cell, four identical compact cells, baseline 40 each, center 30, compensating ordinary-mass reservoir and known mass 3 per calibration cell. Pump paths and final radiation clearance are ideal. Baseline mass includes targets and apparatus. Supports, heat and binding-stress differences are zero at endpoint by assumption. Active excitation factor is a postulate. |
| Gravity | Static open-space inverse square law at G=10⁻⁶, unit passive coupling, test masses with negligible backreaction, Euclidean distances, prescribed axes/rotations, probe positions 2.8 and 3.2, instantaneous Newtonian field and finite-gate free fall. Probe velocities are exact ideal mechanical readouts on a shared axis and synchronized gates. The experiment supplies both geometry and G; unknown leading gain can cancel in a same-geometry ratio. It tests a stationary weak field and omits relativistic metric evolution, retardation, nonlinear Einstein dynamics and quantum gravity. |

For an illustrative scale only, take 10¹⁶ stored 1 eV excitations per loaded cell, source radius 0.1 m and the same scaled detector positions. The mass equivalent is 1.78×10⁻²⁰ kg per cell. The ideal signed differential acceleration is 8.49×10⁻³⁰ m/s², using the calculated geometric coefficient .07136565. A one-nanogram change in the same mass pattern produces 5.61×10⁷ times that signal. These are hypothetical input values. The simulated tide is noiseless and supplies no claim of practical detectability.

## Failure record and reproducibility

The original preregistration specified a total resting cell mass of 10, which cannot contain its four mechanical targets. A separate **pre-score amendment** changed the baseline to 40 for every arm, preserving the comparison and thresholds. Both documents were saved before generating any G40 records. The inadmissible mass-10 preparation is retained in the protocol. Every competing-rule miss against the common rule is available in scores/checks.csv, separate from whether its predicted failure occurred.

All 3,456 frozen numerical comparisons met their stated expectations, including the predicted misses of P, W and H against U. Many reuse the same events, both subtraction orders or both cadences. They are not independent confirmations. Every true-null score used an absolute bound. Doubling the line spacing shifted a recovered center by at most 4.45×10⁻¹⁶ model angular frequency for the specified noiseless Gaussian model. Halving the orbit integration step changed a signed tide by at most 2.53×10⁻¹⁵ model acceleration. The leading signed instantaneous prediction differed from the finite-gate tide by at most 1.04×10⁻⁶ fractionally in nonzero cases. Raw click counts and min visibility preserve the effect of finite sampling. No measured laboratory data enter G40. The previous brief cites Rainville et al., Nature 438 (2005), doi:10.1038/4381096a, for the different, measured mass–gamma-energy comparison.

Run the archive's README commands in a fresh directory. Read scores/fringe_lines.csv (omega_R, omega_a, omega_e, R), scores/recoil.csv (signed_p, abs_p_over_k), scores/tide.csv (individual probe changes, delta_T and Qg), and scores/closing_ledger.csv for the table values. The whole protocol, seeds, raw records, forward and reader code, symbolic proof, post-score audits, environment and hashes accompany them.

**Next distinct comparison, G41.** Build a finite autonomous emitter–absorber interaction in which both the Ramsey fringe and the exchange resonance follow from the same evolving amplitudes. Calibrate the reference clock and material on A. Inject held-out B packets with a characterized finite pump. Measure detuning, transfer probability and conditional mechanical recoil on the same records, including the pump's residual phase, momentum and energy. Compare against a rule that fits isolated A spectroscopy and stores a compensating phase in the pump. Determine whether the shared action follows from a connected exchange or has been built into its translation generator. Carry forward the independent store-location control for a later gravity comparison.
