|Sector|Result and test that can fail|Time|Distance|
|---|---|---|---|
|Gravity|Two optimal kernels give different information geometry. Test any inferred curvature against a common free-fall probe.|External clock|Metric supplied|
|Cosmology|A finite block need not belong to one infinite family. Compare old marginals after increasing the block size.|Batch count only|No cosmic scale|
|Dark matter|No abundance mechanism. Retain the earlier independent test of charge leakage.|Exposure supplied|Reservoir profile supplied|
|Clocks|Commit flags before settings and compare with delayed flags. A causal inequality depends on this order.|Order tested, rate given|Lab isolation supplied|
|Distance|Change propagation delay at fixed kernel. Compare independent ranging with the probability distance.|Delay standard supplied|Layout supplied|
|QFT|Classical diagonal processes suffice. Compare with a coherent instrument at the same open probabilities.|Port roles specified|No continuum derived|
|Gauge and charge|A flag labels a return. Count total excitation and pump work across ports.|Gate schedule given|Integration surface given|
|Particles and masses|Repeat the same table with different degenerate encodings. Test for carrier dependence.|Frequency calibration supplied|Trap scale supplied|
|Measurement|Three slots erase the original violation. A second statistic separates incoming flags from delayed reports.|Commitment externally audited|Wiring supplied|
|Statistical mechanics|A hidden exceptional exchange gives a positive gap at each finite size. Test the predicted change on rebuilding the block.|Slot counts|No length calibration|
|Strong and nuclear|Use nuclear-spin memory as a control for unwanted inter-slot correlations. No nuclear force predicted.|Pulse schedule given|Sample supplied|

# LAW-0473 · Three exchanges close one test and leave another open

**Three jointly controllable uses force the original score down to 2/3. They do not force a causal process.** A second test reaches **11/15** with the same three binary laboratories, even when the references are fixed in advance. The separation requires flags to be incoming records committed before the local choice. If each lab may delay its flag until after that choice, an ordinary mixture of fixed orders reproduces the example's single-use table.

This is a mathematical result about correlated extensions. The one-use junction and the failure of unrestricted products are prior work. No physical source of the proposed process is known. The same statistics do not select spatial dimension, distance or a clock.

[Initial hypothesis](gate.md) · [Dimension protocol](dimension-gate.md) · [Agent B #1003](https://github.com/prabhatg/no-time-physics/pull/1003) · [Review and prior work](review.md) · [Certificates](proof.md) · [Finite model](finite.md) · [Geometry](geometry.md) · [Experiment](lab.md)

![Conditional success probabilities at one to eight jointly accessible slots and two different response graphs](results.svg)

## Two different questions

A slot is one three-lab experiment. Each lab has a binary setting and a binary incoming flag. At most one flag is raised per slot. Each site also receives one reference bit. Logical inputs are raw settings flipped by the parity of the other two references. Open choices and references are fair and independent. In the calibration experiment even the complete two-site records agree with an ordinary source selecting none, A, B or C uniformly. The source of a possible distinction lies in the joint three-site response.

**Joint access is an assumption.** Each laboratory may use all its own slots in one arbitrary stochastic operation. Removing slots means feeding their ports arbitrary local operations and discarding their records. The retained experiment must keep its probabilities. A sequence of laboratory trials with a prescribed schedule need not meet these requirements.

|Test and access rule|Two slots|Three slots|
|---|---:|---:|
|Original, private references, remove all but one jointly|7/10|2/3|
|Original, references held fixed under feedback|2/3|2/3|
|Majority, fixed references, any subset removable|7/9|11/15|

* **Original test.** On inputs 100, 010, 001 the required flags are B, C, A respectively. This was the precommitted endpoint. The three-slot result also holds under the stronger requirement of preserving the whole two-slot table after removing one.
* **Majority test.** On any of the six nonuniform words, win when the raised flag is at one of the two sites with the majority bit. For example, on 100 either B or C wins. This test emerged during the search for a counterexample to the stronger fixed-order claim. It is exploratory. With incoming flags the bound is 2/3 even if the first laboratory can decide who comes next.

## A finite resource model

Build a block of N slots using a shared hidden draw. Either the same site listens to its two partners across the block, or exactly one slot runs a parity-sensitive junction while the others return constant flags sampled beforehand. Matching the probability of no flag fixes the mixing weight. The [construction](finite.md) gives

$$
p_N=\frac{4N-1}{3(2N-1)}
    =\frac23+\frac{1}{3(2N-1)} .
$$

**The second score exceeds 2/3 at every finite N.** Exact upper certificates establish optimality for N from 1 through 8 under the subset-removal assumptions. Beyond eight this is an attained lower bound. The source is rebuilt for each N. Removing a slot from a prepared block preserves its existing marginal, whereas building a smaller block changes the marginal. There is no single fixed noncausal marginal extended to infinity. This distinction reconciles the result with [LAW-0472](../LAW-0472/many.md).

## Emergence decision

**Order.** A score at the causal ceiling does not establish a causal decomposition. The second test rejects such a decomposition for the incoming process at three uses. It does not establish a failure of spacetime causality in a device with delayed readout.

**Clock.** A common setting bias and its negative can be indistinguishable. No elapsed time, direction of evolution, frequency or entropy production follows from the slot count.

**Dimension and distance.** The rank test failed. Nine reusable star networks produce Fisher ranks from 2 to 12. Even at three sites, two optimal kernels have different ranks and different simplicial homology. A controller on a fixed background reproduces the record statistics. We stop the spatial inference here. The figure shows probability graphs, not physical coordinates. No metric signature, quantum of action, field equation or gravity claim follows.

**Accounting.** No measured data, fitted physical constants or unconditional numerical constants derived. Two fairness inputs (1/2 each), one independent uniform-pattern target (1/4 by symmetry), cyclic mask, exclusive flag alphabet and simultaneous access are inputs. The matched one-slot family without dependence on the local setting has nine free response coordinates before positivity. The finite candidate fixes a mixing fraction conditional on two chosen mechanisms and the empty-flag target. Thresholds, priors, dimension estimators and device budgets are design choices. The manuscript remains on hold.

[Replay instructions](replay.md) · [20 Lean reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51620272903) · [Z3 and integer bounds](gate.log) · [Direct response checks](counter.log) · [Eight sizes](hierarchy.log) · [Timing rival](rawcontrol.log) · [Geometry and power](geometry.log) · [Additional tests](design.log)
