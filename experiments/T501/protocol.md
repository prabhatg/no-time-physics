# T501 · A trapped emitter selects the phase of a separately trapped absorber clock

Prepare separate cold emitting and absorbing oscillator sites with unequal trap spacings. Match their emitted and absorbed transition lines using a calibrated finite-width filter. After absorption a local Ramsey clock acquires a phase proportional to the absorber phonon number. Read its + port conditional on an accepted event. The rival carries the correct total line transmission but uses the unconditional absorber phonon distribution to predict the clock. This is a frequency-resolved sequential exchange in weak excitation.

The preceding G563 rival missed 7/8 at 0.01, with peak absolute error 0.558876. Send that line into a separately trapped absorber so emission and absorption each carry recoil.

## Registered measurement

At zero temperature a single recoil kick with known sign calibrates η through P(no phonon)=exp(−η²); one calibration at η=0.5 gives exp(−0.25). The oscillator gap sets one unit of angular frequency, the material transition is zero-detuned in the absence of recoil, and independent calibration fixes analyzer linewidth, pulse phase and absorber dispersive phase per phonon.

[Registered cases and calibration](inputs.json) · [Numeric forecasts of both rules](forecasts.json)

Case 0 is the null or symmetric setting. Cases 1–7 intervene on the prepared apparatus. All eight are scored. Unit is probability or a signed difference of probabilities. Each profile and setting issues 4,096 shots. Every 37th launch misses return. Other multiples of 53 exhaust their memory record. Remaining launches implement equally spaced Born-probability strata. Masks are deterministic controls. The returned denominator includes every returned event. Matched profile pairs use separate issued ledgers. The signed error is forecast minus observed. A rule fails if any absolute residual exceeds 0.01. Independent candidate/benchmark differences exceeding 0.0001 trigger a numerical exception in the interpretation.

## Supplied physics and independent calculation

Forecast: a thermal characteristic function is expanded as the difference of two independent Poisson counts with means η²(n̄+1) and η²n̄. This yields signed sideband weights with phase exp(−ilωt). Benchmark: construct the oscillator displacement exp[iη(a+a†)] in finite Fock bases and sum explicit transitions from a normalized thermal state. T502 also integrates the coherent timer projection numerically at two quadrature resolutions. The models share the same two-level recoil operator, preparations, and detector conventions.

An effective bound two-level transition coupled to radiation through D(iη) times the transition operator, a one-dimensional harmonic recoil mode, supplied gap, recoil parameter, external pulse timing, weak excitation, ideal selection rules and specified spectral response. ℏ=1. In the two-site case the linewidth and the local dispersive clock coupling are supplied; no microscopic nuclear matrix element, isotope-specific lifetime, mode generation or absolute distance is predicted. This is a conditional model of recoilless/resolved-sideband spectroscopy applicable to bound transitions, including engineered atomic analogues. It supplies neither a weak decay rate nor a derivation of gravity.

The independent evaluator shares the physical fixture specification and takes a separate computational path. The binary outcome probability is a simulated ensemble reading. No laboratory or astrophysical measurements are fitted here. Primary methodological background: [https://doi.org/10.1103/PhysRevA.36.428](https://doi.org/10.1103/PhysRevA.36.428).

The branch starts from the B177 synthesis at 446248f1a0d7d2382d90254b918afbcad3da3107. The B137 comparisons continue to have independently recalculated measurements and outstanding original archives.
