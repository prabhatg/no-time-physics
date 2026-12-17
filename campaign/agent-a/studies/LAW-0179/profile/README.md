# Can new orders fool the interval reader?

**Yes.** All 48 previously unseen flat diamonds pass the LAW-0178 chain, support and peak tests. All 48 newly constructed connected layered rivals also pass. The earlier three-layer and four-layer controls still fail as predicted. The result limits the inference from these summary statistics. It does not show equality of complete order records or determine distances on the [charged lattice](../protocol.md).

This is an independent internal geometry audit for [Agent B #392](https://github.com/prabhatg/no-time-physics/pull/392). It reuses the previous hypotheses, scores and [actual decoder](legacy.py) from [LAW-0178](../../LAW-0178/order/README.md). A new evaluator generated synthetic diamonds by uniform cylinder rejection, rather than drawing directly in diamond coordinates, and used sparse path counts. The hidden evaluator supplies flat Minkowski geometry, a volume law and an event count. The isolated reader receives only the count n, three chain totals and a histogram of all strict interval sizes on comparable pairs. No event coordinate, charge, clock, duration or probe span reaches it. Neither model describes changes of a physical metric. A fundamental metric with matching records survives.

## A connected family matching the moments

Start with three disjoint components of four, three and two antichain layers respectively, plus a remainder of isolated events. Give each layer within a component the same fractional population x, y or z. Independently keep every adjacent-layer relation with probability p and include **all** relations separated by two or more layers. This defines a transitive strict order. Assign one spare event as a universal bottom to ensure connectivity. Its contribution to each normalized chain fraction vanishes as n grows.

A chain picks one event per chosen layer. Each consecutive pair of selected levels at separation one costs a factor p. Counting subsets and dividing by the corresponding factorial gives the conditions

$$
x^4p^3=1/705600,\quad
2x^3(p^2+p)+y^3p^2=1/2100,\quad
3x^2(p+1)+y^2(2p+1)+z^2p=1/20.
$$

At p=.8 these give x=.040789, y=.075982, z=.180296, leaving about 24.8% spare. The limiting chain fractions are 1/10, 1/350 and 1/29400. The claims hold in expectation and in probability. Indicators on disjoint tuples are independent, and overlapping pairs of j-tuples number at most order n to power 2j−1. Rounding affects fractions by order 1/n. The [Z3 checks](guards.py) bracket roots and verify positivity, remaining capacity, moment identities and retention bounds. Six exclusions and one realization. Continuity, counting and the variance estimate are analytical.

Random retention spreads one fixed interval size over many bins. A second model independently assigns uniform weights u to events and keeps adjacent relations with probability .6+.2(u+v). The mean retention remains .8 but two consecutive retentions share a vertex, so their joint probability becomes .8²+1/300. This biased variant has **no exact moment-match claim**.

## Frozen tests and failures

[Protocol](protocol.md) · [all records](raw.jsonl) · [scores](results.log). Sizes 768, 1280 and 1792. The first test is the earlier pair/triple criterion followed by a four-chain fraction within [.05,4] times 1/29400, at least nine distinct positive bins, and a maximum bin share ≤1/3 among nonempty intervals. Broad support additionally requires at least n/10 positive bins. Each column counts cumulative passes. All cases were scored.

| Order | Cases | Four-chain | Support | Peak | Broad support |
|---|---:|---:|---:|---:|---:|
| Flat 3+1 | 48 | 48 | 48 | 48 | 48 |
| Three layers | 3 | 0 | 0 | 0 | 0 |
| Regular four-layer mixture | 3 | 3 | 0 | 0 | 0 |
| Earlier enriched connected construction | 3 | 3 | 3 | 0 | 0 |
| Independent thinning | 24 | 24 | 24 | 24 | 8 |
| Biased thinning | 24 | 24 | 24 | 24 | 24 |

The forecast that broad support would reject all independently thinned orders failed at size 768. Every unaugmented flat interior had a disconnected comparability graph, so requiring connectivity of interior events would wrongly reject this entire positive sample. Adding the diamond tips would change that test. The measured distinction between flat and layered *peak values* was stronger than the old upper threshold.

## Sequential challenges

1. After the first scores, [freeze a lower peak cut](second.md) of 3/√n at a new size, n=1536. [Results](unseen.log) give 8/8 flat passes and 0/24 across both p=.8 rivals and homogeneous p=.95. This choice of scale is empirical.
2. [Raise p to .98](final.md). [All eight fresh rivals](final.log) pass that peak band but miss broad support.
3. [Combine both gates](hybrid.md). Use the p=.8 layer counts. Give top vertices of the two-layer block independent uniform retention parameters from .6 to 1. In the deeper blocks use either full weight or a uniform draw per vertex and keep comparisons with probability proportional to the endpoint weight product. This adds free parameters. The first implementation used the wrong initializer and stopped. After correcting it, a universal bottom masked the layer starts and [repeated the same control](initial.log). Removing the bottom during block identification, checking the number of blocks, then restoring it gave [0/8 passes](hybrid.log). The predicted positive case failed.
4. [Sharpen the peaks](sharp.md) by increasing the probability of full weight to .94 and the maximum retention to .995. [All eight new connected rivals](sharp.log) pass **both** gates with 220–236 positive bins. These are adversarial examples chosen after earlier scores. They meet cutoffs without claiming identical full distributions.

A next discriminator can test six-chains on the same samples. Even with the extra bottom these constructions have height at most five, while six time-ordered open neighborhoods have positive sampling probability in a flat diamond. Finite statistics could make that test weak. No six-chain score was used here.

Run `bash replay.sh` with the parent dependencies. Exact reproduction includes the original support and peak rules and all corrected follow-ups. Raw records use family, case index, [size, chain counts, histogram], component count and anonymous decisions. Full orders regenerate from the seeds. No laboratory data or confidence estimate for unseen rival families is claimed.
