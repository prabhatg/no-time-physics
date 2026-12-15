# LAW-0172 · Can the same causal links carry matter and horizon entropy?

**UNRESOLVED overall.** A common causal order supports a clock, a spatial estimator and a scalar retarded propagator. We can compute modular energy steps from that propagator after choosing a quantum state. The tested one-field construction fails to supply the gravitational entropy coefficient. Conservation and quantum dynamics alone do not force the ratio of two. Neither time nor distance has been established as emergent. The manuscript remains on hold.

## Strongest result

**VERIFIED within the stated model.** Use the same massless scalar link matrix for propagation and the Sorkin–Johnston Gaussian state. Restrict the field to endpoints of B horizon molecules in an N-event order. Even when different molecules use overlapping, noncommuting operators, a nondegenerate principal subsystem has entropy in nats bounded by

$$
S_{\rm modes}\le B\,[1+\ln(\sqrt{N-1}/2)] .
$$

**REFUTED at the benchmark scale.** For the flat Hubble-diameter benchmark at the LAW-0171 pivot, a conservative ceiling is **24.934 nats per molecule** out to twice the mean population. Matching Einstein gravity under the planar density assumption requires **36.276**. This bound uses the integer link commutator and a covariance determinant. It does not use the fitted scaling exponent of a clock. Central variables, other states, field species and the size of the outer region matter. [Proof and finite-order test](field.md).

**CONDITIONAL positive result.** A displacement of a thermal canonical mode realizes the exact fluctuation identity. The quantum gap comes from its symplectic eigenvalue. In a sample of 72 small orders one collective mode passed the .41045-nat screen even though no isolated pair did. Its whole subsystem still fell short on entropy. A low gap and enough total entropy are independent tests.

![Clock scatter and spatial ruler performance](order.svg)

## The tests together

| Question | Result |
|---|---|
| [Does horizon entropy obey the fluctuation theorem?](horizon.md) | **VERIFIED** for the properly reversed total path measure. **REFUTED** for generic horizon heat alone. The Gibbs swap is a counterexample. A Gaussian total entropy increment has variance twice its mean. |
| [How small must the microscopic step be?](entropy/README.md) | **CONDITIONAL** Independent reversible Poisson jumps require at most .410452 nats for a 1.4% deviation. A fixed-attempt quantum swap can meet the ratio exactly at larger step. A supplied minimal Gibbs register gives .26489 nats but fails the snapshot test. |
| [What can the CMB test?](horizon.log) | **CONDITIONAL** The consistency ratio $r/(-8n_t)$ becomes .961797 for a bit and .910239 for a trit. At the rematched pivot, 3σ separation with r exact requires tilt errors below 6.35e−6 or 1.49e−5 respectively. Running cannot be ignored. |
| [Clock and ruler](distance.md) | **VERIFIED numerical** 1,728 diamonds through age 40 and 288 ruler trials. Clock exponent .311 ± .061 over all ages. Neither KPZ scaling nor a photon transfer is established. Thick averaged distance at T=16,d=5 gives 5.75% RMS and no missing readings. At T=12,d=7 it misses four of 48. |
| [Can a longest chain carry quantum matter?](matter/README.md) | **REFUTED** as a sufficient rule for the tested interference. A shorter path changes the answer at fixed longest paths. **VERIFIED** scalar Klein–Gordon limit in ensemble mean. A derivative-weighted hop gives the Dirac mean with displacement and spin structure supplied. |
| [Do entropy statistics predict radiation?](current.md) | **CONDITIONAL** For a renewal collision clock with specified independent marks and independent residual flights, the third long-time entropy cumulant fixes the leading soft power. Even three matched cumulants fail to determine finite-frequency radiation. |
| [Can one stress kernel fix both signals?](kinetic/README.md) | **VERIFIED** A linear equilibrium response gives the finite-pulse work identity. Two conserving collision laws agree on all homogeneous shear data and differ in tidal and null projections. [Thermal plasma emission](thermal/README.md) may compete with isolated decays. |

## Thirteen areas and break tests

| Area | Status and mechanism | Discriminating observation or failure |
|---|---|---|
| Time and clocks | **CONDITIONAL** Longest-chain height between labelled tips | Independent clocks at multiple durations reject the predicted covariance after common drive subtraction |
| Mechanics and relativity | **VERIFIED** Geometric distance from paired anchor averages in finite samples | Increase the available boost range at fixed d and count missing anchors and triangle violations |
| Quantum matter and measurement | **CONDITIONAL** Scalar sum and decorated spinor numerator | Change a short path at fixed height, reverse prepared momentum and read interference and spin |
| Electromagnetism and optics | **CONDITIONAL** 17.845 MHz mode conversion follows TT power and transverse field squared | Vary phase-matched field length and compare two surveyed baselines |
| Strong and nuclear | **UNRESOLVED** No derivation of nuclear mass or confinement | Isotope-dependent acceleration beyond the common stress coupling would break the minimal model |
| Weak interaction | **CONDITIONAL** Higgs primaries and electroweak kicks | Full gauge shower contradicts the retained-direction or first-split approximation |
| Statistical and many-body | **VERIFIED** Full-path reversal, finite-event and renewal distinctions | Record signed heat including zeros, compare fixed attempt and fixed elapsed windows and third cumulants |
| Condensed matter | **CONDITIONAL** Current radio components give zero direct single-quanta keV xenon events | A calibrated deposition above the incident energy would require another channel |
| Fluids | **VERIFIED in linear equilibrium** Unit-duration stochastic work gives 2, cold start .914 | Prepared shear pulse violates the predicted initial-state dependence |
| Plasma | **CONDITIONAL** Right-lepton closure gives thermal to isolated ratio 1.935 at 17.845 MHz | Determine finite-wavevector stress response and test the predicted crossing near 12 MHz |
| Gravity | **REFUTED in scope** Scalar endpoint entropy fails to normalize G | Compute induced curvature response and horizon entropy with one regulator and state |
| Astrophysics | **UNRESOLVED** Timelike height fluctuations do not specify blazar wavefronts | Derive and test multi-energy phase correlations at fixed line of sight |
| Cosmology | **CONDITIONAL** One-jump multiplier modifies scalar power at fixed tensor state | Joint primordial tilt, running and r inconsistent with predicted multiplier |

**CONDITIONAL observer discipline.** A completed interval can be scored retrospectively. Path choice using a future endpoint cannot guide a local launch by itself. An orientation, preparation, density and outer cell enter the generator. Atom phase needs a laser and a specified pulse sequence. A true B232 test needs conditional balance for each clock using its own local state. A T619 comparison uses independent drives, retains silence, resets and failures, and never matches final readings. An imposed stopping length shared between the two legs is a labelled rival. The displacement, clock contacts and thermal preparations consume resources. No new laboratory observation was made.

**UNRESOLVED next step.** [Agent B handoff and LAW-0173](review.md). Require one regulated matter theory to predict the entropy of a horizon and the induced gravitational response without independently selecting a species factor or area constant.

## Replay

**VERIFIED procedure.** Linux x86-64, CPython 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 Std, g++ C++17 with OpenMP, Bash and coreutils. In the archives directory run sha256sum -c LAW-0172.sha256, unzip LAW-0172.zip in an empty directory and run bash LAW-0172/replay.sh. Allow several minutes for full regeneration. The script verifies the [manifest](MANIFEST.sha256) and all design hashes, compiles [Lean](Transport.lean), repeats the Z3 and numerical checks and compares every retained sample and the chart in a temporary copy. [Archive](../../archives/LAW-0172.zip) · [Digest](../../archives/LAW-0172.sha256) · [Clean replay](../../archives/LAW-0172-clean.log) · [Audit and limitations](review.md).
