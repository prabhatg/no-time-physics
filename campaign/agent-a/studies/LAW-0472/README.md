|Sector|Result or failure test|Time|Distance|
|---|---|---|---|
|Gravity|No coupling derived. Compare phase and weight for equal-energy preparations with different wirings.|Lab clock given|Metric supplied|
|Cosmology|A history with common memory differs from independent resets. Test stability across batches before extrapolating.|Batch index given|No cosmic scale|
|Dark matter|The closed charge-survival proposal stays closed. Check charge exported to the bath.|Exposure given|Profile given|
|Clocks|A reusable order is constrained. Reverse the readout schedule and look for a changed score.|Order tested, rate given|Station isolation given|
|Distance|Change baseline at fixed settings. A delay dependence exposes an implementation input.|Timing gates given|Baseline given|
|QFT|A finite-dimensional process test distinguishes products from correlated uses. Try a coherent shared control.|Ports and slots specified|No field locality derived|
|Gauge and charge|Flags require a physical encoding. Measure lost and returned charge including control ports.|Gate ordering supplied|Modes given|
|Particles and masses|Compare equal-energy path and internal-state encodings. A changed score challenges carrier independence.|Phase scale given|Trap layout given|
|Measurement|Private references allow a two-use counterexample. Clamp them and repeat the feedback test.|Record commitment assumed|Wiring given|
|Statistical mechanics|Bound the score against jointly accessible copy count. Check drift after unused-slot operations.|Counting supplied|No ruler inferred|
|Strong and nuclear|Repeat the reference intervention on nuclear spins. Check for bath-induced correlations.|Pulse schedule given|Sample supplied|

# LAW-0472 · Does repeatability force causal order?

**Two correlated uses can beat the causal score. Unlimited joint reuse forces a mixture of fixed orders under the assumptions below.** The result for *independent* tensor powers was already given by [Lin Tao, December 2026](https://hexagonmath.org/pdf/2612.03659v1). This study addresses correlated uses. It gives an exact two-use example, a quantitative bound for many uses, and a separate argument using exchangeability. No physical violation has been observed.

[Original test](gate.md) · [Review #1001](https://github.com/prabhatg/no-time-physics/pull/1001) · [Addendum](addendum.md) · [Prior work](prior.md) · [Two uses](two.md) · [Many uses](many.md) · [Noise and products](noise.md) · [Laboratory](lab.md)

## What the third record tells us

A site has a setting, a private reference bit and an incoming binary flag. At most one of three flags is raised. Keep the complete one-site and two-site distributions of the ordinary shared random source from [LAW-0471](../LAW-0471/README.md). Release the former one-parameter noise assumption. Open all three records together and score three equally likely logical settings. Each has exactly one 1. A correct flag points to the cyclic successor of that 1.

|Test|Largest mean success on these three settings|
|---|---:|
|Adaptive causal strategy with prior references|2/3|
|Two correlated uses with local reference controls, no dependence of a flag on its own logical setting|64/91|
|Two correlated uses with arbitrary local termination of the other slot|**7/10**|
|Same termination test with references required to remain exogenous under joint feedback|2/3|
|Every logical input in the other slot separately calibrated, private references|2/3|

The last two rows are bounds for this statistic. They do not prove inclusion of the whole two-use family in the causal set. The 70% result is **conditional**. Its references are independent for open settings. They cannot be fixed independently in advance under every possible joint intervention. Clamping both reference words to zero makes one feedback test sum to 61/60. This exposes a physical limitation that ordinary calibration misses. The score differs from the 75% all-settings game of LAW-0471.

![Scores for joint use and the many-use upper bound](limits.svg)

## Three complementary models

1. **Directed graphs.** For deterministic classical ports, activate one dependence per copy. A directed cycle becomes a contradiction after closing one wire with a sign reversal. Out of 4,096 candidate three-site binary tables, 744 work once. Of these, 488 work at every independent power and 256 fail at two. Four-site systems permit a shortest cycle of three.
2. **Convex geometry.** Integer certificates establish the table above. A separate direct calculation checks 117,649 combinations spanning every joint operation, plus all 4,096 ways to terminate the unused experiment locally. Independent products, stable marginals and correlated copies impose distinct requirements.
3. **Probability and harmonic analysis.** For N jointly controllable slots, correlations between slots may be arbitrary. The mean success obeys
$$
p_N\le\min\left(1,\frac23+\frac{18.518868}{3\sqrt N}\right).
$$
A persistent score of 70% is impossible by **34,295** slots. This loose bound does not establish the first failing N. A separate infinite-extension argument gives a convex mixture of fixed orders at the raw process level. This is stronger than recovering one inequality. It need not select a unique order from run to run.

## Physical conclusion

One interpretation is that the number of freely connectable experiments limits departures from ordinary causal statistics. The mechanism is normalization under feedback. Interactions restricted by a schedule evade the test. A conventional computer that sees the settings before returning flags can reproduce the table. The experiment needs independent verification of event boundaries before it could test a fundamental causal claim.

**Time.** An order compatible with the processes is constrained. The analysis supplies input and output roles, the identities of laboratories and the allowed interventions. No irreversible growth, past boundary, duration, clock frequency or thermodynamic arrow follows. Reversible exchanges remain possible.

**Distance.** The same algebra is insensitive to the drawing of the network. No dimension, speed, metric interval or gravitational backreaction follows. A fundamental spacetime with extended laboratory operations remains possible for every sector above.

**Parameter accounting.** No fitted physical constants, no unconditional dimensionless physical predictions. The matched family supplies two fair preparation probabilities and a uniform four-pattern comparison source. The three-port incidence, cyclic orientation, binary alphabets, reference mask, exclusion, unrestricted operations and calibration convention are supplied. The fixed-mean logical family has nine free real coordinates before positivity when own dependence is excluded and twelve when allowed. The linear programs optimize those coordinates rather than fitting data. Noise fractions, control costs, test sizes and timing margins are design choices. The score ceilings, combinatorial counts and finite bound are conditional deductions. No value of Planck's constant, c or G is inferred. The manuscript stays on hold.

## Reproduction

[Checks and limitations](replay.md) · [Lean](Work.lean) · [Axiom reports](Work.log) · [Z3 enumeration](deterministic.log) · [Exact programs](certify.log) · [Direct checks](audit.log) · [Design numbers](design.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51613533040)

Use Python 3.12 with the [pinned environment](requirements.txt). Run `bash verify.sh --skip-lean` from the extracted study. To include the proofs, run without the option in a Lean and Mathlib 4.19.0 environment.
