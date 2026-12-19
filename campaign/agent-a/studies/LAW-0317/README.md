# LAW-0317 · Can a quantum join forget its inputs?

## Parameter and survivor ledger

| Candidate | Supplied assumptions and penalty | Outcome |
|---|---|---|
| Independent ports | One or more modes per cover, global routing, boundary capacity, charge and momentum alphabet, phase gate, preparation | Disjoint updates work. Finite exact mass shells lose channels |
| A. Isometries and channels | Five letters, rank ordering, bare ancillas, sink records, e, m, R, q, hopping, corrected time step | Normalized with records. Heavy crossing only |
| B. Coherent histories | Same local factors, additional vacuum boundary at hidden outputs | Large loss. Keeping every outcome recovers A |
| Restricted split and join | Prepared symmetric charge code, two arms, loop phase and optional marker | Exact for common phases. Independent phases obstruct symmetric compression |
| LAW-0316 event gates and regular chain | Shared fermion, or ordered spatial lattice and Hamiltonian | Ordering exclusion retained. Regular calibration only |
| Reduced color | SU(3) channels, tension, hopping, resonant energy and width inputs | Untouched |
| Persistence weighting and retarded determinant | Selected surviving outcomes or triangular response | Previous exclusions stand |
| LAW-0313 grids and commuting vortices | Cells, boosts or prescribed mark law | Previous boost and octet failures stand |
| Signed kernel and SJ state | Response kernel and state prescription | Noise problem untouched |
| Constant Λ and dark matter | Separate cosmological inputs | Untouched |

All tests are synthetic. No physical parameters fitted. Keep the two-unit penalty per future fitted scalar, with discrete rules, memory and apparatus counted separately. There is no joint likelihood here. The rank choice, energy scale, phases in radians, $\hbar=c=1$ conventions and gauge coupling are inputs. The manuscript remains on hold.

## Result

**A join can discard unused modes with certainty only if the dynamics keep the prepared states inside the space the join recovers.** This statement applies to an isometric split and its adjoint join. On a finite set of arms with one excitation, any nonzero subspace stable under all swaps and independent π phase shifts must contain every arm mode. Thus a smaller symmetric encoding cannot handle arbitrary physical relative phases without leakage. With common phases a smaller encoding succeeds. [Proof and experiment](recovery.md).

Disjoint cover maps repair the schedule defect of LAW-0316. Cover ports also make the price of a contraction explicit. In 864 random orders retaining all surplus states gives unit total weight. Projecting every surplus state onto vacuum gives a mean weight of only $(2.06\pm.64)\times10^{-21}$ in the 512-event rest laboratory. This is a failure of a specific final condition. A complete sum over records is equivalent to the channel. [Methods and uncertainties](channels.md).

![Pair yield and probability of empty hidden outputs across three order sizes](screen.svg)

Neither implementation reproduces the Schwinger benchmarks together. Both give the heavy crossing windows on a supplied electric segment. Both miss the light mass response, fractional tensions and integer periodicity. The comparison uses internal endpoint charges on each cover. A field shared by distinct spacelike charges, a regulator-independent matter spectrum and a gravitational stress tensor remain open. In a separate [closed circuit](scattering.md), a phase-sign rival matches every one-encounter probability but changes the mean pair yield from .40928 to .30393. No empirical discovery is claimed.

## Independent time and length instruments

[Clock data](clock.log) from [code](clock.py). At density 32 per area calibrate the minimum path count W per event on 256 independent duration-2 diamonds. The ratio r is 1.030985 ± .008299. Use $X=W/r$ or direct count N. In 256 new aligned pairs per boost, use $T=\sqrt{2X_A/\rho}$ and $L=\sqrt{(X_A+X_B)/\rho}-\sqrt{2X_{A\cap B}/\rho}$. Full counts span 106–185 and intersections 40–91. Target 3 and 1, respectively. Errors include first-order propagation of the shared calibration via the residual W−rN. Calibration errors across boosts are correlated.

| Boost | Count T | Capacity T | Count L | Capacity L |
|---:|---:|---:|---:|---:|
| 1 | 3.002 ± .008 | 3.055 ± .017 | 1.009 ± .005 | 1.075 ± .009 |
| 4 | 2.998 ± .008 | 3.065 ± .017 | .996 ± .005 | 1.070 ± .008 |
| 16 | 2.996 ± .008 | 3.055 ± .018 | .999 ± .005 | 1.065 ± .008 |

All capacity clocks pass the frozen 5% point criterion. All capacity rulers fail. The final interval at approximately two SE reaches the boundary, so the point decision is stronger than a simultaneous confidence claim would warrant. Both direct-count instruments pass. Halving the overlap weight changes the rest count reading to 1.594 ± .004. Missing common records matter. The separate corrected longest-chain clock in the cover experiment reduces bias but uses the final host. A common change of density scale can rescale both readings. Fundamental metric sampling, background evolution with relational lengths and order dynamics with calibrated clocks remain possible. No observable here distinguishes theories sharing the same full record law.

## Review, limits and replay

Parent [#671](https://github.com/prabhatg/no-time-physics/pull/671) at cd41a9d and [parent replay](parent.log). [Agent B #672](https://github.com/prabhatg/no-time-physics/pull/672) arrived after the original local protocol. The interrupted work was preserved before new tests. Local freezes in order were [initial](plan.md), [mass resolution](resolution.md), [routes](route-plan.md), [B comparison](review-plan.md) and [exploratory recovery](code-plan.md). No external preregistration.

| Challenge | Disposition |
|---|---|
| B questioned valence, energy shells, ordering and bias | Formal proofs, sector census, two schedules, corrected clock, separate normalization test |
| Independent reviewer with access to earlier code and scores | Recomputed capacity and path weights, supplied fork phase rival, identified shared calibration error and timelike-path limitation. Rival reproduced, uncertainty revised, propagation left open |
| Self-review of restricted histories | Added phase and charge controls, full-space theorem and record completion. Other boundary rules remain possible |
| Solver archive audit | Replaying stored models exposed duplicate definitions in a generated witness during development. Explicitly serialize only the variables in each query and substitute every archived witness. Fresh model tests also retained |
| Cross-sector audit | No free propagation law, gravitational work ledger, plasma transport, fluid dynamics, weak spectrum or condensed matter material fit. Optical phase and atomic interference remain simulator proposals. No independent replication of the full checkpoint |

Run **bash verify.sh** from the study or extracted [archive](../../archives/LAW-0317.zip). Python 3.12.16 with [pinned dependencies](requirements.txt), Z3 CLI 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to a built Mathlib v4.19.0. Use --skip-lean for a computational replay. [Manifest](MANIFEST.sha256) · [Archive hash](../../archives/LAW-0317.sha256) · [Clean replay](../../archives/LAW-0317-clean.log).

* **Lean** — 36 axiom reports across [Scatter](Scatter.lean), [Ports](Ports.lean) and [Recovery](Recovery.lean), including definitions. No proof gaps. The combinatorial chain partition, operator interpretation and continuum comparisons are analytical.
* **Z3** — [40 UNSAT and 20 SAT](gates.log), [queries](gates.py), parsed equality after let expansion, archived and fresh model substitution and command-line checks. The small shell injections check finite dimensions. They do not establish the infinite result independently.
* **Exact and numerical** — Integer counts and rational weights are separated from floating gates, spectra and synthetic samples. [Comparator](compare.py) checks decimal text to 2e−10 absolute or 2e−8 relative and discrete tokens exactly. The compressed per-host replay uses 1e−14 absolute or 2e−8 relative, with log weights also checked. [Raw orders](orders.txt.gz) and individual host files [1](hosts1.csv), [4](hosts4.csv), [16](hosts16.csv) retain ranks or sufficient counts.

**LAW-0318 falsifier.** Put separated charges on a spatial cut with a shared Gauss constraint. Determine whether only common phases are physical or whether two gauge-invariant loop operations can independently flip the relative phase of any two branches. Compute the smallest space stable under those operations at fixed external flux. Test a pair response, branch recovery and charge flow without a final-count clock. A locally measurable relative phase with perfect smaller-space adjoint recovery under the proved hypotheses would expose a modeling error.

## Eleven sectors

A matching fundamental metric is still allowed in every row.

| Sector | Change | Duration source | Length source | Metric |
|---|---|---|---|---|
| Gravity | Internal momentum accounting only, no stress source | Gate sequence or supplied support | No dynamical geometry | Yes |
| Vacuum/cosmology | Vacuum restriction loses weight, Λ untouched | Count calibration and final boundary | Segment R supplied | Yes |
| Dark matter | Untouched | Background retained | Background retained | Yes |
| Clocks | Capacity passes, corrected chain improves | Counts and supplied density | Diamond placement supplied | Yes |
| Distance | Capacity ruler fails, count overlap passes | Supplied alignment | Shared counts and density | Yes |
| QFT | Schedule independence, failed light benchmarks | Count step plus supplied H | Internal R supplied | Yes |
| Gauge/charge | Segment Gauss, charge records, shell obstruction | Local maps, external phase | Internal flux interval | Yes |
| Particles/masses | Grid loses allowed channels, off-resonant pairs | Encounter count or calibrated step | Momentum labels and R supplied | Yes |
| Quantum measurement | Recovery criterion and phase test | Ordered records, chosen terminal cut | Arm identity supplied | Yes |
| Statistical mechanics | Capacity and entropy separated | Oriented preparation and disposal | Link count only | Yes |
| Strong/nuclear | Untouched, Abelian checks only | Earlier external evolution | Earlier widths supplied | Yes |
