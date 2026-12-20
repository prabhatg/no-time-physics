# Two different order instruments

[Protocol](b-plan.md) · [Evaluator](instruments.py) · [All orders](instruments.dat) · [Scores](instruments.log)

At each density 512 independent Poisson samples share one clock and two choices of ruler anchor. The reader sees rank pairs, marked events and density ρ in box units. The ranks are a supplied representation of the causal order. Only comparisons enter the statistics. Longest increasing subsequence finds the maximum chain between the two timelike tags. The reader excludes all tags from counts. Empty estimates count as zero. Numerical coordinates and the scoring intervals are withheld from the read function.

For timelike tags the interval count N is Poisson with mean $\rho\tau^2$. Compare $\sqrt{N/\rho}$ with the length of the longest interior chain divided by $2\sqrt{\rho}$. The first squared reading is unbiased. The second is an asymptotic normalization, with no finite-size correction fit.

For spacelike tags $u_1<u_2,v_1>v_2$ and common future anchor Q define $a=u_Q-u_2$, $b=v_Q-v_1$, $U=u_2-u_1$, $V=v_1-v_2$. Partition the two futures below Q into exclusive counts X and Y and shared count Z. The respective areas are $Ub,aV,ab$. The independent Poisson counts yield
$$
\widehat d^2=\frac{XY}{\rho(Z+1)},\qquad
\mathbb E\widehat d^2=UV(1-e^{-\rho ab}).
$$
Indeed integrating the Poisson generating function from zero to one gives $\mathbb E(1+Z)^{-1}=(1-e^{-\rho ab})/(\rho ab)$. This estimates a spacelike interval from intersections, with no radar-time conversion. It is consistent at fixed interior anchor. A moving anchor with bounded expected overlap need not be consistent.

|Mean count|Longest chain RMS|Interval count RMS|Ruler RMS|Near-null anchor RMS|
|---:|---:|---:|---:|---:|
|64|27.61%|9.16%|35.69%|99.95%|
|256|18.49%|4.99%|17.14%|99.86%|
|1024|12.13%|2.63%|8.64%|98.98%|
|4096|7.42%|1.17%|4.34%|95.03%|

At 4096 the nominal 95% half widths from the delta method are .29, .07, .29 and .36 percentage points respectively. The four counts of individual errors above 5% are 324, 0, 127 and 512. The good ruler passes on aggregate with substantial single-trial loss. The longest-chain forecast fails. The near-null anchor has expected shared count .004096 and fails even on average. See the log for quantiles and all zero counts.

The first rival, squaring both coordinates, preserved these particular intervals by reflection symmetry of the chosen endpoints. An exploratory cubic transformation preserves every comparison but changes the flat intervals from .64807 and .44721 to .55481 and .35829. A pushforward sampling density gives the identical law of records under that twin. It violates uniformity in the new flat coordinates. Keeping uniform sprinkling and an independently fixed density is an informative restriction. Even then, a fundamental metric generating exactly the original records is always allowed. No choice between fundamental time, a background spacetime, and a relational description follows from a shared order distribution.
