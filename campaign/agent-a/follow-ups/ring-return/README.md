# Two internal clocks at a local return

A localized two-particle bound state carried a contact-sensitive clock and a spatially uniform reference around a 160-site simulated ring. When the packet reappeared at home, the binding-sensitive clock had gained **2.165%** or **2.339%** relative to its onboard reference after removing the stationary calibration, depending on the binding strength. Eight moving cases passed the frozen gates. All four stationary controls remained below the arming criterion. [Prospective protocol](https://github.com/prabhatg/no-time-physics/issues/82)

| Primary launch, positive direction | Weaker binding, u = 3J | Stronger binding, u = 6J |
|---|---:|---:|
| Opposite window armed at (ℏ/J) | 151 | 156 |
| Home return crest (ℏ/J) | 395 | 398 |
| Untagged probability inside home window at return | 14.17% | 21.01% |
| Moving/rest relative beat, forecast from the preceding study | 1.021145 | 1.023132 |
| Moving/rest relative beat, local readout | 1.021649 | 1.023389 |
| Work supplied by removing attraction (J) | 1.839641 | 5.110224 |
| RMS separation at home (lattice sites) | 0.910513 | 0.434982 |

![Local detector probabilities and clock gain](return.svg)

## From a current to a return

The preceding experiment used an extended momentum eigenstate. This test superposes the allowed momenta to localize the pair at home. For each tag state, two particles can hop between adjacent sites. Their contact energy changes only at coincidence. The uniform tag has a constant splitting matched to each stationary sample. Both tags share one four-component coherent state and are read through the same seven-site home window. The incoming momentum, lattice spacing, Hamiltonian time parameter and apparatus are supplied. [Preceding calibration and band forecast](../bound-pair/README.md)

An independent set of identically prepared, untagged simulated copies supplies the endpoint. An antipodal observation arms the reader; the first qualifying subsequent home maximum gives the return. The maximum is confirmed by the next position sample. The evaluator retains inside and outside probabilities at every sample. This defines an ensemble return and conditions the clocks on a home detection. Most probability was outside the window at the primary readout. The study makes no inference about a continuously tracked pair's first winding or a projective measurement on that individual pair en route.

At launch and return the code computes the contact coherence by summing over the unread uniform tag and all relative positions within the home window; it computes the uniform coherence by tracing over the contact tag. It forms a ratio of the two phase advances and divides that ratio by a stationary copy sampled over the same recorded duration. A common rate multiplier predicts one. The interacting tag accumulates phase according to the binding it senses; the uniform phase factors out of a position projection. The finite-packet calculation retains dephasing and the momentum selection induced by the window. It uses no velocity-dependent fit. The initial contact branches are coherently dressed rather than excited by an explicit preparation pulse.

At the broader momentum width, the gains were 2.252% and 2.384%, with returns at 388 and 395. Reversing direction changed the ratio by at most 2.3×10⁻¹⁶. Both directions and widths exceeded the 1% gain threshold and lay within 0.003 of the respective narrow-band forecasts. That tolerance does not resolve the predicted difference between the binding strengths. The quench work uses the before/after energy difference on the same projected state. Any work of measurement has no entry in that switch-work difference. Separation is reconstructed from the shortest distance between the two recorded sites on the supplied lattice.

**Scope.** This transfers the binding-dependent phase prediction to an ensemble return, closing one readout gap left by the fixed-momentum calculation. It does not derive a shared physical interval. The reference is an engineered uniform transition, the contact tag deliberately senses a different term of the Hamiltonian, and the result depends on postselection. In an independent apparatus the main remaining questions are the coupling of each actual transition to binding, visibility at finite shot count, and whether a causal trigger can interrogate clocks in a single passage with a measured efficiency.

## Numerical and formal checks

The executor uses translation symmetry to diagonalize the local ring Hamiltonian in total momentum and relative separation, then reconstructs the position-space amplitudes. An independent small-ring audit propagates the same initial state directly in the two particle-site coordinates with a sparse matrix exponential. Across eight comparisons the worst state-vector discrepancy was 4.24×10⁻¹³. This audit checks transport conventions, including the ring seam. The full registered arms use the 160-site ring.

The Lean theorem checks addition of unnormalized uniform quadratures in integer units. Z3 checks that two arbitrary nonnegative branch weights sharing a unit phase retain that phase and unit visibility under conditioning on nonzero total weight. The propagation, contact phase and physical clock interpretation lie outside those formal checks.

## Replay

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Lean 4.14.0 and Z3 4.13.3. The saved checksums include every observation table. Rounding and rendered bytes can vary across versions. Compare numerical readings against the frozen tolerances across platforms.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python run.py
OPENBLAS_NUM_THREADS=1 python audit.py
python figure.py
lean Projection.lean
python check_smt.py
sha256sum -c SHA256SUMS
```

marker.csv.gz contains 6,252 untagged observations, including both quarter-ring windows as descriptive diagnostics. tags.csv.gz contains the two complex coherences and detection weight for both endpoints of every moving and duration-matched stationary comparison. separation.csv.gz preserves all 160 signed-index bins in each moving arm. scores.json and replay.log retain decisions and checks. The study is an unallocated simulation pending independent review.
