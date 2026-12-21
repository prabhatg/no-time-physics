# Can both the pitch change and the nine-tap imitation survive?

[Question from B #796](https://github.com/prabhatg/no-time-physics/pull/796) · [Plan](filtersplan.md) · [Exact and Arb checks](filters.py) · [Output](filters.log) · [Parent experiment](../LAW-0376/joint.md)

**Yes for the original records, even with reciprocal paths.** This is an indistinguishable pair with both changes at once. A physical amplitude and timing reference enables a sharper test.

## Equal tags, different geometry

Keep the early experiment fixed. In the post block transform every point and every displacing tag by

$$
 (u,v,X)\mapsto(u,qv,\sqrt q X),\qquad \epsilon\mapsto q\epsilon .
$$

Every squared separation $2\Delta u\Delta v-\|\Delta X\|^2$ is multiplied by q. The same holds for every bisection query including both crossed directions and all integer pitch labels. Time orientation, comparisons, brackets and all derived readings are identical. The actual proper interval and transverse width each acquire a factor $\sqrt q$. At q = .95 and 1.05 this gives .974679 and 1.024695. This differs from changing pitch *alone* at fixed geometry, which biases the reader by the inverse factor. The log also checks 435 pairs of a finite coasting example exactly for each sign of the change.

An observer can insert or remove other events without touching this argument about the tagged suborder. To match counts of unmarked events too, push their point process forward. In 3+1 this rescales constant local volume intensity by $q^{-2}$. The statement requires separate early and late comparisons as in 0376. An independent fixed-scale bridge, prescribed marker speed, externally guaranteed scalar pulse history, or known relation of marks to physical lengths can forbid this construction. It is not a symmetry of an arbitrary dynamical preparation. A fundamental metric and appropriately changed source and marker data are possible generators.

## Equal transfer in both directions

Use the baseline post rest array of 0376 with near length .85 and far length $.85+.8(\cos(.6)-.06\sin(.6))$. For each distinct nominal path y write $G_y(\omega)=\exp(i y\sqrt{(\omega/.88)^2-.75^2})/y$ on the outgoing branch at nonnegative frequency. Use conjugate reflection otherwise. Let the true post lengths in the rival be $\sqrt q y$. Fit a causal transfer

$$
 H_y(\omega)=e^{i\omega\sqrt q y}\sum_{j=0}^8 b_j e^{i\omega j\Delta},\qquad \Delta=.37 .
$$

Its onset equals the scaled travel time at limiting speed one. Use the same filter for the reverse direction. At zero and both signs of .36, 1.4, 5.1 and $2\pi$, match G by polynomial interpolation on the nine distinct unit-circle nodes. Conjugate symmetry and uniqueness give real coefficients. Arb verifies both lengths and both pitch shifts, with complex errors below $10^{-30}$. All measured tones, gains held the same, and all tagged order queries can therefore agree. The frequency reference is taken as given in the rest transfer stage, separate from the changed pitch. The witness allows path-dependent active gain and stored delay. It does not establish a passive energy-preserving realization. The sums of absolute tap weights are below 17 for these examples.

## What breaks the imitation?

* **Geometry.** A separate duration or width ratio standard stable to ±1% separates this paired dilation from the original even allowing errors on both models. The two intervals are disjoint for either q. To test independent perturbations, use both standards. [Elastic device](causal.md) offers a separate period count and statistical gap estimate under its common calibrations. Its gap is a static equilibrium projection. To apply it to a moving marker pair requires a controlled transfer of simultaneous positions to a rest array, a frame and calibrated offsets. The reference clock also has to be matched to the actual coasting worldline segment. Unknown transfer error belongs in the 1% budget. For a relative marker speed bounded by U, a timing offset δ alone can cost $U|\delta|$ of width. If both endpoints move and are latched separately, use the sum of their individual speed bounds times their respective timing errors. No such placement or time calibration is recovered for free.
* **Known filter grid.** At $2\pi/.37$ each filter has its DC magnitude. The parent gain-cancelling contrast is zero versus the scalar prediction .474874. Absolute contrast errors .01 leave separation. The frequency must be locked to the actual grid. An eleven-tap filter at spacing .31 mimics this additional reading as well, at the cost of absolute weight sums above 450 in the example.
* **Any nine fixed delays, exploratory.** On a single calibrated path take 19 samples $g_j=yG_y(.066j)$ for $1\le j\le19$. Sample 10 is exactly at cutoff. Build $M_{ij}=g_{1+i+j}$ for $0\le i,j<10$. Any sum of nine delayed copies with constant complex weights gives at most nine outer products, since each delay gives a geometric progression. The scalar gives full rank. This elementary exponential-sum test is independent of delay spacing. For entrywise complex error at most η, the matrix perturbation has maximum absolute row sum at most $10\eta$. Hence $10\eta\|M^{-1}\|_\infty<1$ guarantees invertibility by the geometric series. The [log](filters.log) gives radii .0067969 and .011685 for near and far. If both theoretical and fitted spectra are allowed equal errors relative to the same measurement, **.003 near and .005 far** suffice by the triangle inequality. These errors include the full source, detector and propagation calibration. A common constant gain or a common pure delay preserves rank. Arbitrary uncalibrated frequency dependence destroys the test. Near cutoff even a small frequency or mass error matters because of the square root. A relative cutoff detuning $10^{-5}$ gives a leading far-path phase or attenuation change about .005. The exact cutoff used here is a design input, not a measured fact.

For a larger finite tone list one can choose a different spacing avoiding all node collisions and again interpolate, paying one real coefficient per real datum on each distinct reciprocal path. Thus no finite set of those tones excludes an unrestricted filter bank. Neither the extra gain-calibrated sweep nor the stable reference transfer is contained in the original tagged counts. No new propagation law or fundamental clock scale is inferred.
