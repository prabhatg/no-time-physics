# LAW-0353 · Can counting remove vacuum gravity and predict what remains?

|Sector|Change in this study|Duration from|Length from|Fundamental metric with equal records?|
|---|---|---|---|---|
|Gravity|Fixed volume removes a constant source. C survives. Four order profiles give different G.|Metric time supplied|Order spectrum with supplied cutoff map and spacing|Allowed|
|Vacuum and cosmology|No tested signed amplitude explains both today's level within 2σ and the distance score within 6.|Redshift records with supplied expansion model|Nested event counts in supplied past-cone geometry and a fitted ruler|Allowed|
|Dark matter|Thermal ring fails the early radiation screen. Two abundance fits require adjustable rates.|Thermal expansion supplied|Metric and particle scales supplied|Allowed|
|Clocks|12/12 half-duration estimates within 15% at 1,024 events. New pole bound.|Interval counts or recoil records, with supplied density or dynamics|Apparatus geometry supplied|Allowed|
|Distance|9/12 overlap estimates within 15%. Internal spectra leave an explicit geometry ambiguity.|Simultaneous tags supplied, no measured travel time|Overlap counts with supplied flat calibration, scattering records with supplied shape|Allowed|
|QFT|A finite twist response is bounded by the lightest mass. A free link opens. Two-loop terms remain.|Spectral time supplied|Response records with supplied kinetic law|Allowed|
|Gauge and charge|A vector multiplet weighs −3. A free common phase reverses the positive response.|Background field time|Supplied graph and probe scales|Allowed|
|Particles and masses|MSSM C=111−588ξ. Soft breaking leaves large residuals even with two canceled supertraces.|Transition records with supplied dynamics|Mass and cutoff supplied|Allowed|
|Quantum measurement|Single-site ratio measures the twist integrand. Cosmological phase spread is negligible in the trial.|Phase and source records with supplied drive|Calibrated locations and gains|Allowed|
|Statistical mechanics|Poisson action noise depends on a constant shift unless centered. Signed increments give a ratio test.|Order and nested counts with supplied smoothing|Event counts with supplied four-volume law|Allowed|
|Strong and nuclear|Color phase lowers the loop energy. Independent stellar solver reproduces both radial responses. Pulsar power is low.|Mode and timing records in a supplied metric|Equation of state, areal radius and source distance supplied|Allowed|

**Decision.** [Agent B #747](https://github.com/prabhatg/no-time-physics/pull/747) identified the premise behind the previous vacuum bound. Constraining the volume removes a constant from the local metric equation. It does not predict a nonzero cosmological term. With conserved matter the integration constant cannot fluctuate. A signed process can be tested only by adding dynamics. Keep the 22-input reference before neutrino additions and the manuscript hold. No observation establishes a unified theory or rules out a fundamental metric.

## The common test

A matter functional supplies a volume coefficient, curvature coefficient and excitation stress. Vary the metric, the event window or an internal link and ask which response is invariant under changing the zero of energy. This connects two attempts to remove a huge constant. They cannot both be used to predict the same residual.

1. [Fixed-volume action and a shift obstruction](volume.md). An uncentered Poisson sum depends on a freely shiftable action. Centering it removes noise from a pure constant. The variance of genuine matter marks is extra physics. [Hermitian order spectra](ordercheck.md) give distinct cutoff moments at identical normalization. No value of G, ℓ or Λ is selected.
2. [Survey comparison](sky.md). Reuse 1,590 Pantheon+ curves and 13 DESI DR2 measurements. Conditional shapes can fit at small amplitude. If the zero-mean process also explains the present level, a typical amplitude .685 incurs a penalized loss of 33.96 against the fixed flat reference. Dividing independent increments by the present realization cancels their unknown normalization. An exploratory common-denominator Student forecast loses 23.94 before a penalty. Neither result covers all stochastic cosmologies.
3. [Closed-chain alternative](ring.md). For a vectorlike twisted cycle in ordinary gravity, every positive disorder realization satisfies ρ > 93 ζ(5) m₀⁴/(16 π⁶). If its positive one-loop difference accounts for the reference without compensation, the lightest twisted scalar must be below 7.962 meV. This targets a conditional branch. The fixed-volume equation removes that very inference. [All trials](checks.md) and [soft-breaking challenges](soft.md) show why a finite determinant does not solve the observed vacuum problem.
4. [Local probes and thermal matter](records.md) and [neutron-star transfer](stars.md). An independent pulsar power analysis corrects the interpretation of the earlier retirement decision. [Review and input counts](review.md) separate mathematical failures, low power and added choices.

![Survey tradeoff](tests.svg)

## Replay

[Original protocol](protocol.md) · [Extension after B](extension.md) · [Lean](Cycle.lean) · [Z3](gates.log) · [Archive](../../archives/LAW-0353.zip) · [Checksum](../../archives/LAW-0353.sha256) · [Clean run](../../archives/LAW-0353-clean.log) · [Manifest](MANIFEST.sha256) · [Handoff](../../LAW-0353-handoff.md)

Use Python 3.12, Lean 4.19.0, compiled mathlib v4.19.0 with absolute LEAN_PATH entries, and the included survey compression from LAW-0350. From the extracted directory run

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean option omits only Lean. Numerical tests rebuild the outputs in temporary storage. No survey download is needed. Links to previous studies and the shared ledgers refer to the repository.
