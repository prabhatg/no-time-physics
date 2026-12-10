# One binding record predicts three observables in a moving pair

A tag that changes the mutual attraction of two particles accumulated phase faster when the bound pair carried current. At current +0.4 Ja/ℏ the increase over the stationary beat was 2.115% for the weaker binding and 2.313% for the stronger binding. From the probability of finding both particles on the same site at rest, we predicted those changes, the energy supplied by a sudden switch, and the separation measured from site occupations. Each prediction assumes a specified hopping law and the known prepared momentum. Each of the two samples supplied one rest calibration.

| Readout at +0.4 Ja/ℏ | Weaker binding | Stronger binding |
|---|---:|---:|
| Rest same-site probability | 0.600000 | 0.832050 |
| Moving same-site probability | 0.612687 | 0.851298 |
| Moving/rest phase forecast | 1.021145 | 1.023132 |
| Moving/rest phase from fringe | 1.021145 | 1.023132 |
| Uniform-tag rival, moving/rest | 1.000000 | 1.000000 |
| Work to switch off attraction, in J | 1.838061 | 5.107786 |
| RMS separation, in lattice sites | 0.912121 | 0.435813 |

Here J denotes one hopping energy, a one lattice spacing and ℏ the prescribed conversion between energy and angular frequency. The table uses separations −64…64 and a tag splitting parameter of 0.02 J. Work is positive when the switch supplies energy. All 32 combinations of binding, momentum, tag strength and separation cutoff passed their [prospective gates](https://github.com/prabhatg/no-time-physics/issues/80).

![Phase, work and separation across three currents](transfer.svg)

## Local dynamics and prediction

One particle can hop to either adjacent site. Only a coincidence changes the interaction energy. Total quasimomentum K is a preparation label. In that sector, relative separation r has hopping matrix element −2J cos(K/2) and local energy −u at r=0. The bound-state energy for J=1 is E=−√(u²+16 cos²(K/2)). Its derivative with respect to −u gives the probability q=u/|E| of occupying r=0. At rest q₀ fixes u/J. This band and its localized pair are established results. The project test transfers a rest observation to three readouts and challenges the microscopic clock coupling. [Valiente and Petrosyan, 2008](https://doi.org/10.1088/0953-4075/41/16/161002)

- **Clock.** An internal tag increases or decreases the attraction by δ/2. To first order, its beat angular frequency is δq/ℏ. The executor diagonalizes the local finite matrices, evolves both tag states from the same undriven preparation, and reads both quadratures of their overlap. It measures the moving and rest advances separately. Supplying a common uniform splitting δq₀ instead reproduces the rest beat in the weak-tag limit and yields a moving/rest ratio of one.
- **Work.** A separate copy undergoes an instantaneous removal of the contact term. The state is continuous across the switch. A kinetic-energy expectation after the switch and a measured initial eigenenergy yield W. The forecast is uq. This is mechanical work from an external control. A calorimeter and relaxation to a bath would require additional dynamics.
- **Separation.** Away from r=0 the amplitude is proportional to exp(−κ|r|). Normalizing this state gives q=tanh κ and RMS separation a√[(1−q²)/(2q²)]. The numerical readout instead sums r² times the site-pair probability. This tests the spatial distribution in independently read lattice sites. The lattice spacing itself is prescribed.
- **Transport.** The current is read from adjacent-site coherences and the prepared K. Both samples reach the same signed current to the frozen tolerance using different K. These are extended total-momentum preparations. A localized clock following a path to reunion remains a separate test.

The strongest model distinction is the location of the tag coupling. A uniform energy change leaves the undriven work and separation results intact and eliminates the entire phase increase. If a real tag responds partly to binding and partly to a uniform offset, a rest beat alone cannot separate these effects. In the weak-tag limit, the moving/rest shift is the pure-contact shift times the contact fraction of the rest beat. Independent spectroscopy of that fraction would make a held comparison meaningful.

## Controls, limitations and next transfer

The largest absolute discrepancy from the rest-only forecast was 5.62×10⁻⁷ for moving/rest phase, 9.42×10⁻¹⁴ J for switch work and 1.26×10⁻¹⁴ sites for separation. The minimum coherence magnitude across all 2,624 fringe samples was 0.9999868. Reversing the current gave the same phase ratio in both directions. The weaker and stronger clock ratios differed by +0.0019870 for the table settings, within the preregistered ±0.0002 tolerance. Full traces include both tag models and both cutoff checks. The repeated widths and tag gaps are deterministic sensitivity checks on the same model.

Unlike the free phase clocks of [issue 77](https://github.com/prabhatg/no-time-physics/issues/77), these binding tags sped up in motion. The clocks and transport models differ, so the magnitudes cannot be compared as readings on a common physical path. Taken together, the two simulations expose the missing physical condition: a theory must specify which part of the local energy a clock transition senses and demonstrate transfer between actual instruments. The Hamiltonian here evolves in prescribed continuous time. It offers no derivation of elapsed time or universal redshift.

**Wider physics program.** This work directly tests quantum matter, mechanical transport, energy accounting and spatial correlations. Optical preparation and spectroscopy could interrogate the same quantities, but the simulation idealizes those controls. A many-pair thermal state would require pair correlations beyond this two-body pure preparation. Nuclear binding, weak-decay lifetimes, gravitational clock transport, and astronomical or cosmological propagation require their own interaction laws and observations. In particular a lattice contact potential is insufficient to predict a nuclear transition, and this setup supplies no gravitational or expansion observable. A next discriminating experiment is to measure a contact-sensitive and a spatially uniform transition on one localized moving packet, calibrate each at rest, then independently read pair size and switch work on matched copies.

## Replay and formal scope

The immutable design is in protocol.md. run.py uses one-body tridiagonal diagonalization in the exact two-particle relative coordinate and spectral evolution for the tags. result.json retains all 32 arms and four signed contrasts. fringes.csv.gz contains both complex quadratures for every tag model and sample. separations.csv.gz contains all 1,680 relative-site occupation records. There are no noise draws, timing fits, hidden calibration samples or physical laboratory observations.

In a clean copy with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Lean 4.14.0 and Z3 4.13.3:

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python run.py
python figure.py
lean Binding.lean
python check_smt.py
sha256sum -c SHA256SUMS
```

Lean checks the integer difference-of-squares reduction after clearing denominators. Z3 checks the corresponding real secant identity assuming the two squared dispersions. Neither formal result proves the dispersion, physical readout, or numerical simulation. replay.log records the fresh-directory check. Binary compression and eigensolver rounding can depend on platform; apply the prospective physical tolerances across implementations.
