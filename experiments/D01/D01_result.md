# D01 · One reference interval reconstructs time and space on a homogeneous causal order

A reader given only anonymous event relations, a count of ordinary events and one reference interval recovered both **timelike and spacelike invariant separations** in a simulated flat 1+1-dimensional region. At the highest event density, across three held-out separations and two rapidities, relative root-mean-square error was **1.50–3.30% for time** and **2.56–4.24% for space**. All 50 preregistered comparisons passed. There is also a sharp limit. When the event density could vary, two physical embeddings produced the same complete finite order, event count and reference interval while the true separations differed by **25.17%**.

## What the reader gets

The generator scatters ordinary events uniformly in a flat causal diamond by a Poisson process. The two directions U=t+x and V=t−x occur only inside the generator and evaluator, with c=1. The anonymous table reports which events strictly precede each other. The reader receives this table, identities of the reference endpoints and target probes, and the membership of ordinary events. The other probes are inserted markers and contribute no counts. Knowing which events belong to the experiment is part of the input. The reference endpoints have timelike separation 1. Distances in this report are ratios to that interval; they are not metres or seconds obtained without a standard.

For a timelike pair, normalized interval area is the squared time separation. The reader therefore takes the square root of the ordinary count strictly between its endpoints divided by the reference count N. For spacelike endpoints there is no between-count in the chronological order. Instead, for each endpoint it counts the ordinary events in its past that are outside the other endpoint's past; call these a,b. Let c be the number in their common past. Repeat in the futures, obtaining A,B,C. Its spacelike estimate squared is

    (ab + AB) / ((N−1)(c+C)).

This pools two ways of measuring the same region. If the denominator vanishes, the measurement is unresolved. No cell in the frozen positive-distance grid had an unresolved reading.

## Why a spatial interval is encoded here

Normalize the reference null coordinates to [0,1] on each axis. A spacelike pair can be written as (u,v+e) and (u+d,v), with d,e positive. The exclusive past *area fractions* are ue and dv, and the shared fraction is uv. Their product divided by the shared fraction is de, precisely the spacelike squared interval as a fraction of the reference's timelike squared interval. The exclusive future fractions are d(1−v−e) and e(1−u−d); the shared future fraction is (1−u−d)(1−v−e). These give de as well. The symbolic checks verify both identities. Conditional on fixed N, the expected product of counts in two disjoint regions of volume fractions p,q is N(N−1)pq. This explains the distinct-pair factor in the estimator. The division by a random common count and the square root can each leave finite-sample bias. The ordered data provide both estimates once uniform volume, dimension, reference region and a scale are supplied. This tests reconstruction in a specified model class. A growth law that selects this order from event dynamics remains open.

## Held-out separations and finite resolution

Each density used 192 independent graphs. Each graph carried separations .22, .36 and .48 at rapidities 0 and .50 for each causal type, giving 6,912 scored readings. Replicates within one design use independent graphs; results of different designs on one graph are correlated. The ranges below run over the six designs of each type. The raw tables give per-cell sampling standard errors of the mean and error quantiles.

| Expected events | Time relative RMSE | Space relative RMSE |
|---:|---:|---:|
| 256 | 5.41–14.15% | 11.66–17.52% |
| 1,024 | 2.90–6.89% | 6.11–8.79% |
| 4,096 | 1.50–3.30% | 2.56–4.24% |

At the highest density the most negative and positive spatial biases were −0.24% and +0.51%; the time range was −0.13% to +0.02%. As an independent estimator we used the minimum open interval count between a common predecessor and a common successor, then applied the same timelike calibration. Searching only the maximal predecessors and minimal successors gives the same minimum, since shrinking an interval only removes interior events. This was checked against unpruned order search on 24 fixtures and exhaustive coordinate-based rectangle enumeration on 16 additional fixtures. On the 24-graph high-density comparison, mean relative error for the minimum enclosure was +7.79%, +5.41%, +4.45% at separations .22, .36, .48. The exclusive-region method gave +0.27%, +0.36%, +0.72% on the same cases. The continuum optimum generally has no event exactly at its corners. We use interval *volume* for this comparator; published alternatives also use longest-chain lengths and higher-dimensional constructions. [Rideout and Wallden, Spacelike distance from discrete causal order](https://arxiv.org/abs/0810.1768)

## Identical data with different answers

A passive boost by rapidity .9 preserved the whole relation matrix; randomly renaming events preserved the readouts as well. Changing the physical probe pair's rapidity within the fixed diamond was a separate held-out test, and its mean bias changes satisfied the preregistered tolerance. Scaling all coordinates by 3 preserved every relation and event count while both absolute intervals and the reference interval tripled. This establishes exactly what selecting a reference scale does.

There is a stronger ambiguity even after a scale is fixed. Square each null coordinate separately. This increasing map preserves every relation and leaves both endpoint values 0 and 1 unchanged. At the test center (U,V)=(.35,.40), timelike and spacelike separations of .28 both become .2095328. Their common factor is √(.70×.80). The reader necessarily returns identical estimates in the two embeddings. On at least one, any common estimator must incur an absolute error ≥.0352336, or a worst-case relative error ≥14.3948%. The square map changes the physical volume distribution of the sprinkled events. Thus homogeneity matters in addition to a single calibration. A separate small finite fixture gives exactly the same graph to a strictly null pair and a spacelike pair of separation .0164072; both receive zero. The strict chronological relation deliberately omits null precedence, a convention that only affects specially planted ties in these continuous random samples.

## Physical scope and next comparison

The experiment supplies flat two-dimensional Lorentzian geometry to the generator, homogeneous event density, the unit conversion c=1 and an identified reference diamond. The reader never sees coordinates. Temporal and spatial quantities are reconstruction outputs for the reader, while the generator still relies on both. This is related to causal-set order plus volume, with an explicitly tested statistical mechanism and failure boundary in this geometry. [Bombelli et al., Space-time as a causal set](https://doi.org/10.1103/PhysRevLett.59.521)

The next test is to give a material probe its own local update or exchange law and ask whether its readings can distinguish the two embeddings with identical order and reference interval. A probe driven only by the same relation cannot distinguish them. A successful extra reading must identify the new information or dynamical restriction it supplies. Testing order growth, variable density and curvature independently would then probe whether the homogeneous-volume assumption can emerge. The spacelike counting argument here uses two factorized null directions; it has no demonstrated extension to 3+1 dimensions.

[Protocol](D01_preregistration.md) · [Aggregate results](summary.csv) · [Raw readings](readings.csv) · [Order-only fixture](anonymous_fixture.json) · [Matched enclosures](enclosures.csv) · [Figure](D01_joint_intervals.png) · [Replay](README.md)
