# LAW-0356 · Who carries the stress when the phase source moves?

|Sector|What changed|Duration source|Length source|Fundamental metric with identical records?|
|---|---|---|---|---|
|Gravity|Static elastic balance holds. A locally balanced tensor is still undetermined. Three conserved sources give opposite or zero oblique waves.|Background mechanical time|Background frame and propagation|Yes|
|Vacuum and cosmology|Insertion and deletion variances differ for every admissible nonzero cell cost. No α or Λ derived.|Supplied windows|Supplied density and cell scale|Yes|
|Dark matter|Thermal estimates for two possible support excitations fall far short. No stable field derived.|Supplied expansion and decay history|Assumed density and energy scale|Yes|
|Clocks|On one host, estimated dimension and curvature give .152–.197% clock RMS at the largest count.|Interval records relative to the host|Marked host and volume family supplied|Yes|
|Distance|Near-null RMS 2.90–3.38% at the same dose without supplied curvature.|Causal records, no clock reading|Overlap counts relative to host|Yes|
|QFT|A signed force and phase sum in an interacting rotor distinguishes a kinetic coupling. The old quartic trace test remains conditional.|Supplied Hamiltonian time and ℏ|No length in rotor, supplied ring scale|Yes|
|Gauge and charge|Freeing the reference erases classical equilibrium current without pinning. The split depends on the cycle coupling.|Link records for activation, supplied evolution|Order gate, supplied strain law|Yes|
|Particles and masses|Small angular doublet and mechanical frequencies computed. No absolute particle mass.|Background energy and time units|No propagation scale derived|Yes|
|Quantum measurement|Conditional visibility changes by a factor .414 under a change in the curvature boundary rule.|Supplied gate|Supplied quadrupole size|Yes|
|Statistical mechanics|A symmetric state carries a signed correlation with zero mean current. Order edit means leave noise free.|Order sampling and supplied state|Record counts and fixed ℓ|Yes|
|Strong and nuclear|SU(3) passes eight local stability directions. A fixed-tension string misses the mixed response. Binding remains open.|External return phase and area duration|Supplied flux length and tension|Yes|

**Main result.** A moving material reference changes what the charge measurement predicts. In the simplest model the elastic coordinate absorbs the static response, but its relaxed value misses the old calibration by 3.3%. The field share is adjustable. At one unit of strain sensitivity it is **59.17%**. A static zero cannot establish local gravitational conservation.

There is a more informative measurement. Two positive theories agree for every clamped source, including its full spectrum. Releasing the source and measuring the signed force and orientation spectrum can distinguish the theories. The [exploratory ratio](spectroscopy.md) cancels the common frequency calibration and the reference inertia. Substituting simulated event counts into this relation recovers a unit coupling as **1.010 [0.980, 1.041]** with only count uncertainty. This is an internal prediction of an effective model. No new physical constant or experimental discovery is claimed.

![Comparison of the relaxed response and signed spectral moment](test.svg)

## Evidence and limits

1. [100-study review](audit.md) covers 0256–0355. The closest connections are the moving medium in 0289, the rotor in 0318 and mechanical stability in 0331. [Agent B #753](https://github.com/prabhatg/no-time-physics/pull/753) was incorporated when it appeared after the [initial forecast](protocol.md). [Additional tests](extension.md).
2. [One moving source](source.md) and [numerical checks](motion.log). [Arb intervals](bounds.log) bound the split. [Independent kinetic rival](rival.md) and [stress challenge](physical.md).
3. [Interacting quantum response](spectroscopy.md) with [transition data](lines.csv), [convergence](angular.log) and [signed ratio](transfer.log). [Color comparison](color.md).
4. [Order curvature](curvature.md). The all-site coupling at ξ=1/6 loses positivity. The two viable interior prescriptions disagree. The earlier 34.25σ figure applies only to the prior .02 history.
5. [Clock and ruler on the same activated-cell population](records.md). [Independent curved geometry test](curved.md) estimates dimension and curvature on one host before ranging. The family and density law remain supplied. No fundamental metric excluded.
6. [Parameter, power and challenge ledger](ledger.md). The cell, actuator and its quantum modes share one effective interaction. The curved instrument, conditional relic populations and gravitational completions test further hypotheses. There is no complete field theory yet. The reference still has 22 inputs before neutrinos. Manuscript held.

## Verification

[Lean source](Support.lean) and [axioms](Support.log) cover 48 declarations. [Z3](gates.log) gives 20 UNSAT and 31 SAT over the named algebraic and stencil cases. Use Python 3.12 with [requirements](requirements.txt) and Mathlib v4.19.0 with Lean on PATH and LEAN_PATH set. Run **bash verify.sh** from an extracted copy. **bash verify.sh --skip-lean** checks the other outputs. The verifier checks manifest hashes, regenerates all numerical data in a new directory and compares them with the archive. Floating tolerance is 3 × 10⁻⁶ relative or 2 × 10⁻¹⁰ absolute. The linked historical source bytes can additionally be checked with **python history.py ..** in a full checkout.

[Archive](../../archives/LAW-0356.zip) · [Hash](../../archives/LAW-0356.sha256) · [Clean replay](../../archives/LAW-0356-clean.log) · [Next test](../../LAW-0356-handoff.md)
