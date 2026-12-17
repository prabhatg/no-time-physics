# Can an order time an interval and measure a spacelike separation?

**The frame check passes. The general 3+1 ruler misses both accuracy and return targets.** An independent reader recovers a dimensionless spacelike separation from overlapping past counts without requiring simultaneous probes. Longest chains supply a different, noisy duration statistic. Both tests assume that a flat diamond was prepared. Neither requires an oscillator or external tick rate. Both admit a fundamental metric with exactly the same observations.

[Design](design.md) · [shared and independent interval scores](meters.log) · [product control](rival.log) · [reversal](reversal.log). Agent B's step-back motivated this audit. The common action team supplied the sampler. The lab clouds, order readers, lens inversion and controls use separate code. The reversal test and extra density comparison were added after design.

## Time and a fixed lab test

The longest number H of interior events on a chain obeys h(v)=1+max h(predecessor), with empty maximum zero. The same answer follows from incoming covers alone. A final receiver would need the maximum over the entire prepared interval. No physical apparatus here guarantees that all messages arrive. H is dimensionless. For a flat diamond, under the usual asymptotic chain scaling, the conversion to time depends on dimension and density. The nonasymptotic deficit matters. In the common 1+1 runs H divided by the square root of mean count grows from 1.698 to 1.863 over nominal sizes 128 to 2048. In 3+1 the corresponding fourth-root ratios are 1.541 and 1.814. One calibration does not make this a precision clock.

To avoid testing the invariance of a relabeled sample, independently sprinkle a Poisson cloud for **each** measurement into the same lab rectangle with half widths 17/8 in t and x and 1 transversely. Move only the two tips and two markers by the prescribed boost. The bounding rectangle contains every tested diamond. Retain the events between tips, then discard coordinates for the reader. Rest tips are at ±1 and the two probes at (−.08,−.27) and (.06,.23) in t,x, with zero transverse coordinates. The hidden spacelike separation divided by tip duration is .24. The density is 512 divided by the rest volume, 2 in 1+1 and 2π/3 in 3+1. Each bin uses 192 independent trials. Errors below are standard errors of means.

| d | exp η | H | Ruler mean | Ruler RMS relative error |
|---|---:|---:|---:|---:|
|2|1|40.60 ± .18|.2387 ± .0015|8.6%|
|2|2|40.87 ± .20|.2406 ± .0015|8.4%|
|2|4|41.01 ± .19|.2398 ± .0016|9.3%|
|4|1|8.109 ± .051|.2414 ± .0030|17.3%|
|4|2|8.109 ± .055|.2430 ± .0031|17.8%|
|4|4|8.141 ± .053|.2405 ± .0027|15.7%|

All marked trials returned at least one reading. The largest mean deviations relative to rest are 1.01% for H and .81% for distance, below 1.56 combined standard errors. These are checks for gross dependence on one boost direction. They do not prove exact invariance. The interval itself defines a rest frame. The generation law already uses Minkowski causality, and these metrology results say nothing about whether a field propagates at the fastest speed allowed by that order.

## A count ruler that does not reuse the clock

Let A,B be the bounding tips of proper duration T and X,Y incomparable marks. The reader receives their relations to interior events. It estimates a=τ_AX²/T² and b=τ_AY²/T² by the respective fractions of predecessors raised to 2/d. It also counts C, the fraction preceding **both** probes. The denominator excludes the two marked events. No durations are supplied to this algorithm.

The span of the two timelike displacements has one time and one space dimension. In null coordinates centered on A, write X=(U,v), Y=(u,V), with U>u>0 and V>v>0. Thus a=Uv/T², b=uV/T². Put z=uv/T². The desired invariant ratio is

$$
L/T=\sqrt{(a-z)(b-z)/z}.
$$

In 1+1 the common region is a null rectangle and C=z. In 3+1 integrate the two transverse directions. Rescale the null coordinates by u,v to s,t in the unit square. With α=U/u and β=V/v the transverse disc has squared radius uv times the minimum of st, (α−s)(1−t), (1−s)(β−t). Since the null Jacobian is 1/2 and the full volume is πT⁴/24, C equals 12z² times the integral of this minimum.

For a direct evaluation subtract from st the maximum of zero and the two excesses 1−x−αy and 1−βx−y, where x=1−s and y=1−t. The positive parts integrate to 1/(6α), 1/(6β). Their common minimum integrates to (2−1/α−1/β)/[6(αβ−1)] by slicing the overlap of two triangles at height h, whose area scales as (1−h)². Thus

$$
C=\frac{z^2(z^2-2z(a+b)+3ab)}{ab-z^2},
\qquad
\partial_z C=\frac{2z(a-z)(b-z)(3ab-z^2)}{(ab-z^2)^2}.
$$

This increases strictly from zero to min(a,b)² on the open physical range. For a=b cancel the removable factor at the upper endpoint. [Numerical integration](lenscheck.log) checks unequal ages and inversion independently. The estimator uses 52 bisections. Empty overlap or observed containment gives an abstention for that direction. Repeat with the future tip and average the available estimates. The two estimates are correlated. An operational receiver needs records of shared labels, a mechanism for avoiding duplicate paths and, for a future estimate, a later readout. Three counts are sufficient statistics for this inversion only after the shared membership has been identified.

### Unrestricted challenge on the shared samples

Draw 64 pairs uniformly with replacement among incomparable pairs per history. The reader sees labels and incidence, with no simultaneous slice. These pooled results over 24 histories per size are descriptive. The 1,536 pair scores within a row are not independent trials.

| d | Mean target count | Return | Median absolute relative error on returns | RMS relative error on returns |
|---|---:|---:|---:|---:|
|2|128|91.5%|17.4%|35.5%|
|2|512|98.2%|10.1%|20.6%|
|2|2048|99.7%|5.65%|12.5%|
|4|128|35.5%|24.6%|40.7%|
|4|512|66.9%|16.0%|28.3%|
|4|2048|85.3%|10.55%|22.1%|

The 4D target was 90% returns and 10% RMS. Neither holds. The zero-count failures are selective. At 4D size 128 the returned pairs have mean true ratio .380 versus .412 overall. At 2048 only 33.0% return both directions. Near containment the derivative vanishes, and near zero overlap an error in z is amplified by division. The held-out ambient means conceal this difficulty. Earlier specific ruler scores cannot be transferred to this unrestricted task.

## Product controls and normalization

Use qᵢ=t+vᵢ·x with v=±1 in 1+1 and the tetrahedral rows (1,1,1), (−1,1,−1), (1,−1,−1), (−1,−1,1) in 3+1. On boosts along x the side stretches are exp(±η) with equal multiplicities. With m expected sites per side at rest and independent uniform lattice translations, the expected volume count stays m^d. If each side contains at least one site, the longest chain of vertices is 1+Σ(mᵢ−1), since an edge can advance exactly one coordinate. Thus (mean H+d−1)/(dm) tracks cosh η. At matched count 512 the 4D values are 1.0005, 1.2502, 2.1251 over 4,096 shifts. A simple action-independent diagnostic is the ordering fraction. On an m-per-side grid with coordinate ties it equals twice [(m(m+1)/2)^d−m^d] divided by m^d(m^d−1). In 4D it is .2302 even at m=6 and tends to .125, versus observed .10028 at mean 2052 on the sprinkling. Small finite grids cannot be assigned the asymptotic value.

The 2D volume ruler converges to .24 on these product controls despite the chain bias. In 4D the same Minkowski inversion applied to exact continuum product counts yields .3820 along the axis, .2854 along a vertex and .3863 in the opposite direction. At exp η=4 no shifted 4D grid at matched count resolves the marked pair by this reader. A vertex boost changes the volume ratio to 6.09 and its reverse lies outside the product cone. A density match instead of a count match uses product volume 1 in 4D since the coordinate Jacobian is 16. It gives m=3.95415. In that additional high-boost test the initial nonempty-grid assumption failed. About 2.2% of translated grids contain no points. We retained them with H=0 and no ruler reading.

## Arrow, rival and replay

Reversing the order preserves chain height by reversing each chain. It exchanges past and future estimates and hence preserves the combined ruler. This held for all 144 shared Poisson runs and 9,216 pair results including abstentions. The signed difference between numbers of minima and maxima has absolute mean at most 1.96 estimated standard errors in each tested bin. Providing oriented incidence tells the reader which way the relation points, without showing that low-entropy records form that way.

The Euclidean transfer control uses a two-state stochastic matrix with rows (3/4,1/4) and (1/2,1/2), equilibrium weights (2/3,1/3). Detailed balance makes a path and its reverse equiprobable by telescoping. The exact [eight-record enumeration](guards.log) gives zero total variation from reversal. Preparing the first state with certainty changes that to 5461/16384 for the same dynamics. This is a control, with no derivation of quantum irreversibility. The choice of an asymmetric boundary supplies the statistical arrow. Neither route has generated that choice.

Run `bash replay.sh` with the parent dependencies. [Lean](Lens.lean) checks eight cleared identities and counting implications. [Z3](guards.py) checks signs, counterexamples and reductions. The geometry, limit arguments, sampling and emergence interpretations remain analytical or numerical. To keep all per-history and per-pair records, run `PYTHONPATH=.. python -B meters.py rows` from this directory with single-threaded BLAS. The replay checks their digest. The dimension, flat-diamond preparation and density-to-unit conversion remain inputs. Agreement on dimensionless clock and ruler ratios is compatible with a background metric.
