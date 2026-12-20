# Competing dynamics after Agent B #737

[Additional design](additional.md) · [Sampler](action.cpp) · [Samples](action.csv.gz) · [Diagnostics](summarize.py) · [Results](action.log)

## What the action alone selects

In d=2 and 4 intersect d rank orders on 48 elements. Fix the first permutation by relabelling. Uniform base measure is over remaining permutations, so different posets need not receive equal weight. In 2D this is the flat null-square order in distribution at zero coupling. In 4D an orthant cone is not a Lorentz cone. The ensemble restricts geometry in advance. Use the local shapes
$$
 S_2=N-2N_0+4N_1-2N_2,\qquad S_4=N-N_0+9N_1-16N_2+8N_3
$$
where $N_i$ counts open intervals with i members. Absorb the overall normalization into β. Compare [Surya's nonlocal 2D ensemble](https://arxiv.org/abs/1110.6244), equations 2–3 in the local limit. We sample a real statistical weight $\exp(-\beta S)$, not a unitary sum. The [Lean increment](Pairs.lean) is just the change in S2 from the additional intervals when an element is appended maximally.

A uniform swap of two distinct positions of a single unfixed rank gives a symmetric proposal. Accept with probability $\min(1,\exp(-\beta\Delta S))$. Four independent chains per point include two random starts, an aligned chain and a 24+24 layer start. Each has 4096 warmup attempts and 6144 production attempts thinned every 24. The grid gives 10,240 saved configurations. The displayed split R̂ uses ordinary between- and within-chain variances of eight half chains. The maximum autocorrelation time uses $1+2\sum\rho_k$ through the first nonpositive lag, in saved-sample units. A small value within a trapped chain does not repair large R̂. Reference TV uses the average four-plus-tail histogram over 1024 separate uniform square or flat 4D diamond orders. The five bins are 0,1,2,3,≥4, distinct from the four used in the earlier fixed growth test.

|Rank count|β|Mean dimension|TV|Split R̂|Max autocorrelation time|
|---|---:|---:|---:|---:|---:|
|2|0|2.004|.047|1.002|1.23|
|2|.02|2.006|.048|1.009|2.62|
|2|.08|1.978|.284|6.14|17.78|
|2|.24|1.853|.351|21.40|71.46|
|2|.60|1.762|.353|35.83|82.51|
|4|0|3.777|.083|.998|1.43|
|4|.02|3.643|.094|1.009|6.01|
|4|.08|2.212|.497|8.16|85.96|
|4|.24|2.145|.506|8.04|95.11|
|4|.60|2.094|.518|2.72|94.63|

At β≥.08 these are trapped-chain summaries, not equilibrated phase averages. The observed change in energy and geometry motivates tempering and size scaling but provides no thermodynamic transition estimate. The d=4 rank controls have no accepted physical 4D clock or ruler mapping. Their d=2 diagnostic columns in the raw file must be ignored.

**An exact counterexample.** For N=8, [the solver](gates.py) and an independent traversal of all 40,320 permutations give minimum S2=−34, attained once by 21043765 (zero-based). Its layer sizes 3,2,3 give 12 links and nine size-two intervals. The balanced two-layer order has −24. Permutations 32107654 and 07162534 each have 16 related pairs but actions −24 and +8. Positive β gives the former a factor $\exp(32\beta)$ over the latter. Equal dimension estimates do not imply equal causal dynamics.

### Instruments and matter

Prescribe the two null ranks as marked rails and unit total area in null coordinates. In 2D the proper duration in full-window units at (.5,.5) is estimated by the square root of its lower fraction. The joint lower fraction of (.35,.65) and (.65,.35) is .35² in population. At their imposed equal time the estimated distance in full-window units is one minus twice the square root of that fraction. Marginal ranks and the gate locations are extra standards. These are synthetic volume measurements. There is no autonomous null-pulse reflection or oscillator. A bare permutation has no independent cone pilot population. With midpoint ranks, the duration and length RMS fractional errors at β=0 are 7.35% and 32.37%, and at .02 are 7.36% and 32.61%. The two-instrument gate fails even where the chains mix.

As a 2D matter control with unit source, compute $v_i=1-\sum_{j\prec i}v_j/N$, $J=1-\sum_i v_i/N$. The continuum equation is $\partial_u\partial_v f=-f$ with unit incoming boundary values, giving $J_0(2)=.22389078$ at the far corner for mT=2. The mean ± sample SD is .22048 ± .01963 at β=0 and .22008 ± .01874 at .02. The leading finite-N bias exists already at zero. The expected number of k-chains there is $\binom Nk/k!$ and the alternating normalized sum is the corresponding truncated Bessel approximation. A unit current on any such directed path has zero interior divergence by telescoping. A link phase changes by its two endpoint phases, so a closed loop is invariant on every sampled order. Neither a gauge kinetic term nor a quantum detector state follows. The actual two-ray massive formula is a 4D convolution identity. Applying it to a 2D combinatorial interval as though it were a 4D null cloud would change both measure and field equation. Its test is on the [marked ensemble](fields.md).

The comparison leaves no selected spacetime. Transitive percolation misses dimension. Each Gibbs ensemble has one β and an imposed rank count, realizer measure and finite size. The paired model spends an intensity, two complex components and a positive cone. Its signed observables have a classical probability law. We found no normalized quantum sequential-growth alternative with the requisite response, so it earns no score.
