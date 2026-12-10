# LAW-0028 prospective protocol

## Registered question

Does stronger quadrupole confinement change the micromotion cancellation frequency of an 88Sr+ optical clock after the scalar polarizability scale is carried unchanged? The primary observable is `F7 - F5`, in kHz, from Lindvall et al. (2025), DOI `10.5281/zenodo.15793152`. Measurement 5 and 7 use the same published voltage-vector prefactor, while their Mathieu settings differ. All seven rows are retained.

The nearest project case is T589, which compared a driven Al+ clock against a separate clock at one RF frequency. LAW-0028 changes confinement and tests the cancellation frequency itself. It is one retrospective comparison and retains the permanent LAW-0028 ID.

## Frozen rules

The supplied equation of motion is the inhomogeneous Mathieu equation

`d2x/dtau2 + (a - 2 q cos(2 tau)) x = f`, with `tau = Omega t / 2`.

For `x = c0 + sum(c_n cos(2 n tau))`, the local recurrence is

* `a c0 - q c1 = f`
* `(a - 4)c1 - 2q c0 - q c2 = 0`
* `(a - 4n^2)c_n - q(c_(n-1)+c_(n+1)) = 0`, `n >= 2`.

The candidate carries every populated harmonic into the velocity-squared and RF-field-squared averages, uses one common allowed injection direction, and propagates the published q/a uncertainty plus the external scalar-polarizability interval. The independent-direction envelope is a sensitivity check, not the primary model. The two-harmonic truncation is frozen separately.

The rival retains only the fundamental micromotion harmonic. It predicts no confinement contrast. Its absolute scalar interval is retained as the F5 anchor.

## Predictions and controls

* Primary `F7-F5`: candidate `[-130.005, -32.757] kHz`; fundamental-only rival `0`; two-harmonic check `[-129.363, -32.715] kHz`.
* Direction sensitivity with independent directions at F5 and F7: `[-159.021, -3.630] kHz`.
* Polarity-reversal control `F3-F1`: candidate `[-0.264, 0.264] kHz`.
* Absolute anchor `F5`: candidate `[14368.277, 14479.389] kHz`; fundamental-only `[14407.178, 14489.109] kHz`.

The precomputed 99% observational half-widths, calculated only from the published statistical and thermal-systematic uncertainty columns, are respectively `40.111`, `21.292`, and `24.845 kHz`. No central target value entered the forecast.

PASS means the primary observed 99% interval overlaps the frozen common-direction band. The fundamental-only rival is rejected if that interval excludes zero. The reversal and anchor are reported without changing the primary verdict. Missing any of the seven issued rows makes the score INVALID. Because the candidate band profiles an unresolved common direction, overlap establishes compatibility, not a unique direction or a joint probability statement over the band.

## Independence, covariance, and supplied physics

The target columns 11--13 were held from the forecast. Columns 1--10 were projected into `calibration.csv`. The source file SHA-256 is frozen in `forecast.json`. A direct root extraction and an independent fit to the raw shift records will be committed separately before comparison.

Shared scalar-polarizability uncertainty is common across rows. The q/a uncertainties are row-specific as published. The scorer treats the published statistical and thermal-systematic errors as independent between rows and adds them in quadrature; no unpublished cross-row covariance is available. The common-direction band is an envelope, not a Gaussian covariance replacement.

The test imports SI hbar through the polarizability conversion, c through kinetic time dilation, the 88Sr+ mass and charge, the published trap geometry/Mathieu equation, and an externally measured clock transition and polarizability. It does not derive hbar, c, distance, elapsed time, the equation of motion, or the optical clock scale from local events. G is absent and remains undetermined. No separately calibrated spatial stage is present. The RF source work, electrode recoil, trap heat and reset ledger are not published, so this result cannot establish complete local resource accounting.

## Falsifier and scope

An observed primary 99% interval disjoint from the common-direction band falsifies the registered transfer. Inclusion of zero leaves the first-harmonic rival alive. Agreement is evidence that the imported kinetic-plus-Stark rule transfers across confinement within this apparatus; it is not evidence that time is fundamental or emergent by itself.
