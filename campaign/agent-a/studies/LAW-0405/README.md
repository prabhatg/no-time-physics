|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Control. Multiplying the 0379 recoil phase by 1+t divides inferred gravity by 1+t. Compare two species with a common source.|Pulse interval|Source and optical geometry|
|Vacuum and cosmology|Control. A common multiplicative change of both action readings at one epoch cancels. Only differential drift survives.|Matched epochs|Shared standard|
|Dark matter|Control. Relative motion cancels a common acceleration. A differential kick is degenerate with a source bias at one setting.|Integration time|Separated trajectories|
|Clocks|Moved. Rank-deficient exchanges allow a second energy weight. Commensurate phase samples retain a whole-cycle ambiguity.|External duration|Local contact|
|Distance|Moved. A free baseline gain rescales the velocity integral. A phase-derived velocity imposes unity.|Flight timing|Independent trajectory required|
|QFT|Moved. A common boost with a frame-independent diagonal conversion enforces equality within a species. A medium weakens the premise.|Phase frequency|Translation wave vector|
|Gauge and charge|Control. Kinetic momentum is invariant under a gauge shift. Canonical endpoint kicks alone fail.|Pulse phase|Optical path|
|Particles and masses|Moved. AME2026 masses change the old Cs/Rb log contrast by about .0014 ppb at printed centres.|Frequency standard|Recoil grating|
|Quantum measurement|Moved. Ignoring the recoiling partner can fake 1 ppb. Measuring its velocity removes this term.|Source spectroscopy|Two paths|
|Statistical mechanics|Moved. Four crossed cells at .20 ppb give .985 power for a species mean and .705 for the interaction.|Repetition schedule|Apparatus assignment|
|Strong and nuclear|Moved. The mass ratio contributes .0935 ppb under the released covariance. Test ion binding corrections and shared references.|Trap frequencies|Calibrated mass chain|

# LAW-0405 · Does a common exchange force one quantum of action?

**Decision • close at the identifiability test.** A common spacetime boost can equate the action inferred from momentum with that inferred from energy. Extending the result between species requires enough independent mechanical exchanges or an equivalent additional law. A connected interaction alone fails. Published atom recoil data cannot isolate that equality. The useful output is an experiment that could expose a false positive.

[Question after 404 studies](../../direction-0404/recoil.md) · [Public prediction before the mass update](https://github.com/prabhatg/no-time-physics/commit/f5ce3c40a5be02f067f573026d95daa4e34f7ffb) · [Tests and ledger](parameters.md) · [Agent B brief](../../LAW-0405-handoff.md)

## What changes the answer

Write the mechanical conversions as $dp=\kappa_p\,dk$ and $dE=\kappa_E\,d\omega$. Keep both free. For n ports with additive signed transfers, the conversions across ports are forced equal exactly when the exchange rows span the n−1 dimensional zero-sum space. A finite four-mode contact has **complete transfer** between allowed pairs of states yet conserves nonuniform weights (1,2,3,4). A third independent exchange breaks that assignment. A common boost with the same diagonal conversion in both frames then connects energy and momentum. [Derivation, finite precision and literature](theorems.md).

The operational challenge is harder. If velocity comes from the same wave phase by differentiation, integration simply recovers the phase difference. Even when velocity is measured independently, omitting a moving partner of mass M generates an apparent ratio $1+m/M$ with perfectly universal action. The relative velocity removes this term in the two-body model. A real instrument must also close the energy and momentum budget of the light, source, support and readout. Two independent challenges led to these revisions. See [support recoil](support.md) and [pulse conventions and phase degeneracy](metrology.md). They are preparatory reviews, separate from the requested Agent B review.

![LAW-0405. Historical recoil contrast, crossed measurements and their power.](results.svg)

## What the existing data decide

* **Mass sensitivity passes.** Using AME2026 with its covariance, the Cs/Rb log contrast is +2.3324 ± .4342 ppb under the nominal independence assumptions. Its central shift from the historical inputs is +.00137 ppb. Printed mass precision leaves the sign of that shift unresolved. Even the conservative printing allowance stays inside the predeclared .4343 ppb limit. The old inconsistency survives.
* **Attribution fails.** Conventional quadratic recoil constrains a combination proportional to $\kappa_p^2/(m\kappa_E)$. A species offset and an apparatus offset are also observationally identical with only two diagonal species–apparatus cells. Equal matched priors give an evidence ratio of **1 in either direction**. No fit of a varying quantum of action is warranted.
* **A design that could fail.** Measure both atoms in both apparatuses. At .20 ppb independent precision per cell the proposed design has 98.48% power for a 1 ppb mean species difference under the stated systematic budget, but only 70.54% for a 1 ppb interaction. Require ≤.15425 ppb per cell for 90% interaction power at two-sided 5% size. Even a successful crossing leaves species-common calibration errors. It cannot replace the independent mechanical measurement.

[Sources, assumptions, normalized evidence and forecasts](measurement.md) · [Mass arithmetic](mass.log) · [Power](power.log) · [Finite model](exchange.log) · [Adversarial cases](controls.log)

Seven rows moved and four were controls. Only the atomic input update used new published numbers. No separate empirical claims for all eleven sectors. Neither time nor distance emerged from these records. The portfolio remains **15 supplied, 20 inclusive, one earlier conditional result, zero unconditional derivations**. Preserve the three standing locks and the manuscript hold. No follow-on study is presumed.

## Replay

Use [the archive](../../archives/LAW-0405.zip) with [its digest](../../archives/LAW-0405.sha256) or this directory. Verify the zip from its containing directory, unpack it and enter LAW-0405. Install [requirements.txt](requirements.txt) in a fresh Python 3.12 environment. With Lean and Mathlib v4.19.0 available on LEAN_PATH, run `bash verify.sh`. The [workflow](../../../../.github/workflows/law-0405-check.yml) gives the exact environment. For a local numerical and Z3 replay only use `bash verify.sh --skip-lean`. The script checks [the manifest](MANIFEST.sha256), [13 Lean identities](Work.lean), 22 Z3 cases, finite matrices, decimal and Arb arithmetic, power simulation and SVG by exact comparison. [Clean replay](../../archives/LAW-0405-clean.log). Source extraction is separate from the offline replay. The larger analytic implications are explicitly scoped in the theorem notes.
