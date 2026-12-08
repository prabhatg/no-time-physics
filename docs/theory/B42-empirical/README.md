# Does a caesium recoil calibration transfer to rubidium and a trapped electron?

The inverse fine-structure constant inferred from a caesium-133 recoil interferometer predicts one dimensionless reading for both held instruments, **137.035999046(27)**. The rubidium recoil result lies 5.49 combined standard uncertainties higher. The trapped-electron result, after the authors' 2023 Standard Model conversion, lies 3.89 higher. Both comparisons use the published uncertainties and assume zero cross covariance. The discrepancy between the recoil instruments persists in the raw ratio of recoil to inertial mass, before converting to a fine-structure constant. [Caesium measurement](https://doi.org/10.1126/science.aap7706) · [Rubidium measurement](https://doi.org/10.1038/s41586-020-2964-7) · [Electron measurement](https://doi.org/10.1103/PhysRevLett.130.071801)

![Three inverse fine-structure determinations with their individual one-standard-uncertainty bars relative to the fixed caesium central value.](figure.svg)

| Held instrument | Reported 1/α | Shift from Cs in parts per billion | Signed residual in combined standard uncertainties | Smallest possible magnitude over all correlations |
|---|---:|---:|---:|---:|
| Rubidium-87 matter-wave recoil | 137.035999206(11) | +1.168 | +5.488 | 4.211 |
| Trapped-electron magnetic moment with the authors' Standard Model inversion | 137.035999166(15) | +0.876 | +3.885 | 2.857 |

Parentheses mark one standard uncertainty in the last digits. The figure shows each determination's uncertainty around its own central value. The table uses the uncertainties of both determinations. For the quoted errors, the largest possible standard deviation of a difference is their sum. Even that conservative choice leaves the two recoil determinations over four standard uncertainties apart. The 2022 CODATA adjustment dealt with inconsistent inputs by expanding the relevant uncertainties by 2.5. Our pairwise scores use the original authors' uncertainties and their historical values. [CODATA discussion, sections VI and XV](https://doi.org/10.1103/RevModPhys.97.025002)

## Direct mass and phase test

A photon of wave number k transfers momentum ℏk. Nonrelativistic kinetic energy gives a recoil angular frequency ωᵣ=ℏk²/(2m). The experiments infer h/m from a laser-frequency and matter-wave phase comparison, where h=2πℏ. The Rydberg relation α²=(2R∞/c)(m_atom/m_e)(h/m_atom) then gives an inferred electromagnetic coupling. A cleaner comparison between two atoms cancels the Rydberg constant, electron mass and light speed. For universal h, the predicted rubidium recoil coefficient is

```text
(h/m_Rb)_pred = (h/m_Cs)_measured × m_Cs/m_Rb.
```

The Cs input is 3.0023694721(12) × 10⁻⁹ m²/s. The prior atomic-mass evaluation gives Cs 132.9054519610(86) and Rb 86.9091805312(65) in atomic mass units, with mass correlation 0.1004. Propagating their covariance and treating recoil and mass inputs as independent yields **(4.59135926958 ± 0.00000000189) × 10⁻⁹ m²/s**. The independently reported Rb result is **4.59135925890(65) × 10⁻⁹ m²/s**. Its fractional departure is −2.326 ppb, or −5.355 combined standard uncertainties. This is a second expression of the recoil discrepancy using the same atomic experiments. Treating those two scores as two independent discoveries would double-count the data. [Cs recoil value, main text](https://arxiv.org/pdf/1812.04130) · [Mass inputs, Tables XIII–XIV](https://doi.org/10.1103/RevModPhys.93.025010) · [Rb recoil input D3, Table XXV](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf)

The electron datum begins with a measurement of g/2=1.00115965218059(13) on one confined electron. Fan and colleagues inverted their QED and Standard Model calculation to infer α. That conversion requires a radiative correction calculation which the project simulations do not supply. [Measurement, Eq. 8](https://doi.org/10.1103/PhysRevLett.130.071801)

## Consequence for the event model

A two-level phase law specified in slot units can reproduce calibrated quadratures without estimating h, a mass ratio, or a laboratory recoil frequency. The dimensionless combination (h/m_Rb)m_Rb / [(h/m_Cs)m_Cs] is a separate physical requirement for material-independent phase per action. Precision requires a finite laser and clock reference, measured wavevectors, recoil momenta, independent inertial masses and an uncertainty model. The project supplies neither a microscopic derivation of those records nor an independent prediction of the species discrepancy. The measurements do not localize its cause among modelling, systematics or additional physics. Elapsed proper time, SI distance and a common event-derived action law remain open. The electron comparison adds a distinct electromagnetic observable when an explicit radiative model is available.

The [two-nucleon binding control](nuclear/README.md) carries the same caesium recoil into the independent mass scale used for a neutron–proton scattering-to-binding comparison.

## Reproduce the retrospective comparison

This supplement adds no numbered experiment. The earlier literature had already identified the recoil discrepancy when the cases were selected. A frozen protocol defines the scores. A second commit stores the numerical targets predicted from Cs and the mass inputs before this analysis retrieved the held publications. The calibration and target files transcribe numerical inputs and provenance. No individual atomic shot records were used.

Run `python3 forecast.py`, `python3 score.py` and `python3 figure.py` from this directory. The numerical calculation uses Python's standard-library decimal arithmetic. The figure uses Matplotlib. The [exact inputs](calibration.json), [frozen predictions](predictions.json), [held data](targets.csv), [per-target scores](scores.csv), [registered protocol](protocol.md) and [scoped Git history](history.bundle) accompany this report. Clone the bundle to inspect the sequence or run `bash replay.sh` for a fresh calculation and integrity check. [Open tests across the physics program](next-measurements.md)
