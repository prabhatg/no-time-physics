# Two observables from one tagged order

[Forecast](orderplan.md) · [Reader and blind synthetic generator](order.py) · [All outcomes](order.log) · [Recoil rival](../LAW-0372/range.md)

The earlier range reviewer designed this independent instrument. The inputs are event tags, causal comparisons and an independent random split of untagged events. The reader receives **no coordinates, clock rates, lengths, particle speeds, density or spacing calibration**. It does assume the 3+1 flat interval law. A homogeneous fundamental metric sampled by the same rule has exactly these statistics. This is conditional reconstruction of relative quantities, with no test of absolute units or proof of fundamental emergence.

## Observation

Each of two blocks has a tagged chain of two successive clock intervals X,Y, followed by five anchors $P_0\prec\dots\prec P_4$. The end of Y is $P_0$. Two incomparable tags A,B are above every anchor. All events of the first block precede the second. Observe the union of open intervals in each block, excluding tags from counts. Compare blocks after their records are available to a common future observer. Which sets are clocks, which are endpoints and which anchors to use are supplied by the preparation. Anonymous discovery of these roles is open. These are past observations, with **no forecast of a future switch**. The time test uses two controlled tick spans, and the spatial test targets the spacelike interval between the marked endpoints. In the hidden preparation this is the straight simultaneous baseline. A detour at fixed endpoints or an unmarked detector delay does not change that invariant.

**Duration.** A timelike diamond of proper duration τ has mean count $n\tau^4$ where $n=\pi\rho/24$ in the generator's units. Compute the fourth root of the Y/X count ratio in each block. Divide the second answer by the first. No spacelike data enter. A 200 ppm faster Y makes this ratio $1/1.0002$ if X is stable. This distinguishes a rate change in the tagged clock, with no prediction about instrumental drift that leaves both tick boundaries fixed.

**Distance.** Use signature +−−−. Let $S_{ij}=\sqrt{N_{ij}}$ estimate signed squared timelike separation times $\sqrt n$. The reader estimates
$$
 G_{ij}=\frac{S_{0i}+S_{0j}-S_{ij}}2,\qquad
 b_i=\frac{S_{0A}-S_{0B}-S_{iA}+S_{iB}}2,\qquad i,j=1,\ldots,4 .
$$
At population volumes these are the scaled Gram matrix of $P_i-P_0$ and its inner products with $A-B$. Hence $D=\sqrt{-b^T G^{-1} b}$ recovers the spacelike magnitude multiplied by $n^{1/4}$. There is no count for A to B. The primary test uses D divided by the fourth root of the X count within each block, then compares blocks. The separate, exploratory raw ratio $D_2/D_1$ uses **no clock counts** and requires the same spatial intensity across blocks. In both versions timelike *order intervals* are used. No measured time of flight enters. Empty required counts, a minimum absolute eigenvalue no larger than 10⁻¹² times the largest, wrong inertia or a nonspacelike answer invalidate that reading. Only the estimator under its flat-volume assumptions is tested.

The use of causal separations to reconstruct spacelike geometry has direct precedents, especially [Hu, Meyer and Meyer (2026)](https://arxiv.org/abs/2601.03280) with timelike simplices and [Johnston (2025)](https://arxiv.org/abs/2502.09701) with distance embedding. The specific tests here concern shared-count covariance, hidden labels, clock and ruler separation, and how the [0372](../LAW-0372/range.md) ambiguity reappears under a changed counting law. No priority claim is made.

## Exact shared-order statistics

Split untagged events in the anchor region by independent fair coins. Use one color along the chain ending at A and the other along the chain ending at B. Count both together for the shared anchor intervals, and double each single-color endpoint count before extracting its square root. The coins carry no metric information. This sacrifices efficiency but makes the two chain populations independent conditional on the tags. Within each chain the many overlapping count variables are **not independent**.

For chain tags indexed in increasing order let $V_{ij}$ be the interval volume, zero when $i\ge j$. Each untagged event in the outer interval has a latest preceding tag i and an earliest subsequent tag j. Its disjoint cell has volume
$$ V_{ij}-V_{i+1,j}-V_{i,j-1}+V_{i+1,j-1} .$$
Poisson counts in these cells at intensity ρ/2, summed over the cells inside each interval, generate the exact joint count law for that color. The clock diamonds are disjoint from the anchor region and each other. A separate 200000-point direct cloud in a boosted outer diamond checked all 15 chain fractions by actual point comparisons. Maximum absolute discrepancy was .001201 against a .006 threshold. Sampling compressed cell counts is essential for cost. At the highest budget a single unit-duration interval has mean 16777216, and a five-unit interval would contain about ten billion events. The simulation does not materialize these complete orders or charge a physical observer for enumerating them.

## Blind tests

Use [the fixed dimensions, seed and gates](orderplan.md). Labels are balanced and shuffled, with 4096 independent geometries per class per budget. The decoder sees only counts. It issues the ratios and classifications before the scorer compares to generated truth. This is software separation on synthetic data, without an external blind experimental team. Time and distance passes each require the correct class and errors below .0001 and .005 respectively. All missing outcomes remain in the denominators.

|Unit mean|Time passes|Length in X units|Joint passes|Clock-free length, exploratory|
|---|---:|---:|---:|---:|
|.01|0–134|0|0|0|
|256|73–108|198–221|3–6|205–225|
|16384|699–744|1560–1630|264–300|1552–1635|
|1048576|3820–3822|4087–4091|3813–3816|4088–4090|
|16777216|4096|4096|4096|4096|

Ranges are across labels 0 unchanged, 1 faster clock, 2 longer straight path, 3 both. [Scores](order.log) give simultaneous 95% Clopper–Pearson intervals via Bonferroni over 60 original tests and, separately, 20 exploratory tests. At the largest budget each original lower endpoint is .99810, each exploratory one .99837. These frequencies concern only the simulated distribution. The generator assumes independent Poisson sampling, repeated preparation, exact role tagging and no missing interior events.

## Indistinguishability

* A purely collinear anchor chain has rank one. Put A and B on a sphere of radius .6 at the same time. Angular separations 60 and 180 degrees give lengths .6 and 1.2 with identical timelike distances to every anchor. This is an ambiguity of the chosen statistics. Additional common-uncolored overlap information could distinguish them. A noisy inverse on an almost degenerate chain deserves no physical inference without conditioning tests.
* Increasing a whole target block's intensity by $1.01^4$ mimics a 1% increase in raw spatial distance. X normalization removes this shared intensity factor. It cannot remove separate changes in clock and spatial sampling.
* A stronger adversary is exact for the **full induced marked order**. Dilate the entire anchor patch in the second block by 1.01 about its first tag and multiply the local intensity by $1.01^{-4}$. Shorten the Y diamond by a factor $1/1.0002$ and multiply its intensity by $1.0002^4$. Leave X unchanged. Reattach each patch by translating later portions to their new start. The interfaces are shared tips, with every cross-patch pair already ordered. Dilation preserves every comparison within each patch. Pushing forward the same points and retaining their coin labels gives precisely the same record, although both target quantities changed. Equivalently, selectively dropping events can supply effective spatial thinning. This alternative violates the homogeneous sampling premise. An independent check of shared intensity or extra records across the patch boundaries is required.

Thus an unchanged complete record cannot distinguish these last alternatives. Under the fixed sampling hypothesis the count instrument can distinguish the specific extended straight baseline and shifted tick spans even if the 0372 recoil forecasts are identical.
