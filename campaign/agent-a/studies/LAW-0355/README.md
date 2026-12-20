# LAW-0355 · Can a conserved charge calibrate the stress missing from a causal order?

|Sector|What changed|Duration source|Length source|Fundamental metric with equal records?|
|---|---|---|---|---|
|Gravity|A compact scalar exchange requires equal integrated diagonal components. The phase intervention fails this test. G remains supplied.|Background strain and cell gates|Background embedding and cells|Allowed|
|Vacuum and cosmology|White density scaling survives. Curl prevents an inference of Λ noise. No survey refit.|Background smearing|Supplied windows and density|Allowed|
|Dark matter|One thermal real mode gives Ωh² of 3.65–5.68 × 10⁻⁶ in the conditional window.|Assumed thermal history|Supplied density and mass|Allowed|
|Clocks|Clock RMS .395%, .316%, .198% at 65,536 with supplied curvature in the near-null groups.|Interval counts relative to the host|Marked host model supplied|Allowed|
|Distance|Two-tip pooling passes 15% RMS and 90% success in all three geometries by 262,144.|Causal membership records, no reading of elapsed time|Overlap counts relative to the host|Allowed|
|QFT|A local quartic breaks both free spectral identities at first order. Two pole shifts reconstruct a matched difference.|External spectral time|Background field theory and hopping scale|Allowed|
|Gauge and charge|Exact finite U(1) identity and a normalized shape derivative of current.|Order for incidence, no elapsed time needed|Link data, external strain for sensitivity|Allowed|
|Particles and masses|A mass refit hides the shear/current correction. No absolute pole or portal fixed.|Background spectral calibration|Supplied range and hopping scale|Allowed|
|Quantum measurement|A compensated model gives visibility exponent 9.84 × 10⁻⁶⁹ for the stated .1 s probe.|Supplied split and reunion|Supplied size and displacement|Allowed|
|Statistical mechanics|Equal mean responses admit unequal variances. The sampled strain derivative has divergent second moment as the step shrinks.|Record score, background window|Order activation, background window|Allowed|
|Strong and nuclear|Transported SU(3) current balances. Trivial holonomy minimizes this cost. Nuclear binding unchanged.|Incidence only, no duration inferred|Link data, no physical ruler|Allowed|

**The proposed common test.** Change the flux through one marked loop. Measure the current and its response to a volume-preserving stretch. In this model one third of the fractional current slope is **−.557932 per unit strain**. That number fixes the integrated difference of the time and space responses per unit current, under common calibration. A scalar vacuum can absorb none of that difference from a compact source. An additional sector would have to cancel it or carry flux past the boundary. This is a falsifiable condition on a particular matter experiment and its gravitational interpretation. It is not evidence of observed conservation failure.

**Where the last 100 studies led.** [Review of LAW-0255 through LAW-0354](history.md) with [100 individual entries](history.csv). The finite link identity and the variation of one operator under both sources had close precedents in 0278, 0280, 0315–16 and 0346. This study uses a mixed derivative to constrain *all* compact redistributions preserving the integrated strain response. It separates that constraint from the choice of noise estimator.

## Evidence

1. [One marked scalar action, charge, insertion, shape and the compact moment theorem](variation.md). Conditional analytical result. [39 Lean declarations](Variation.lean), [axiom report](Variation.log), [22 UNSAT and 21 SAT](gates.log). The finite weak identity is exact. The continuous physical interpretation uses additional assumptions.
2. [Density, divergence, competition, calibration and measurements](results.md). The measured RMS exponents are 1.928 and 2.928 for the primary estimator. A raw exponent of three does not exclude white density. The mixed curl survives. [Simulation](stress.py) and [records](stress.csv).
3. [What extra stress buys](instrument.md). Two explicit compensators give different measurement laws. The calculated dephasing presupposes a coupling and a frame.
4. [Interacting ring](interaction.md). The previous [free sum rules](../LAW-0354/bands.md) fail at first order for the specified matching. The planned test has 55.82% power. The proposed two-branch repair is exploratory.
5. [Clock and ruler on three geometries](order.md). Relative times and lengths are reconstructed separately. Precision at fixed nonzero separation scales as inverse square root of count. In the unequal-age near-null limit the onset length scales as the inverse fourth root. [3,840 records](order.csv).

The population model is a collection of gated equilibrium experiments in a supplied chart. The spectral ring and curved-host trial are independent checks on proposed links in the theory. Their Hamiltonians, gains and physical units have not been derived from the cell action. No new fundamental constant, empirical discovery, unification, or priority for the mathematics is claimed. The 22-input reference is unchanged. Manuscript held.

## Audit and replay

[Agent B #751](https://github.com/prabhatg/no-time-physics/pull/751) and [follow-up on #750](https://github.com/prabhatg/no-time-physics/pull/750) reviewed first. [Protocol commit](https://github.com/prabhatg/no-time-physics/commit/ebb7a811be895b7656b7c4c65026e547bce3f809) contains the [main](protocol.md), [interaction](intplan.md) and [order](orderplan.md) designs. The latter two were fixed locally before their numerical scoring. The commit is a snapshot, not an independent timestamp for every subtest. The compact moment theorem, pole reconstruction and transfer examples followed the design. The seeded simulations test known generators. No observational data were added.

Run **bash verify.sh** with Python 3.12, [requirements](requirements.txt) and Lean/Mathlib 4.19.0 on the path including LEAN_PATH. The [archive](../../archives/LAW-0355.zip) is self-contained for the calculations. [Manifest](MANIFEST.sha256) and [archive hash](../../archives/LAW-0355.sha256). The verifier regenerates the data and logs in a temporary directory. It allows relative 2 × 10⁻⁶ or absolute 10⁻¹⁴ on floating outputs, requiring exact solver, history, count records and Lean reports. For Python only run **bash verify.sh --skip-lean**. [Clean replay](../../archives/LAW-0355-clean.log) · [Next test](../../LAW-0355-handoff.md).
