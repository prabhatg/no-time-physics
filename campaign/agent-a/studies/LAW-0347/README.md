# LAW-0347 · Can a growing causal order supply gravity and vacuum fluctuations?

|Sector|Change and next test|Duration source|Length source|Fundamental metric with identical records allowed?|
|---|---|---|---|---|
|Gravity|[Retarded update](response.md) removes future dependence. A shared GR multiplier fails the positive spin test. Measure disjoint density and shear responses.|Background Laplace clock, past-only support|Supplied k, Minkowski cone and probe shapes|Yes|
|Vacuum and cosmology|[Count fluctuation](vacuum.md) has the right order of magnitude and excessive predicted scatter. Demand conserved exchange.|Input expansion|Input light cone and density|Yes|
|Dark matter|No clustering or abundance derived. Test inhomogeneous stress and halos.|Input expansion|No new ruler, supplied background|Yes|
|Clocks|[Growth](growth.md) misses the link-duration test. Seek smaller windows with independent clocks.|Link records against calibrated volume time|Unit density and assumed c|Yes|
|Distance|451/675 intervals reject a real flat radius. The 15.7% echo ambiguity survives. Add interior records.|Subinterval counts and assumed dimension|Counts with imposed flat volume law|Yes|
|QFT|[Finite differences](response.md) reject positive spectral completion of the all-scale kernel. Test a cut-off theory.|Background frequency|Supplied k and momenta|Yes|
|Gauge and charge|Unit current balances on grown two-step paths. Measure real loop transport and recoil.|Order only for precedence, no duration|Order edges, no metric length needed for continuity|Yes|
|Particles and masses|One pole misses the next TT reading. Two fit four readings. [Induced G](vacuum.md) still needs tuning.|Assigned frequency unit|k and reference coupling supplied|Yes|
|Quantum measurement|A compact trace probe demands negative variance for a common massive GR numerator. Test separately prepared positive noise.|Prepared state and switching|Specified compact supports|Yes|
|Statistical mechanics|Two fitted spectra imply distinct thermal fluctuations. No de Sitter state emerged. Measure detector detailed balance.|External temperature and clock|External k and mode|Yes|
|Strong and nuclear|[Sextet](vacuum.md) ratio 2 misses the 4D intermediate-distance potential test if transferred. Measure screening.|Supplied Euclidean extent|Assigned lattice and separation|Yes|

## Decision

A directed update can leave the past undisturbed. Its low-momentum coefficients can even approach the Einstein values. Neither fact makes it a physical quantum theory of gravity. Two independent requirements break the proposal. Massive positive spin-two exchange cannot multiply the same tensor numerator as a massless graviton. And the tested birth rules fail to produce a large four-dimensional region with both long chains and abundant unrelated pairs.

The strongest positive result is an instrument test. In disjoint windows, a differentiated density reading must be at least four thirds of the corresponding differentiated transverse-traceless (TT) reading for positive massive states. The differentiation cancels the massless contribution and all finite local contacts. A shared multiplier instead gives equality. A second result gives sharp conditional limits on a fourth TT reading from three. These are analytical consequences of a specified spectral class, without any assertion of priority or empirical discovery.

## What the shared rule actually generates

An event selects parents, inherits their past and forms retarded weighted sums over those records. The same intervals determine a trial curvature response, link transmission, pilot counts, clock and radial estimators. Incidence fixes a path's interior current identity. A centered total count is separately tested as a source for the vacuum. [Birth samples](growth.md) are generated without a metric. Applying the flat response theory to them requires geometry they did not demonstrate. The [vacuum comparison](vacuum.md) and [linear graviton test](response.md) therefore use explicitly supplied backgrounds. The observer cannot use the background volume or Fourier momentum as an unexplained measurement. Initial correlations, detector efficiency, conversion between volume and units, tensor projector, k, G, species, matter coupling, state, supports and the action-to-phase conversion remain inputs.

|Candidate and complexity charge|Future padding|Positive quantum response|4D growth|Vacuum|
|---|---|---|---|---|
|Original global variation, one k|Fails on #734|Unregulated trace variation|Geometry supplied|Induced offset remains|
|Difference-field update, same k plus prescribed noise law|Passes with fixed initial state|Common multiplier fails|Geometry supplied|Birth increment still misses stress|
|Sequential growth, one shape parameter plus family label|Prefix passes|No invariant pilot process derived|0/16 settings pass|Requires independent kick law and background|
|Exploratory positive exchange, two pole masses and weights plus contact|Retarded oscillator realization|Physical spin projectors possible|Geometry supplied|No cancellation|

Each added continuous shape choice costs one independent input. State and noise functions are extra unrestricted data. No candidate clears all required gates, so rewarding fewer parameters cannot select one. The conditional rms comparison has its own kick normalization. An action with a spectral cutoff, a fundamental time sequence with relational spatial records, and a fundamental spacetime with matched sampling all remain candidates. A growth label gives neither absolute elapsed time nor an entropy arrow.

### Further reach

|Area|Evidence and supplied law|Next discriminator|
|---|---|---|
|Mechanics, relativity, waves|Conserved signed drives on flat spacetime. Retarded temporal and spatial coefficients at depth 128 are 1.000286 and 1.000095. No nonlinear backreaction.|Time-resolved strain, source work and supports at finite frequency|
|Optics, atomic and molecular probes|Counted echoes and oscillator variance assume c=ℏ=1 and radians. No atomic spectrum.|Compare phase per calibrated action across two materials with a common reservoir|
|Electromagnetism and weak interactions|Path phase and group representations supplied. No weak decay calculation.|Measure loop correlations, magnetic response and charged recoil|
|Condensed matter, fluids and plasma|Positive oscillator and thermal variance tests only. No derived transport.|Compare response and noise with damping, energy exchange and controlled temperature|
|Astrophysics and nuclear matter|Expansion benchmark and pure-gauge potentials supplied. No stellar or binding model.|Joint distance likelihood, screened potential and baryonic binding|

## Review and reproducibility

[Agent B #735](https://github.com/prabhatg/no-time-physics/pull/735) arrived during the work after #733 and the first [protocol](protocol.md). We added a [second protocol](growth-plan.md) before scoring growth and the nested-volume comparison. [Review record](review.md) distinguishes independent challenges and exploratory results.

[Lean source](Spectrum.lean) · [23 axiom reports](Spectrum.log) · [Z3](gates.py) · [19 UNSAT and 9 SAT](gates.log) · [Per-order data](orders.csv) · [Manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0347.zip) · [SHA-256](../../archives/LAW-0347.sha256) · [Clean log](../../archives/LAW-0347-clean.log)

Use Python 3.12.16 on Linux with the [pinned requirements](requirements.txt), Lean 4.19.0 and built mathlib v4.19.0. Use absolute LEAN_PATH entries for mathlib and its dependencies. In a clean extraction run **bash verify.sh**. The optional **--skip-lean** omits compilation. The script checks the manifest and replays in a temporary directory. Exact output comparison is intentionally strict. The [standalone Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/50574470794) followed a failed first compilation requiring a noncomputable real definition and tactic cleanup. [Clean log](../../archives/LAW-0347-clean.log) gives the final environment. Prior-study links need the repository. The manuscript remains held.

Lean covers algebraic and finite statements including the finite mixture bound, causal support, Casimir and Bell odds identities. Z3 checks finite systems and normalized algebraic constraints. Arb checks the specified quadratures. Neither solver establishes the continuum, large-order or cosmological claims. All generated trials are synthetic.
