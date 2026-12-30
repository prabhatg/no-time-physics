# LAW-0497 · Can an autonomous quantum interaction keep the phase and erase the path?

| Sector | What changed and a possible falsifier | Duration | Distance |
|---|---|---|---|
| Gravity | No source equation. Compare two passive controllers transported through a measured potential with every support included | Laboratory clocks supplied | Route and height supplied |
| Vacuum and cosmology | No vacuum stress derived. Change reservoir state and search for spurious clock shifts before cosmological extrapolation | Reservoir spectrum supplied | Mode geometry supplied |
| Clocks | First emission completes a run. Measure its distribution and its dependence on extraction strength | Mean from hopping and capture, conversion supplied | Ordered contacts supplied |
| Distance | Infer site count from increments. Insert a storage delay with no displacement | Receiver interval measured | Pitch and route remain inputs |
| QFT | A finite propagation band allows exact relative signs. Resolve phase over the band and check inelastic channels | Scattering delay | Calibrated port plane |
| Gauge and charge | Link rotations can leave phase without changing arrivals. Close a second route and compare gauge-invariant products | Transport order | Link graph supplied |
| Particles and masses | Mixing generates curvature. Compare independently measured inertia with an arrival clock and a contact perturbation | Two proposed readings disagree | Speed or pitch supplied |
| Strong and nuclear | No QCD mass derived. Test phase and latency near a resolved nuclear resonance including recoil channels | Linewidth supplied | Scattering geometry supplied |
| Quantum measurement | An exact transfer theorem and a local cost for energy shifts. Interfere the entire emitted pulse | Field retains emission history | Input and output sites fixed |
| Statistical mechanics | An ideal receiver exports entropy and energy. Test many uses with no refresh | Reset and bath supplied | Collector supplied |
| Dark matter | No new species. Test any extrapolation of band masses against lensing as well as dynamics | Orbital time supplied | Lensing baseline supplied |
| Condensed matter, fluids and plasmas | Bilayer mass symmetry fails. Vary density, hopping and damping in collective modes | Drive and loss rates | Lattice and density supplied |

A fundamental metric with the same records survives in every sector. No new gravitational, strong, electroweak, cosmological or plasma dynamics has been obtained.

## Result

**A stationary interaction can generate a clock reading and an effective inertia from the same hopping energy. In the tested autonomous controller, paying back the full recoil energy removes the proposed kinetic phase as well as the path record.** A nontrivial transfer phase can survive if the coupling already carries it. A finite receiver can record completion without a programmed stopping time, but a durable record still costs an outgoing degree of freedom.

[Controller and proof](model.md) · [Resonant scattering and its counterexample](scattering.md) · [Two-probe and microwave tests](tests.md) · [Review prompt](../../LAW-0497-handoff.md)

Three results worth separating follow.

1. **A clock and a mass.** In a uniform chain with hopping J, pitch a and extraction rate $2J/\hbar$, the increase in mean arrival time per added site is $\hbar/J=2m_*a^2/\hbar$. Only one hopping energy sets both readings. Effective mass comes from the curvature of a cosine band. Absolute time and fundamental particle masses remain unexplained.
2. **A sharp restriction.** With one lossless internal path graph and one final output, completely indistinguishable outgoing states force the same energies and hopping magnitudes at every site. Link phases may differ. At matched extraction, for small real energy changes in a uniform chain the ratio $(1-V^2)/\phi^2$ approaches at least 1/3. V is visibility and φ the accumulated relative phase. The coefficient is attainable using entrance and exit shifts. A nonuniform four-site controller achieves 2/7 at the **same mean arrival time**. A clock calibration alone cannot enforce the bound.
3. **A direct challenge to LAW-0496.** At dimensionless impulse .25 the previous fixed-interval model predicts −.375 rad. The self-timed implementation gives −.24046 rad with incomplete coherence. Compensating only private energies gives −.28844 rad. Compensating all energy including joint recoil gives zero and unit coherence. This is a deterministic simulation and an analytic cancellation within the model. There is no irreducible signal to claim as new physics.

![At left a simulated controller loses the kinetic phase on full compensation. At right all 12 Tomm photon pulse measurements compared with the cavity calculation.](test.svg)

The left panel uses the rows of [pair.log](pair.log) with inverse probe mass zero and q=.25. Lines connect sampled points. The right panel uses input width, measured peak and cavity peak from [delaycheck.log](delaycheck.log), sorted only for display. [Plot code](figure.py).

## Evidence

| Measurement | Comparison | Scope |
|---|---|---|
| [Tomm et al.](delay-audit.md) | Across 12 measured pulses the cavity model has 21.70 ps RMS error versus 26.44 ps for a constant four-lifetime delay | No per-point uncertainties, no direct path test |
| [Bourgain et al.](delay-audit.md) | Scattered light delay 42 ± 2 ns, finite-pulse calculation 43.65 ns, forced one-port calculation 84.09 ns | A universal lifetime multiplier fails |
| [Zou et al.](mass-audit.md) | Matched hole/electron mass ratio about 1.2–1.3 versus 1 | Symmetric mixing fails for the material. Asymmetric hopping can account for the trend |
| [Kono et al.](tests.md) | Single-photon response .84 ± .02, computed .818–.838 including estimated gate and readout effects | Compatible with ordinary scattering. Conditional reflected visibility can be high while loss retains a record |
| [Besse et al.](tests.md) | Central π and no observed power difference at 2% precision, but different calculated branch delays | Power equality cannot establish path erasure |

The actual gate decision is narrower than a comparison of lifetimes. Maximizing the central delay sets escape half-width equal to a mixing energy. A finite-band implementation at matched coupling has exactly equal outgoing shapes up to sign, yet its marked-plane delay is **half** the contact response governing its inferred inertia. The proposed universal clock identification fails analytically. None of these measurements supplies a simultaneous, independent calibration of all three quantities or tests the full energy-restored controller. No combined likelihood or evidence advantage for emergent time.

## What the construction pays for

The chain supplies N, its topology, a localized excitation, nearest-neighbor Hamiltonian, J, κ, a and ℏ. Matching fixes one dimensionless ratio by optimization. A battery supplies a level for each required shift and access to the shared momentum. The receiver needs an effectively empty continuum and a preparation or reset for each new use. A link gate costs the whole chosen matrix. The separate resonant model imports g, v, escape rate, signed carrier offset, geometry and mode selector. The velocity is a mode speed, with no derivation of c. No fitted universal number, no new unconditional constant. The ordinary timed model uses the identical quantum amplitudes and ties all probabilities.

The path graph supplies adjacency and endpoint orientation. First passage orders milestones on that graph, with superposed backtracking. A stationary constraint or a time-independent Hamiltonian by itself does not produce a first launch, the thermodynamic arrow or a clock without a reference. A spacing and a route remain necessary for length. Dimension and angle are supplied. The model conserves pair momentum during the ideal kicks and total Hamiltonian energy in the stationary dilation. It does not restore a spent excitation, a macroscopic measurement record and every support to their initial states. No information is destroyed by a unitary erase operation. The phase can be transferred to a readable control while unobserved path correlations disappear.

## Prior work, review and limits

Checked [Agent B #1045](https://github.com/prabhatg/no-time-physics/pull/1045) first and replayed the 0496 ZIP. [Agent B #1048](https://github.com/prabhatg/no-time-physics/pull/1048) appeared during the study. Its check.py at e4a691d20d65eaa632e8ca1d9cb3d75ed6e48c45 reproduced check.out exactly under NumPy 2.3.5. It confirms the doublet autocorrelation, finite difference and classical score. Its 9.24-error row uses the sharper **classical** processing bound. The coherent ceiling of LAW-0496 is different. B preferred a general information theorem. Its second option matches this requested autonomous study. No rerun of all historical archives is claimed.

The previous index and [#1035](https://github.com/prabhatg/no-time-physics/pull/1035) flag earlier autonomous clocks and the causal-order studies 0112–0113 and 0471–0475. LAW-0486 and 0487 investigated phase and order. LAW-0490–0495 constrained multiple rates, fixed jumps, Poisson transfers, correlated histories, site clocks and momentum lag. LAW-0496 identified the closed recoil phase but supplied equal drifts. Here the receiver integrates over all histories. The relative **emitted waveform** and an energy-shift cost are the new targets in this series.

- [García-Ripoll, Zoller and Cirac](https://arxiv.org/abs/quant-ph/0306006) and [Sørensen and Mølmer](https://arxiv.org/abs/quant-ph/9810039) already provide motion-mediated gates. The kick phase itself earns no novelty.
- [Woods et al.](https://arxiv.org/abs/1607.04591), [Erker et al.](https://arxiv.org/abs/1609.06704) and the 2026 [clock precision work](https://arxiv.org/abs/2604.22704) address finite controllers, accuracy and thermodynamic costs. This calculation bounds which-path coherence at fixed phase, with specific bath and transport assumptions.
- [Hamiltonian quantum walks](https://arxiv.org/abs/0806.1972), [scattering as work](https://arxiv.org/abs/2108.13369), [finite Jacobi inverse spectra](https://authors.library.caltech.edu/records/zvw7k-jcq35) and [Kropf et al., Eq. 9](https://arxiv.org/pdf/1812.08105#page=5) provide precedents. The latter already contains the mean arrival formula at zero dephasing. The 2026 [stationary clock study](https://arxiv.org/abs/2606.02718) also distinguishes scattering delay from contributions of exterior motion. No priority claim for the mathematical bound or for a new interpretation of time.

| Adversarial challenge | Disposition |
|---|---|
| Independent phase reviewer, given the gate and two poles | [Matched multipole and correlated-input rivals](phase-audit.md) survive. Later verified the endpoint proof and found the equal-mean counterexample, independently recomputed in arrival.py |
| Independent detector reviewer, same gate | [Finite pulses and collecting the wrong port](delay-audit.md) invalidate a universal delay multiplier |
| Independent mass reviewer, same gate | [Density and hopping audit](mass-audit.md) distinguishes curvature from orbit mass. The precision of a digitized pair limits inference |
| Late Agent B proposal | [Both branches, 72 settings](tests.md) show no restored kinetic phase. The new controller still needs external experimental review |

## Reproduce

The [primary decision](gate.md) was committed at [2d4c99c](https://github.com/prabhatg/no-time-physics/commit/2d4c99c0067df66b4548992c8ab827e964014c74). Additional exploratory decisions cover [microwaves](microwave-gate.md) and [two controls](pair-gate.md). All raw numerical inputs or transcriptions are in the scripts. This is retrospective work, with known antecedents and no blind discovery p-values.

Extract the ZIP and run **bash verify.sh --skip-lean** inside LAW-0497. Linux, bash, coreutils, Python 3.12.16 standard library and libz3.so.4 (local 4.13.3). Deterministic, no random seeds. Check [manifest](MANIFEST.sha256), eight logs and one SVG. **python3 checks.py --queries** prints [Z3 inputs](checks.py). [26 unsat and 7 sat](checks.log), no unknowns. Finite cases include two- and three-site reconstruction, matching alternatives, hop reversals and eight endpoint settings. The continuous dynamics use analysis and numerical tests.

Run **bash verify.sh** with Lean and Mathlib 4.19.0 to include [52 declarations](Work.lean) and [axioms](Work.log). [CI proof](https://github.com/prabhatg/no-time-physics/actions/runs/52820418992) passed. An intermediate mass normalization proof needed product rearrangement. A redundant identity was dropped. Tactic-style warnings remain. Lean checks arbitrary Boolean sign histories, algebraic delay and mass identities, transfer conditions and the endpoint minimization algebra. It does not formalize the spectral theorem, bath limit, integrated Green functions, experimental likelihoods or full physical interpretation.

**Next question.** What is the smallest detectable path record when a controller must also meet a measured time distribution, bounded interaction energy and a finite reset budget? The mean alone is insufficient.
