# Can matter change order probabilities in a way that survives an unknown gravity action?

[Sum design](content-plan.md) · [Matched test design](odds-plan.md) · [Direct sampling design](direct-plan.md) · [Field conventions](induce.md) · [Review 715](https://github.com/prabhatg/no-time-physics/pull/715)

## A comparison that removes a whole class of couplings

Each geometry is the intersection of two total orders, with events relabeled by the first rank. Let $H_j$ count comparable pairs with exactly $j$ events strictly between them. Write $C$ for the number of connected components of the undirected cover graph, $b=H_0-n+C$ for its cycle rank, and $T$ for the product of component spanning-tree counts. Integrate $S$ independent noncompact real scalars with one pin per component, normalized Gaussian measure and unit stiffness on cover edges. A compact gauge field without charges contributes $r^b$ when present, with $r=e^{-1}I_0(1)$. The resulting positive equilibrium weight is

$$w(P)=\mu(P)F(H,C,b)\,r^b T(P)^{-S/2}.$$

The base measure $\mu$ must be specified. $F$ can include any positive function of the **entire interval histogram** and the component and cycle counts. This covers all choices of linear layer coefficients, the volume coupling and the constant per gauge cycle that spoiled the [first susceptibility test](induce.md). It need not be known to the observer.

Consider the two permutations below. The ranks start at zero. One can read $H,C,b,T$ from the order alone.

|Permutation|H|C|b|T|Multiplicity in its (H,C,T) class|
|---|---|---:|---:|---:|---:|
|025413|6,2,1,0,0|1|1|4|8|
|134052|6,2,1,0,0|1|1|6|2|

Their covers have a single cycle, of length four or six. Deleting one cycle edge gives every tree. The individual probabilities at equal base weight have ratio $(3/2)^{S/2}$. Comparing **classes** instead multiplies this by four for uniform permutations. The multiplicity can be removed by dividing the observed odds with matter by the odds without matter. For this intervention, require unchanged relative prior and readout efficiency, or calibrate both. No control over the value of $F$ is needed, even if $F$ changes between preparations within the stated class. At two copies, the class odds should change from **4 to 6**. Gauge alone leaves them at 4. This predicts a change in an intrinsic graph statistic in equilibrium. Neither replica swaps nor reweighting constitute physical evolution.

[Enumeration](odds.py) finds splits in 0 of 6, 10 of 71 and 512 of 1,479 connected histogram classes for n=4,6,8. [Extreme examples](odds.log) use a second, exhaustive edge-subset tree count. At eight events the largest tree ratio is 27/12. Thus the intervention odds for the six-event pair squared must equal those for the eight-event extreme pair under the same number of copies. This second relation uses the selected extrema and is a consequence, not a fresh fit or measurement.

**Any larger size.** Prepend an increasing chain of m new first ranks. Put their second ranks above every old rank except the old maximum, which moves to the very top. Only that maximum is comparable to the new chain among old elements. Each graph gains a pendant path, preserving both tree counts. Both histograms gain exactly the intervals of a chain on m+1 elements. Thus the matched comparison exists at every n≥6. [Checks](extension.log) include 80. These examples can be very rare and need not look like a smooth spacetime.

**Surviving rival.** Multiply the geometric weight by $T^{S/2}$. The normalized scalar law conditional on each order survives unchanged, but every tree-induced population shift vanishes. This geometry term depends on more than the histogram. A coupling to cycle length alone can also break the six-event comparison. This is the main unresolved physical assumption. A regulator or local field law must justify the absolute measure. An experiment would switch the matter content while recording every attempted preparation, missing events, graph class and both class frequencies. A simulation that samples the assumed weights only checks implementation. There is no observed laboratory sample here.

## What increasing the number of fields does

[Exact enumeration](content.cpp) builds covers by scanning for successive upper records of decreasing second rank above each lower point. One grounded Laplacian determinant per graph uses fraction-free elimination with checked integer divisions. [Histogram](content.dat) columns are n, components, cycle rank, tree product, comparable pairs, quadrant count and permutation multiplicity. [Analysis](content.py) cross-checks all entries through six independently with a reachability matrix and FLINT determinants. It verifies factorial totals and the two six-event shifts. Probabilities below are rounded, and the first integer S at half is checked by 144-bit Arb comparisons.

|n|Forests / all at S=0|P(forest) S=1|S=2|S=4|S=8|First half, all / connected|
|---:|---:|---:|---:|---:|---:|---:|
|4|22 / 24|.9565|.9778|.9944|1.0000|0 / 0|
|6|379 / 720|.7319|.8614|.9662|.9980|0 / 1|
|8|7405 / 40320|.4468|.6917|.9239|.9958|2 / 2|
|10|151398 / 3628800|.2232|.5166|.8751|.9932|2 / 3|

A cover graph has no triangles by transitivity. In a cyclic component, adding one non-tree edge to a spanning tree gives a cycle of length at least four. Deleting its different edges produces at least four trees. Thus one more scalar multiplies every nonforest weight by at most 1/2, leaving forests unchanged. With field-independent base weights, forest odds at least double per copy whenever both kinds have positive mass. The [Lean](Exchange.lean) inequality forestLower checks the aggregate step given the two mass bounds. This mechanism is smooth at finite n. It does not imply a continuum phase transition. The [full table](content.log) includes connected controls, gauge-only responses and S up to 32.

## Direct field sampling at larger sizes

[Sampler](direct.cpp) · [Trace](direct.dat) · [Diagnostics](direct.py) · [Results](direct.log)

Use the warm inverse temperature from [the phase study](phase.md), ten symmetric swaps per round and alternating replica exchanges in S. The same detailed balance equations apply to the entire positive weight. Recompute tree products in log space by grounded Schur complements. An independent integer determinant, direct pair count and longest increasing subsequence calculation check 320 saved permutations. Each trace row gives n, start, round, S, comparable pairs, links, height, components, log T and cumulative round trips. Every 500th row per series adds the permutation. [Exact ten-event controls](direct.log) at zero inverse temperature miss the forest and comparability probabilities by at most .00353. The validation threshold was .03.

At n=30 each run completes 3–6 trips. The table uses four-start means with nominal 95% Student half-widths. Ratios use paired start means. The resemblance test uses [.45,.55] for the comparable fraction and [.8,1.2] for both link and height ratios. These thresholds classify finite samples only.

|S|Comparable fraction|Link ratio|Height ratio|Min ESS|Max split R-hat|Decision|
|---:|---:|---:|---:|---:|---:|---|
|0|.495 ± .004|1|1|553|1.0025|Inside|
|1|.451 ± .005|.812 ± .010|1.061 ± .005|528|1.0011|Interval crosses threshold|
|2|.325 ± .017|.593 ± .014|.983 ± .026|51.6|1.0159|Outside|
|4|.165 ± .034|.405 ± .007|.751 ± .075|10.7|1.0903|Poor mixing|
|8|.154 ± .034|.389 ± .004|.734 ± .079|7.0|1.1388|Poor mixing|

Both n=50 and n=80 have **zero complete trips** in every run. All decisions at those sizes are withheld. At 80 and eight copies the worst split R-hat is 13.17. A morphology change near two fields at n=30 deserves a second test, but even there the one-copy result is ambiguous. Neither a sharp barrier at c=1 nor a bound on physical species follows. The determinant has no established mapping to the continuum central charge. The direct experiment tests shape and leaves the tiny Liouville susceptibility unresolved.

## Independent challenge to the marked source

A mathematical reviewer supplied the connected pair 01534267 and 01453267 with index map 01423567. Replacing each point by a chain of ten preserves the isomorphism. [All pairs checked](content.py) at 80 events give identical intrinsic order and field weights but the supplied realizations have median-quadrant counts 30 and 20. The [marked source](induce.md) gives amplitudes .432176 and 0, and relative Liouville weight 1.048830 at c=.975. The supplied realization is essential. The matched population statistic above survives this relabeling.

At zero inverse temperature, the first half of a permutation is a uniform subset, hence $P(k)=\binom{n/2}{k}^2/\binom{n}{n/2}$. The exact finite sums evaluated numerically in [content.log](content.log) give shifts .000260244, .000091022 and .000035083 at n=30,50,80 for the one-mode reference. These agree with the earlier diagnostic intervals. They do not cure undersampling of graph weights at positive inverse temperature.

## Local rival and a stronger comparison after independent review

A reviewer found a local term that spoils the first prediction. Let $D=\sum_v(\deg v)^2$ in the undirected cover. Switch on an extra weight $\exp(\lambda D)$ with the two scalars. The T=4 class at six events splits equally between D=28 and 30, while the T=6 class has D=24. Thus the new odds would be $3(e^{4\lambda}+e^{6\lambda})$ instead of 6. This term is local on the graph and invisible to fixed-geometry field calibration.

We therefore also matched the **multiset of pairs of outgoing and incoming cover degrees**, allowing any function of that multiset in F. [Enumeration](degree.py) is exploratory, restricted to connected permutations with at most 14 comparable pairs. It counts trees by exhaustive edge deletion. The [checked pairs](degree.log) below each have equal multiplicities on the two sides in their respective matched cells. The conditional comparison uses only the indicated tree values, excluding other values in that cell.

|First and second representatives|H, trailing zeros omitted|Trees|Odds without and with two scalars|
|---|---|---|---|
|410352 and 315024|6,2|4 and 5|1 → 5/4|
|50476213 and 46072513, independent reviewer|9,2,1|16 and 23|1 → 23/16|
|56104732 and 52607413|9,3|12 and 21|1 → 7/4|

In the first and last rows the maximum of the second ranking is a sink with two incoming covers in both representatives. The pendant-chain construction changes its degree in the same way on both sides. Thus these **individual** matched ratios extend to arbitrarily many events, without assuming equal class multiplicities at the new size. The tree-canceling rival still works. Correlations between neighboring degrees and counts of larger suborders are further possible confounders. Test these before attaching a physical interpretation to the comparison.
