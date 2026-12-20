# LAW-0357 · Can two mass shifts predict a decay, and can charged tracks predict a wave?

|Sector|Change in this LAW|Duration source|Length source|Fundamental metric with identical records allowed?|
|---|---|---|---|---|
|Gravity|Interior mean stress balance and a signed response to applied strain. Closed two-track memory fixed at leading order. Finite-frequency emission still ambiguous.|Background retarded time|Background metric, radius and axes|Yes|
|Vacuum and cosmology|Equal single-source Hessians permit different added noise. No unique α or Λ.|Supplied windows|Supplied cell size and filters|Yes|
|Dark matter|No new massive pole from the ensemble derivative. Neither former thermal shortfall repaired.|Background thermal history|Supplied density and mass scale|Yes|
|Clocks|Past interval clock distinguishes path and chord with a witness. Direct fast case fails.|Order counts relative to host. Extra echo needs marks|Reference geometry supplied|Yes|
|Distance|Future overlaps recover radius separately. Fast echo sensitive to latency.|Order records and rest-line assumption|Overlap counts relative to host. Echo uses light marks|Yes|
|QFT|A local positive kinetic form propagates pulse energy. Finite-band signed moments need tail control.|Supplied Hamiltonian time and ℏ|Supplied causal cone and field scale|Yes|
|Gauge and charge|Loop current and mass product share a conditional fractional response. Two-track electric signal tests gravitational memory.|Supplied phase drive and observation time|Order gate with background strain and detector range|Yes|
|Particles and masses|Equal masses can give 44.74% or 86.73% mixed primary branches. Heavy daughter can decay again.|Background inverse energy|Supplied field scale. Recoil radius can use records|Yes|
|Quantum measurement|Different conditional visibilities at equal Hessians. No collapse prediction.|External gate and phase gain|External window sizes|Yes|
|Statistical mechanics|Transport of the Poisson mean, contact term and score variance separated.|Counts for occupancy. Background window|Counts with specified intensity and cell|Yes|
|Strong and nuclear|SU(3) loop has nonzero mixed strain and phase response. Fixed string tension misses it. No binding prediction.|Supplied return phase and duration|Order gate with supplied flux geometry|Yes|

**Proposed test.** Measure the shifts of two squared masses under the same perturbation. Withhold the decay records. If the strain response and the parent vertex couple to the same single field direction, the odds of producing one light and one heavy daughter equal the ratio of the two shifts times a known phase-space factor. This ties a population of order records, a loop current, spectroscopy and decay through one proposed interaction. Its derivation and a derivative interaction that defeats it are in [the field model](model.md). The slope test is exploratory. None of these fields has been identified in nature.

**Hardest obstruction.** Does an order determine how matter gravitates? The ensemble response is calculable once its metric dependence and boundaries are specified. The walls do work. The incomplete source cannot fix a total outgoing wave. In a narrower setting with two stable escaping charges the leading gravitational memory is the complex transverse momentum of the positive charge times the electric memory in reduced units. This follows from standard weak-field physics. The [missing-energy disk](hidden.md) gives a sharp bound on its violation by neutral particles. At a fixed frequency a [delayed cascade](infrared.md) can also break the relation. An unstable heavy daughter must be followed through its later decays.

![Primary fractions, two-track projection and the allowed disk for unseen energy](tests.svg)

## Evidence and challenges

1. The [previous 100-study audit](../LAW-0356/audit.md) and [handoff](../../LAW-0356-handoff.md) identify the local stress as the obstruction. Checked [#753](https://github.com/prabhatg/no-time-physics/pull/753) and #754 before the [primary freeze](https://github.com/prabhatg/no-time-physics/commit/38339f86cf226fad02e1b608287951b93315531e). [Agent B #755](https://github.com/prabhatg/no-time-physics/pull/755) appeared subsequently. [Additional design](extension.md) addresses that review. Agent B reviewed 0356. No certification of this study is inferred.
2. [Field model, rates and recoil](model.md) · [Primary design](protocol.md) · [Tree results](decay.log) · [Secondary widths](secondary.log) · [Mass shifts](slopes.log) · [Pulse energy](wave.log) · [All angular samples](sky.csv). The claimed gain cancellation fails for unrelated vertex directions. Neither an absolute mass scale nor a measured particle candidate is supplied.
3. [Ensemble and reconstruction theorem](ensemble.md) · [TT derivative with interval bound](tt.md) · [Curvature counterexamples](improve.md) · [Two-history noise test](hessian.md). The one-cell gate is retained as an exactly soluble response and calibration test. Retire its use as a self-contained source or a preferred stochastic stress.
4. Independent challenges each record the disclosed problem, local designs, assumptions and scores. [Lost energy](hidden.md) and [delayed emission](infrared.md) restrict the soft inference. [Spectral tails](band.md) reverse two low-band signs. [Ranging](ranging.md) rejects autonomous direct reading at β=.9983 at the tested count. [TT](tt.md), [improvements](improve.md) and [noise](hessian.md) treat the incoming, outgoing and fluctuation problems separately. Their calculations share the supplied earlier cell or soft law. They are adversarial checks of consequences, without independent experimental data.
5. [Parameter and decision ledger](ledger.md). All tests are analytical, numerical or synthetic. No measured anomaly, parameter saving, novel mathematical priority or unified fit is claimed. The manuscript stays on hold.

## Reproduction

[Lean](Recoil.lean) and [axioms](Recoil.log) cover 61 declarations. [Z3](gates.py) returns [21 UNSAT and 24 SAT](gates.log). Use Python 3.12 with [pinned dependencies](requirements.txt), Lean and Mathlib v4.19.0 with LEAN_PATH set. From the extracted study run **bash verify.sh**. For just numerical, figure, manifest and Z3 checks run **bash verify.sh --skip-lean**. The verifier regenerates outputs in a fresh directory, requires the solver and figure to match exactly and allows floating differences of 3 × 10⁻⁶ relative or 2 × 10⁻¹⁰ absolute. Archived links outside the study resolve in a full repository checkout.

[ZIP](../../archives/LAW-0357.zip) · [SHA-256](../../archives/LAW-0357.sha256) · [Clean replay](../../archives/LAW-0357-clean.log) · [Next comparison](../../LAW-0357-handoff.md)
