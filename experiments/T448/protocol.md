# T448 · Flavor-tag reciprocity under a complex mixing phase

Run both e→mu and mu→e in vacuum at a programmed complex phase. Score their signed difference. The rival uses the real mixing matrix with delta=0, consistent with the calibrated electron-disappearance fringe. Unlike two flavors, ordinary flavor tags may distinguish source/detector exchange.

T447 found a 0.372411 probability error when a Ramsey reference used only the initial electric-flux record. Ordinary tags avoid that controlled ancilla. B149 forbids seeing reciprocity violation with two real flavor amplitudes. Open a third channel and flip the intrinsic phase or material order to test that boundary.

## Registered measurement

Prescribe illustrative mixing angles (0.62,0.31,0.79 radians) and measure two vacuum line spacings 0.48 and 1.39 rad/exposure relative to the lightest channel. The electron-disappearance calibration is exactly insensitive to the complex phase. One known electron forward-scattering shift at unit density fixes the material coefficient to 0.94.

[Registered cases and calibration](inputs.json) · [Numeric forecasts of both rules](forecasts.json)

Case 0 is the null or symmetric setting. Cases 1–7 intervene on the prepared apparatus. All eight are scored. Unit is probability or a signed difference of probabilities. Each profile and setting issues 4,096 shots. Every 37th launch misses return. Other multiples of 53 exhaust their memory record. Remaining launches implement equally spaced Born-probability strata. Masks are deterministic controls. The returned denominator includes every returned event. Matched profile pairs use separate issued ledgers. The signed error is forecast minus observed. A rule fails if any absolute residual exceeds 0.01. Independent candidate/benchmark differences exceeding 0.0001 trigger a numerical exception in the interpretation.

## Supplied physics and independent calculation

The forecast composes spectral propagators and density-matrix channels. The independent benchmark constructs the three mixing rotations as separate factors, exponentiates each complex Hamiltonian by scaling and squaring, and propagates explicit Kraus branches as state vectors. No spatial or temporal integration mesh is used.

Three orthogonal flavor and mass eigenstates, a synthetic unitary PMNS-form mixing matrix, line spacings, adjustable complex phase, external propagation exposures, ideal flavor preparation and charged-current-style tags. Synthetic inputs intentionally enhance resolved phase effects. In real neutrinos the intrinsic phase is a fixed parameter; conjugating it on demand is an analogue device. Matter density and layer order are prescribed, with ℏ=c=1. No independently calibrated distance, flight-time law, gravitational coupling, Standard Model production rates or measured parameters enter.

The independent evaluator shares the physical fixture specification and takes a separate computational path. The binary outcome probability is a simulated ensemble reading. No laboratory or astrophysical measurements are fitted here. Primary methodological background: [https://arxiv.org/abs/hep-ph/0105029](https://arxiv.org/abs/hep-ph/0105029).

The branch starts from the B157 synthesis at bcdad4e590e5d32a3582a92b4ef27e34a631b3cd. The B137 comparisons continue to have independently recalculated measurements and outstanding original archives.
