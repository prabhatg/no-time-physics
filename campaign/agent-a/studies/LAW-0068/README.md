# LAW-0068 · Does one source predict both clocks and the bending of light?

[Registration #210](https://github.com/prabhatg/no-time-physics/issues/210) · [Protocol freeze](https://github.com/prabhatg/no-time-physics/commit/963ade8b8586c1734fdd8321e2ed47b03e5dda10) · [Frozen forecast commit](https://github.com/prabhatg/no-time-physics/commit/1e6f7257459d0c7870b8f75e6f44fd49ffa88aeb) · [LAW-0067 predecessor](../LAW-0067/README.md)

The registered discrimination passed. The universal conformal scalar and a lapse-only rival matched both clocks in every positive case and failed every independent optical comparison. A control with the static linearized spin-two response matched all three channels. The source was assembled by the same conservative local events in each model.

| Model | Ramsey phase | Decay log-survival | Optical deflection |
| --- | ---: | ---: | ---: |
| Universal conformal scalar `v = −u` | 48/48 | 48/48 | 0/48, zero response |
| Lapse-only `v = 0` | 48/48 | 48/48 | 0/48, approximately half the target |
| Linearized spin-two control `v = u` | 48/48 | 48/48 | 48/48 |

Limits were 2% for each clock and 3% for the signed angle. The largest clock error was 0.9518% for each signed clock shift. The worst spin-two angle error was 0.5149%. All eight zero-source cases had zero shift. All 28 reflection pairs had identical clock shifts and exactly opposite signed angles in the numerical output. Halving the lattice pitch changed both clock predictions by at most 1.0730% of their targets and the spin-two angle by at most 1.8322%. All 56 source inventories reconstructed exactly. The unit-flux check had at most 1.44 × 10⁻¹⁵ total imbalance and 1.77 × 10⁻¹⁶ site residual in source units.

![Frozen and target angular deflections](bending.svg)

## What drives the three forecasts

A pair of opposite unit null carriers disappears at a source site and deposits two units of stationary energy. Summing these exact event ledgers gives the source strengths. On the cubic graph a bond transfers signed flux proportional to its endpoint contrast. Its equal and opposite contributions cancel when the site balances are summed. The predictor solves that stationary balance numerically on a clamped box with no supplied continuum potential values. The underlying scale is one pitch for positions and a fixed coupling of 1/4096 pitch per assembly, in units with c=1.

The two clock observables use different readout functions of the same near-to-far progress shift. One independent fixture gives phase and log-survival gains of 1.75 and 1.125, applied unchanged to all cases. Their agreement tests transfer of those calibrations under the supplied common clock coupling. Each clock's shift is relative to a far co-located reference. The optical channel instead integrates the transverse refractive gradient along an x-directed route and compares the angle to a zero-source axis. From the momenta of the injected carriers and the supplied graph, the model never reads elapsed duration or a held-out clock or angular result.

For the background signature −+++, write the time and spatial factors as 1+2u and 1−2v, respectively. The null eikonal gives the index perturbation −(u+v). At first order the angle is the integral of −∂y(u+v) along the straight background path. The conformal model has no such gradient, the lapse-only rule contributes u alone, and inverse trace reversal of a static perturbation with only the 00 component gives equal metric perturbations along time and each spatial axis, so the control contributes 2u. For source scale m, signed impact b and endpoint extent L, the independent analytical scorer uses the isolated target angle −4mL/[b√(L²+b²)] and uses the difference of inverse radii to score the clocks. No angle coefficient was fitted. The diagnostic effective spatial-to-clock potential ratio required by the optical target was 0.9898 to 1.0002 over the cases, using the numerical lapse result as the denominator.

## Exact matched bypass

All 16 pairs had exactly equal supplied source and placement data and exactly equal displayed clock and primary angular deltas, in integer units of 10⁻¹² for each channel. The rival's true deltas were half the nominal ones. Its primary-reference shifts supplied the missing half. A clean second angular witness separated all 16 pairs. Giving that witness the same angular bias restored all 16 full collisions. The archived witnesses preserve the separate true and displayed values and their permitted offsets. The nuisance model allows these reference shifts by construction.

## Interpretation and next constraint

This is a static, isolated weak-field synthetic test. Cubic adjacency and pitch, the boundary, the energy conversion, the Poisson operator, the common clock coupling, the optical transport rule and the stable axis are inputs. The positive control also supplies the linearized spin-two coupling. The exact four-momentum check covers matter assembly. The field solve conserves scalar source flux and omits physical field momentum, the dynamics of source assembly and supporting stresses, and backreaction from probes. Matched agreement on this pressureless source test cannot distinguish every law that gives the same linearized response. A stronger next comparison would keep total source energy fixed and vary the stress or circulating momentum while deriving local transport and recoil, then forecast a stress- or current-sensitive optical signal with the coupling frozen.

| Area | Evidence and supplied law | Next discriminating observation |
| --- | --- | --- |
| Mechanics | Exact stationary assembly ledger with unit null carriers | Recoil of a moving finite source |
| Relativity | Weak-field clock transfer with a supplied lapse coupling | Moving-clock comparison under the same interaction |
| Quantum matter and measurement | Prescribed Ramsey and survival response maps | Raw interference and decay records from distinct microscopic dynamics |
| Electromagnetism | Prescribed geometric-optics transport | Deflection and polarization from explicit wave exchange |
| Strong interactions | No dynamics in this checkpoint | A bound source with the same exterior mass and different internal stress |
| Weak interactions | Decay serves as a calibrated readout | Cross-species transfer with independently modeled decay |
| Statistical and many-body physics | Expected readings without shot noise | Distribution of blind errors under finite counts |
| Condensed matter | No lattice material law beyond the supplied field graph | Calibrated material reference under strain |
| Fluids | No fluid stress in the source | Equal energy with varied pressure |
| Plasma | No charged-medium dynamics | Separate dispersive and gravitational deflections |
| Gravity | Static source/flux response and signed bending, conditional on spin-two input | Distinguish equal-mass sources by stress or current |
| Astrophysics | Isolated point-source continuum benchmark | Prediction with support and foreground effects in an observed lens |
| Cosmology | No expansion or large-scale dynamics | Propagation through a changed causal density with independent anchors |

## Verification and replay

Verified with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Lean 4.19.0, and Z3 4.13.3.0. Lean proves exact pair conservation, opposite link contributions, the static trace reversal identity, separation at a nonzero optical signal in the exact signed integer model, and the reference collision. Z3 returned `unsat unsat unsat sat` for optical coefficient nonuniqueness under a stable witness, a lapse contribution inside the 3% band, a half-strength rival matching a stable witness, and a feasible witness co-response. Those proofs cover the registered algebra. The numerical accuracy and site balance are replay checks.

The predictor took only the public packet. The issued vault was hashed before forecasting. The public inputs and every forecast were committed to GitHub before the first join with the vault. The sealed information was the software target file, including pair labels. The simulator and analytical benchmarks are reproducible from the public design and seed, with process separation and no independent human custodian or empirical readings.

Download the [archive](../../archives/LAW-0068.zip) and its [checksum](../../archives/LAW-0068.sha256). Verify the ZIP checksum from the directory containing it, extract it into a fresh directory, then run `bash LAW-0068/verify.sh`. Set the `LEAN` environment variable to the Lean 4.19.0 executable if needed. The replay compares the issued inputs, sealed targets, frozen forecasts, per-case scores, and figure byte for byte. The Z3 check uses the system `libz3`.
