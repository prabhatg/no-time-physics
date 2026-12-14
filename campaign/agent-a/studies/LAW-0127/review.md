# Adversarial review

Two independent AI reviewers received the graph, B-controlled rotation, meter and resource boundaries before author scoring. The mathematical reviewer derived the conditional probabilities and evaluated the nominal graph in transverse modes. The physical reviewer attacked source identity, phase calibration and reuse. Both sent results around the freeze and before the author ran the evaluators. This is shared-context internal review, with no blind or external replication claimed. The [design](protocol.md) precedes author scoring. The optimal arbitrary-instrument analysis, numerical calibration attacks, mixed-leg decision, singular limit and reuse formulas are exploratory.

## Which source is identifiable?

**Hidden-unitary theorem.** Suppose a unitary W maps the ready state of one device to the other, intertwines the generators, and commutes with all accessible interventions, including instruments implemented with fresh identical visible ancillas. Then every adaptive visible record has the same distribution. For each outcome history, push W through the product of conditional propagators and instrument operators. The final squared norm is unchanged. Induction works because the same history selects the same next control. Mixed inputs follow by purification or linearity. This covers externally timed tests too if both devices receive the same schedule. The [Lean proof](Port.lean) checks the abstract action and history induction, with the quantum intertwining supplied analytically.

1. With the port closed, swap the logical two-level pair with an idle degenerate tag initially in the same logical state. The physical pair has constant total J and stays in its one-excitation sector. A rotation of the tag instead of the pair is unobservable to instruments restricted to the other systems. When a certified dump meter is added, the idle pair gives only the pointer's false-positive rate .1. A meter wired to the tag can mimic the nominal pointer perfectly while the dump stays empty. Calibrate the very same wire on known physical charges.
2. Even a certified dump is insufficient to name an unobserved feed. Give both devices two identical charged feeds and one empty dump. In the two-excitation sector either rotate the empty site between D and F or between D and F′. The feed permutation fixes the launch, commutes with the D meter and interchanges the generators. On S the named F empties with probability q in one device and zero in the other. [Three-cell check](readings.py) tests both rotations including the swap. With a certified isolated two-cell sector the complementary charge follows by conservation. That isolation is a separate assumption.
3. Even metering both endpoints need not settle the microscopic route. At a branch with changes in rotor, worker, feed and dump equal to $(-1,+1,-1,+1)J$, allowed bookkeeping flows from rotor to worker, rotor to dump, feed to worker and feed to dump are $(1-a,a,a,1-a)J$, $0\le a\le1$. [Z3 endpoints](solver.log) demonstrate the ambiguity. The simultaneous exchange Hamiltonian supplies no unique pairwise current decomposition. An instrument resolving an actual intermediate state requires a new physical interaction.

## Same calibration, opposite answer

Let $U=AB,W=BD$ for signed D. Knowing only $E[U]=c,E[W]=1/2$ permits $c-1/2\le E[AD]\le c+1/2$. This follows by keeping all four joint probabilities nonnegative. Each endpoint is attainable by making one appropriate cell zero and drawing B independently fair before forming A and D. [Lean](Bounds.lean) checks the inequality. [Z3](solver.py) constructs both endpoints at the rational calibration .291. Such arbitrary correlations need not follow from the specified ladder and pure rotation.

The physical reviewer found a stricter attack with the original ladder and no access to A. Let the brake consult the already present product Z as well as B. Since $P(Z=+)=17/25$, set

$$P(D=B\mid B,Z=+)=43/68,\qquad P(D=B\mid B,Z=-)=1.$$

Implement these probabilities as controlled real rotations. B is fair at either Z. The two measured B-specific rates are unchanged since $(17/25)(43/68)+8/25=3/4$. But $E[AD]=-0.14V$ follows from $E[AB|Z]=VZ$. For k=.8 the meter agrees only **45.4695%** of the time. Reversing A now wins.

The first attack changes R dump occupancy to .1264706. A second change restores even that check. Add a phase on the occupied dump at the meter with $\cos\phi=113/129$. The R average is now $(43/136)(1-.6\cos\phi)=.15$. This costs an additional hidden control and phase, and leaves ordinary pointer and charge-basis calibration intact. [Computed cases](rivals.csv) show both failures. The retained joint fraction $P(B=D,Z=+)$ on S is .43 instead of .51. Measure the sign product on matched calibration runs. A separate signed interference calibration can also reject this construction. Even perfect tag stratification would leave the hidden feed permutation intact.

## Objections, tests and disposition

| Challenge | Result and boundary |
|---|---|
| Can the pointer supply its own target? | A deliberately illicit A-controlled brake gives 70% forecast agreement. It changes BD calibration. A reversed forecast and independently selected B input test for steering. Neither alone excludes dormant hidden controls. |
| Does the verdict imply a present displacement? | No. [Explicit reversible flag](readings.py) remains valid on R. A torque-free fake R entrance can return with weight .753205 and zero task. A remote present-state witness costs a new coupling. |
| Does charge calibration determine disturbance? | No. Flipping the pointer branch phase changes the R dump probability from .15 to .60. A post-write flip can even exchange the S populations while preserving pointer data. Check both basis survival and coherent overlap. |
| Can optimal feedback evade the 15% floor? | Yes, by changing the charge populations. The [two sharp bounds](disturbance.md) have different premises. The mathematical reviewer also audited the geometric proof. |
| Does the control know a clock? | No clock input occurs on an edge. The launch and spatial ordering are supplied. A stationary preparation can mimic dephased records, so these records alone cannot establish the direction of the past. |
| Is a small junction defect harmless? | No. The [exact subspace analysis](limits.md) finds a discontinuity in the infinite average. Finite-parameter readings remain continuous. |
| Can the device be repeated without reinitialization? | No such result. The [reuse calculation](physics.md) destroys the second advantage after an S handoff. Different arrival spacings translate independent tensor copies. Overlap at a shared saturable brake creates an additional dark mode. |
| Can the source be inferred from motion, charge and weak stationary fields? | Only within verified boundaries. Unseen identical feeds remain exchangeable if the measured fields are insensitive to their placement. Spatially resolved energy or field measurements can violate that symmetry. |

The strongest physical test is to stratify by the actual tag product, exchange the feed identities under independent monitoring, reverse the sign policy and measure the dump, marker, pointer and verdict jointly. At fixed B and fixed input charge, any residual dependence on the predictor's policy or on Z rejects the isolated B-controlled transfer. Such a laboratory instrument has yet to be built.
