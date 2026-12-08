# G171 supplement · A finite kinetic detector can carry energy with zero mean impulse

On a 64-site ring the measured kinetic-energy mode retained **0.20633 ± 0.00291** of its initial amplitude. A continuum diffusion coefficient calibrated on the momentum mode of a 16-site ring predicted **0.20780**, without fitting the large ring or energy data. Across sizes 16, 32 and 64 the momentum relaxation exponent was **1.9889 ± 0.0066** in sweeps of random triplet collisions. Uncertainties here are Monte Carlo standard errors. [Transfer data](transfer.csv) · [Lattice, continuum and measured readings](modes.csv)

The microscopic rule rotates three adjacent momenta while conserving their sum and kinetic energy at every collision. Uniform angular averaging maps the expected local momentum and kinetic energy to the corresponding triplet means. This gives an independently computable one-point evolution for both fields even though individual collisions are nonlinear in the energy variables. The exact dynamics give a long-wavelength coefficient of 2 site²/sweep. The short-ring momentum calibration estimated 1.9640. The held energy comparison used a different spatial harmonic, ring size and observable. This transfer does not require the particles' momenta or their squared values to be statistically independent.

![Collected Fourier relaxation and detector response](figure.svg)

## What does the detector register?

Two additional momentum-bearing cells interact locally with one site of a 16-site ring. A control with no detector coupling uses identical proposal draws. A ring launch gives the source site either +2 or −2 momentum units and two energy units. The detector observables are the sum of its two momenta and the sum of their kinetic energies.

| Preparation after 256 proposals | Mean detector momentum | Mean detector energy | Mean ring energy |
|---|---:|---:|---:|
| Positive input | +0.21057 ± 0.00955 | 0.21041 ± 0.00315 | 1.78959 ± 0.00315 |
| Negative input | −0.21057 ± 0.00955 | 0.21041 ± 0.00315 | 1.78959 ± 0.00315 |
| Equal mixture of signs | 0, paired sign average | 0.21041 ± 0.00315 | 1.78959 ± 0.00315 |
| Positive input, detector disconnected | 0 | 0 | 2 |
| Opposite impulses initially in the detector | +0.00524 ± 0.00816 | 0.14546 ± 0.00201 | 0.85454 ± 0.00201 |

The active detector removed 10.52% of the launched ring energy in the positive case. The sign-balanced source gave exactly zero ensemble mean impulse by symmetry and still deposited energy. Reversing the preparation to load one energy unit into the detector left 85.45% on the ring at the final reading. Treating this reader as an irreversible energy sink would lose that return current. The moment equations predict the ensemble fields including the finite detector and its feedback. A free-ring prediction alone cannot account for them. [Sensor and ring inventories](sensor.csv)

All 130 registered simulation, conservation and transfer checks passed. The system contains fixed kinetic sites with assigned geometry and uniform collision proposals. The count-to-sweep conversion and the chosen final readouts are external. No streaming, pressure, sound modes, viscous coefficient, explicit memory latch or observer-independent clock is derived. The reader changes the system through local exchange. The apparatus in the main experiment is a different physical model. [Checks](checks.csv) · [Research benchmark for local three-particle collisions](https://arxiv.org/abs/1510.02264)
