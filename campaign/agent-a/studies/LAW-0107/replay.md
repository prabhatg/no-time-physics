# Reproduction and evidence levels

Use the [specified software](environment.txt). From an extracted LAW-0107 directory run

~~~sh
sha256sum -c MANIFEST.sha256
bash verify.sh
~~~

[Verification](verify.sh) copies sources, designs, metadata and the archived rejected momentum log into a temporary directory. [Simulation](simulate.sh) generates the numerical data and current logs, checks the proof tools and draws the figure. The second manifest pass compares every file. No network or parent checkout is required. Exact floating point and SVG hashes are platform-specific. On other machines compare stated tolerances separately. All inputs use deterministic grids, scans and circuit angles. There are no random seeds. This is an internal replay with multiple calculation methods, without external replication or a direct experimental calibration.

## History

The designs are hashed in [designs.sha256](designs.sha256). The public commits preserve the sequence of decisions. Their dates record publication.

| Design | Public history | Prior information |
|---|---|---|
| [Material and impulse](protocol.md) | [b4e70fe](https://github.com/prabhatg/no-time-physics/commit/b4e70fed20f74bd5dcc13e78ef4c7416503ab6a3) | Fixed radii in LAW-0106 |
| [Resonances and record controls](followup.md) | [b698990](https://github.com/prabhatg/no-time-physics/commit/b6989909430eb2ec355d0a54f09b2a7af2bd7ab7) | Initial sign failure and rest-frame discrepancy known |
| [Decay and angular transfer](cosmic-design.md) | [0569214](https://github.com/prabhatg/no-time-physics/commit/056921437fc7aca1dfca83ff12cebf4f485c4d2d) | Shell kinematics known |
| [Backreaction](probe.md) | [708d52f](https://github.com/prabhatg/no-time-physics/commit/708d52f00f24d72defc7fee723c568fdb447fe20) | Test-clock and echo results known |
| [Compression-dependent repair](stiffening.md) | [1fb82b6](https://github.com/prabhatg/no-time-physics/commit/1fb82b6ff44cebdee1dfd24c7cc883fa8aea24fa) | Constant-slope probe failure known |

The stiffness fit and [bandwidth](bandwidth.py) calculation are exploratory. The motion solver initially continued past the return event and stopped with a failed intersection bracket. The return event now terminates its integration. The first reset diagnostic compared energies in different frames. The original differences remain as raw_i and raw_o in cycles.csv. The cosmological solver originally included spurious momentum growth. The uncorrected [log](momentum-error.log) is retained as historical data and excluded from scores. To reconstruct that error separately add jX to the parent momentum derivative and jd to the dust momentum derivative. The final solver keeps neither. A preliminary Lean phase cancellation had mismatched indices and was rejected. The checked statement has the correct additive four-entry combination. A rounded acceptance example exactly at the bound uses a 1e−15 tolerance in the numerical audit. The exact rational SMT constraints are unrelaxed.

## Exact statements

[Lean source](Return.lean) and [kernel log](lean.log) give 18 statements. No proof placeholders. The geometric and differential arguments in the report are outside Lean.

- recoil, ceiling and inverseEnergy concern integer rest-energy squares. spectralGap, distinctLines and widthBound check the cross product after clearing positive denominators and a symmetric width obstruction.
- synchronize, minimumWait and allWaits characterize all nonnegative corrections for a signed integer mismatch. sharedSchedule and residualSpread constrain a shared correction across branches. Discrete times can represent common rational ticks.
- persistent proves that an invertible map with identical first outputs must preserve distinct inputs in the remaining outputs. It is an injectivity fact. It does not force a quantum record when the controlling input qubit is itself retained.
- reverseCircuit, factorCircuit and closedCharge cover arbitrary finite lists of gates with left inverses or per-gate conservation. transfer and angular are ledger implications. counterPhase checks an integer additive identity. No wave function calculation is proved in Lean.

[Z3 real arithmetic](checks.smt2) uses 10 seconds per query. [Results](solver.log) contain 12 exclusions and four witnesses with no unknowns. Exclusions cover the general and specific emission ceilings, inverse energy, inner kick, acceleration jump, line separation, initial mass lower bound, narrow band, common waits, daughter invariant mass, redshift and linear source cancellation. The line bound uses the separate mass inequality. A witness centers a broad receiver at 9973/90000. The other witnesses show an unconstrained joint phase, orthogonal equal-population states and equal-energy beams with unequal longitudinal stress. [Audit](audit.py) rechecks the receiver with actual simulated energies and exercises these alternatives. The cases with opposite beam directions and transverse propagation have longitudinal second moments 1 and 0. A satisfiable example is not a universal theorem.

## Data and figure

- [Raw paths](histories.csv) store two legs per surface with segment-local proper time, annulus and other-side accumulated time, stress and jump. Latch additions are in [cycles](cycles.csv). Timings and mechanical integrals are computed before decimation. [Clocks](clocks.csv) and [static comparisons](static.csv) provide the sign checks. [Resonance](resonance.py) logs search brackets and the [two-slope search](stiffen.py) saves successful brackets. The search is finite. No proof of exhaustive coverage.
- [Dual trajectories](dual-paths.csv) record the two material segments and their reverses for the first material. The reset_at_crossing column of [dual](dual.csv) is conditional on the desired crossing, invalid as a full reset when mismatch is nonzero. [Probe](probe.csv) uses turn to mark an unresolved or unsafe return. Its illustrative overlap uses a Gaussian in annulus mismatch with width .01. That is distinct from the outer arrival comparison in [bandwidth](bandwidth.csv).
- [Figure code](figure.py) uses static.csv, rate relative to initial through q=.2, dual.csv with outer .8 and no perturbation, repeat.csv at q=.1 and e=.02, and sky.csv at q=.30, no absorption and k=.2. Each row in [witness](witness.csv) stores row-major real and imaginary components. [Angular convergence](transfer.csv) includes both resolutions in the refinement metric. Solver and integrator tolerances address numerical errors. No measurement uncertainty distribution is available.
