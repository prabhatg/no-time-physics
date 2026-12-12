# LAW-0090 · Can a finite source leave three lasting clock records?

[Issue #255](https://github.com/prabhatg/no-time-physics/issues/255) · [Primary freeze](https://github.com/prabhatg/no-time-physics/commit/dd1f1bea96ad36fd3344d0450e0915af4d39571f) · [Second freeze](https://github.com/prabhatg/no-time-physics/commit/ff2c739e701e815d3ad317587eb17e562bc68e61) · [Archive](../../archives/LAW-0090-replay.zip) · [Checksum](../../archives/LAW-0090-replay.sha256) · [Next test](next.md)

**The finite source launches the probes without a prescribed release schedule. It does not tell us when to read them.** In this simulation three detectors can all contain a record and later give energy back. A phase correlation that exceeded the classical comparison bound in a long-run average fell below it in a preselected finite window. Merely choosing which average to report can change the conclusion.

The first forecast failed in all four held systems. A second, separately registered experiment increased the number of detector states. How those states connect determined whether the phase information survived. These are synthetic calculations on a specified Hamiltonian. They establish neither a laboratory violation nor the emergence of time.

![Stationary and finite-window correlations for two equally large detector designs](comparison.svg)

| Fresh fixture | Detector levels per channel | Three records present | Stationary M | Mean M over 0–128 | Stationary M at 85% efficiency |
| --- | --- | ---: | ---: | ---: | ---: |
| Turn | 4 serial | 36.89% | 1.3601 | 1.3332 | 0.8353 |
| Turn | 8 serial | 55.32% | 2.0398 | 1.9576 | 1.2527 |
| Turn | 8 parallel | 19.36% | 0.7140 | 0.7352 | 0.4385 |
| Heavier load | 4 serial | 30.19% | 1.1998 | 1.1283 | 0.7368 |
| Heavier load | 8 serial | 50.33% | 2.0003 | 1.7545 | 1.2284 |
| Heavier load | 8 parallel | 15.11% | 0.6006 | 0.5909 | 0.3688 |

M combines four signed measurements. An incomplete detection contributes zero. The bound 2 assumes local preassigned responses, setting independence and no communication during readout. The three counters share a junction, so the model does not enforce spacelike separation. The second study uses exact ensemble probabilities. In particular 2.000285 is a tiny numerical margin with no statistical significance assigned. The ideal stationary serial cases need efficiencies above 99.34% and 99.995%, respectively, at the stated phases. The displayed window is measured in ℏ/J. Other windows can give other answers.

## What replaced the launch clock?

[LAW-0089](../LAW-0089/README.md) prescribed exponential releases and irreversible sinks. Here a localized excitation of bare energy 24 couples to two stores with energies 16 and 8. Store A exchanges its excitation with W and V together. Store B exchanges with T. Thereafter each channel propagates by local reversible links. One detector register at their junction records the first outstanding arrival. That carrier cannot leave while another capture remains. The last reverse crossing clears the register. Every link has an inverse. There is no common trigger after preparation, scheduler position, absorbing counter or gate that stops evolution. W and V have a common origin, and all three have a common pump. They are not independently powered clocks.

The initial boundary, allowed contacts, blockade, link strengths, masses, spatial orientation, quantum law, resonance and phase conventions are supplied. In the first study each recoil sector has 500 accessible configurations and 1,218 undirected links. The source and memory fit in a finite Hilbert space. The code restricts to reachable states of the energy-conserving exchange and uses a common diagonal offset of 24. A degenerate relative recoil pair adds a constant 1 to both sectors. Its opposite internal momenta can be recombined locally without changing net momentum.

**The meaning of first changed.** A permanent first arrival, as in an absorbing counter, is not a well-defined stored observable here. The measured label identifies the first capture still outstanding. A continuously monitored trajectory would alter the Hamiltonian experiment. The model does not recover every past arrival.

| Primary case | W first | V first | T first | No record | All three | M, ideal |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Straight calibration | .3058 | .3449 | .2933 | .0560 | .3694 | 1.4316 |
| Bend | .3301 | .2334 | .3663 | .0703 | .3551 | 1.3005 |
| Reverse | .1665 | .4492 | .3023 | .0820 | .3309 | 1.3152 |
| Mirror with reversed bias | .3301 | .2334 | .3663 | .0703 | .3551 | 1.3005 |
| Heavy | .3204 | .2902 | .3186 | .0707 | .3210 | 1.2838 |

Reversal at fixed bias moved W's outstanding first probability by −0.13928 relative to straight. The signed carrier momentum changed by +0.17788 and support impulse by −0.17788. Detector storage changed by −0.60467 and the reservoir gained 0.15284 less energy. Reversing both the bend and external bias preserved the bent probabilities and reversed the signed impulse. The stored field named impulse uses the carrier sign. Motion of the compensating support is encoded in the kinetic energy and opposite label.

## Which information suffices to predict the readings?

For energy projectors P and prepared density ρ, the stationary predictor uses

    ρ̄ = Σ_E P_E ρ P_E.

Every nonzero frequency difference averages to zero under an infinite uniform coordinate-time mean. At finite exposure L each off-diagonal block instead carries exp(−i ΔE L/2) sinc(ΔE L/2), with sinc(x)=sin(x)/x in the chosen units. The prepared weights are essential. For the heavy fixture the prepared stationary triple probability was 0.3210. A stationary mixture of the highest and lowest eigenstates with identical mean energy gave 0.5441. This is a rival to inference from mean energy alone. It changes the preparation. Uniform occupation of accessible configurations missed at least one count by 0.1045–0.1695 across the four held fixtures.

The predictor uses algebraic spectral data without an elapsed reading. Its agreement with the coordinate-time calculation is a representation identity for one specified average. The finite exposure is an additional physical input. Even the longest primary window differed from stationarity in a count by 0.0347–0.0574 over the held cases. At the bend the instantaneous triple probability went from 0.6522 at 8 to 0.3473 at 32. No optimal readout instant was fitted.

## A coherent source and its matched rival

The two initial recoil alternatives control internal tags copied locally as the stores split. Reversing a split uncomputes the tag. The relative phase at a capture is undone by its inverse. The minus-sector hopping phases are therefore a diagonal change of basis on configurations. The two sectors have identical occupation statistics at all times. A fair classical bit driving the same channel dynamics has all the same single, pair, triple, energy and first-label records. It still uses coherent propagation within each branch.

When all detectors are populated, the two branches carry the four tags 0000 and 1111 with relative phase Θ. An X measurement on the recoil pair erases the branch distinction in the joint observable. Discarding that result erases the detector correlation. A separate unread tag of overlap v multiplies the interference by v. With efficiency η per detector and triple probability p, the four-setting statistic is

    M = E(XXXX) − E(XXYY) − E(XYXY) − E(XYYX)
      = 4 p η³ v cos Θ.

The recoil setting comes first. YXXX supplies the sine quadrature. The dephased rival and a fully distinguishing extra tag both give zero. A local minus sign on entering complete capture reverses M while preserving the entire count and energy calibration. This demonstrates that a phase transfer law must be tested independently. The locked predictor assumes the given geometric response and isolated phase calibrations. It cannot choose between those two devices from the calibration alone.

For deterministic ±1 responses the product of the four unsigned setting parities is +1. The signed sum is ±2. Allowing zero outcomes cannot increase its magnitude. If the complete flag is fixed before the setting choice the stronger bound is 2pη³. All primary coherent cases passed that stricter comparison at η=0.85. The v=0.45 controls did not. This premise restricts how missing outcomes depend on settings. No successes are divided out. All four primary held cases failed to exceed the ordinary bound 2 even at perfect efficiency.

The primary sample used 262,144 independent attempts per setting, 200 settings including controls and sine tests, for 52,428,800 simulated attempts. Each incomplete attempt is a zero. A union bound with Hoeffding gives simultaneous 99% radii 0.008992 for each signed mean and 0.035966 for M. The largest individual sampling error was below 0.0031. Calibration and modeling errors are outside this bound. The four-level failure remains in the [primary score](score.log).

## Why seven terminal states can behave like one

In the [fresh comparison](capacity.md), the serial device moves a record along a chain. In the parallel device a capture state couples with strength h/√7 to each of seven equivalent terminal states. Only their normalized symmetric sum couples back, with strength h. The six orthogonal combinations have no amplitude from this preparation. Both eight-level models have 2,584 accessible graph vertices per recoil sector, yet the parallel evolution stays in a 130-dimensional invariant subspace. Graph reachability overcounts coherent accessibility. The squared entrance coupling is held fixed. Internal detunings differ with topology as specified. The results do not order all possible memory designs.

The explicit embedding V satisfies H_full V = V H_reduced with maximum entry residual below 1.2 × 10⁻¹⁶ on these graphs. The reservoir population is summed over the seven leaves. The reduced calculation matches both the full Hamiltonian action and the single-terminal prediction. The serial calculation used every state. [Raw results](large-results.json) give the dimensions, maximum errors and effective spectral gaps.

## A limit on permanent finite records

Take a finite closed system with a fixed marked subspace and a unitary step U. Suppose every marked state stays marked. U preserves dimension, so it maps that subspace onto itself. Orthogonality then forbids any transition from its complement into it. Equivalently, the total squared amplitude crossing the partition in each direction is equal by row and column normalization. Zero outward flux implies zero inward flux. This applies to each step of a time-independent unitary group. It does not rule out finite retention, a selected initial state, approximate stability, externally switched gates or a reservoir carrying the discarded information. The issue is a strict one-way latch valid for every marked state.

## One physical ledger and its limits

| Area | Test or assumption | Independent falsifier |
| --- | --- | --- |
| Mechanics and waves | Carrier and support have opposite longitudinal labels. Combined kinetic shift is 3p²/(4M). Geometry and dispersion supplied | Resolve support motion and torque at each exchange |
| Quantum matter, optics and information | Coherent branch control and local tag readout distinguish the matched mixture. Born rule and phase axes supplied | Independent recoil measurement with hidden phase and communication controls |
| Statistical physics and thermodynamics | Reservoir population is directly counted. The closed dynamics permits energy return. No reset or thermal bath | Entropy export and a calorimetric cycle including preparation and readout |
| Relativity and distance | Independent coordinate survey in rod units gives squared spans 4, 16/5 and 2/5. Fixture geometry shared. No Lorentz cone or inferred c | Moving receivers and separately measured propagation limits |
| Electromagnetism and fields | Removable branch phases leave counts unchanged. No dynamical field, no absolute ℏ inference | A sourced loop with measured field energy and action calibration |
| Atomic, condensed matter, fluid and plasma systems | Fixed finite mode spectrum, no collective medium law | Break terminal degeneracy and measure occupation of the dark combinations |
| Nuclear, strong and weak interactions | Resonant splitting supplied. No nuclear force, particle production or decay prediction | Competing measured branching ratios and recoil with a common coupling |
| Gravity, astrophysics and cosmology | No stress equation, spacetime metric, G or expansion derived | Matter and radiation probes of one independently measured stress redistribution |

Each channel carries eight bare units until capture. Six then reside in the detector, two in a latch or separate reservoir level. The sum is 24 in every configuration. The kinetic and material detuning increments are compensated in expectation by bond energy, computed from the full density matrix. Stored and reservoir readings therefore follow from the same state, with assigned energy levels. A static Hamiltonian has no modeled drive work after preparation. The recoil reference, preparation, readout and reset remain resources. The measured reservoir energy is reversible. It is not evidence of irreversible heat or an arrow of time.

## Reproduction and review

Extract the archive, enter LAW-0090 and run `bash verify.sh` in the [reference environment](environment.txt). The script verifies the manifest, regenerates both frozen forecasts in a clean directory and compares all data, scores, figure and solver output. Byte identity depends on library versions. The two implementations share fixture constants and an author. No independent replication or laboratory measurements.

* [Registration](protocol.md), [inputs](cases.py), [predictor](forecast.py), [forecasts](locked.json), [independent traversal](evolve.py), [data](observed.json). Counts use lexicographic binary outcomes followed by one missed bin. Visibility order is 1, .45, 0, conditional sign flip, repeated for η=1 and .85. The coherent and mixed cases share occupation data. The phase calculator retains the two populated branch sectors. In the primary run direct sparse exponentials check snapshots. Spectral integration computes windows. The secondary [predictor](larger.py) and [independent check](testmemory.py) compare spectral integrals with sparse propagation and 16-node quadrature on each two-unit interval.
* [Audit](audit.log) checks energy, geometry, traces, the alternate stationary weights and controls. The first mirror audit compared reverse with mirror instead of bend with mirror. Correcting the index changed no forecasts or scores.
* [Lean](Finite.lean) checks 24 results including everyEntryZero for integer-scaled block weights, noWrite conditional on surjectivity, bounded and aggregate for the correlation comparison. [Z3](finite.smt2) checks 11 exclusions and three controls, including trivalent responses. [Output](solver.log). Real unitary normalization, finite-dimensional surjectivity, spectral averaging, the quantum readout mapping and concentration bounds are analytical steps. The simulator and physical assumptions are not kernel-verified. External review remains open. No T/G assignment. Manuscript on hold.
