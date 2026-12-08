# G188 supplement · What a uniform plasma ringdown predicts at finite wavelength

Two neutral electron fluids gave the same local electric zero-crossing time, 1.89253 reference time units. This fixed their shared plasma angular frequency near 0.83000. It predicted all six held transverse-field frequencies. The uniform measurement left the fluid compressibility undetermined. At wave number 3 the two media had density oscillation frequencies of 0.904710 and 1.224296, while their static induced-charge fractions were 0.841662 and 0.459604.

| Held reading at k=3 | Medium A | Medium B | Minimum worst-world error of any common forecast |
|---|---:|---:|---:|
| Longitudinal density angular frequency | 0.904710 | 1.224296 | 0.159793 |
| Transverse field angular frequency | 3.112700 | 3.112700 | 0 |
| Induced charge opposing a unit external charge | 0.841662 | 0.459604 | 0.191029 |

One more local calibration interrogated static screening at k=.5. Induced fractions 0.994801 and 0.968372 gave pressure-wave speeds of 0.120005 and 0.300000 in units of the vacuum light speed. These two calibrations together predicted **18 of 18** held density, transverse and screening responses to the registered .01 tolerance, with worst error 0.00001145. Each uniform-only forecast with a stipulated pressure law passed 12 of 18 and missed all three density and all three static readings on the other specimen. The score is an absolute frequency error for oscillation measurements and an absolute charge-fraction error for screening.

The oscillating charge density and transverse electric field were integrated independently from coupled field, current and matter equations. First-zero frequencies agreed with their continuum formulas within 5.1e−13. Relative field-plus-fluid energy drift remained below 8.4e−12, and Gauss-constraint drift remained below 2.5e−15. These figures describe numerical checks. The calibration was deliberately rounded in time and charge. The simulation samples deterministic Fourier modes, without experimental shot noise.

The electron charge and mass, neutral immobile ions, Maxwell and Coulomb response, time parameter, length units and linear equation of state are supplied. The common inertial scale is ωp²=n₀e²/(mε₀). In this barotropic fluid the same pressure derivative determines static screening and dynamic density stiffness. For all held k the effective kβ/ωp spans about 0.145–1.084; the upper modes would require a kinetic-model validity check for a real warm plasma. Collisionless phase mixing or Landau damping can change the measured response. The charged fluid is a collective-matter extension of the G188 electromagnetic instrument. It uses its own observed material calibration. [Comparison of conventional plasma and transverse modes, Journal of Plasma Physics](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/debey-length-and-plasma-skin-depth-two-length-scales-of-interest-in-the-creation-and-diagnosis-of-laboratory-pair-plasmas/418F3E0AA76667EAF9F677477E56BF5A)

## Replay

Run `bash replay.sh` from this directory with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The prediction runs in an isolated temporary directory with only the recorded calibration and the public test design. The first scoped commit froze the protocol and numerical programs. The second froze the calibration and every numerical forecast. The next commit preserved all held trajectories, scores and this interpretation. Transverse and longitudinal oscillation magnitudes are per unit weak initial field amplitude. The static source has unit weak charge amplitude.

[Protocol and equations](protocol.md) · [Numerical calibration](calibration.json) · [Frozen predictions](forecast.csv) · [Physical readings and checks](observations.csv) · [Field/current/density time series](traces.csv) · [All scores](scores.csv) · [Bounds for two calibrated worlds](bounds.csv) · [Figure](figure.svg)
