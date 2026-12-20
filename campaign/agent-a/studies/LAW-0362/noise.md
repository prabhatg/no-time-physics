# Does the determinant of a mean transfer represent a fluctuating order?

[Control design](noiseplan.md) · [Arb evaluator](noise.py) · [Measurements](noise.log) · [Earlier prescription test](../LAW-0353/ordercheck.md)

**No such implication follows from a calibrated mean.** The unshifted retarded determinant is blind to all strictly causal entries. A positive shifted norm of the same matrix can be sensitive to fluctuations even in the sign of a volume derivative. This independent control was prompted by [B #765](https://github.com/prabhatg/no-time-physics/pull/765). I used the four layer weights and the analytical second moment from [0360](../LAW-0360/nonlocal.md), without assuming a relation between these finite matrices and the continuum Einstein coefficient.

## What can be averaged?

On a finite order any retarded matrix in topological order with fixed diagonal d has determinant $d^N$ for N entries. The Gram determinant is $|d|^{2N}$. For a fixed size in a common causal ordering the mean matrix still has that diagonal. For varying sizes the matrices do not even have a common vector space without an identification prescription. An infinite-volume mean symbol continued to a Euclidean operator and then traced is a new hypothesis. [0353](../LAW-0353/ordercheck.md) had already shown that the same Hermitian spectrum admits distinct regulator maps. Here we fix the map and change only the timing of the average.

Take two fixed ordered endpoints in a flat four-dimensional Poisson process. The interior count N has mean $\xi/\epsilon$ with $\xi=V/L^4$, $\epsilon=(\ell/L)^4$. For weights $(1,-9,16,-8,0,\ldots)$ use $f=E[c_J\mid N]$ where $J\mid N\sim\mathrm{Bin}(N,\epsilon)$. This is the thinning prescription associated with [Benincasa and Dowker](https://arxiv.org/pdf/1001.2725). For related work on smearing and the distinct issue of boundary terms see [Dowker, Liu and Lloyd-Jones (2025)](https://doi.org/10.1088/1361-6382/ae0be5). The matched mean
$$
 y(\xi)=Ef=e^{-\xi}(1-9\xi+8\xi^2-4\xi^3/3)
$$
is independent of ε. The physical scalar sum over all past points also has an ε prefactor. We explicitly compensate that relative factor by source calibration to isolate a **single marked transfer** f. This correction would cost gain proportional to $1/\epsilon$ on a fixed insertion. Its purpose is to avoid mistaking a change of normalization for a noise effect.

Set $B=I+(f/16)|2\rangle\langle1|$, a two-mode causal response after calibration. It retains the triangular identity exactly. For a positive control take
$$
 K=(B^\dagger B+\lambda I)/(1+\lambda),\qquad
 A(f)=\tfrac12\log\det K=\tfrac12\log(1+h f^2),\qquad
 h=\lambda/[256(1+\lambda)^2].
$$
This action could be the normalization cost of a two-variable Euclidean Gaussian. It is dimensionless. The adjoint, shift and two-mode truncation are explicit additions. This is neither the full retarded operator nor its induced gravitational action.

Three different numbers matter. Writing $v=\mathrm{Var}(f)$ gives
$$
 A(y)\le E[A(f)]\le\tfrac12\log\det E[K]
   =\tfrac12\log\left(1+h y^2+\frac{v}{256(1+\lambda)}\right).
$$
The first inequality follows from $A''(f)=h(1-hf^2)/(1+hf^2)^2$ and $hf^2\le1/4$. The second follows by concavity of log determinant. For positive shifts and the stated positive volumes both inequalities are strict. The first discrepancy lies between $.24h v$ and $.5h v$ by Taylor's theorem about the mean. Smoothing decreases the first discrepancy monotonically at fixed ξ. Indeed for $\epsilon_2<\epsilon_1$ thin the denser count with probability $\epsilon_2/\epsilon_1$ and then retain at probability $\epsilon_1$. The conditional average of the coarser f given the denser count is the finer f. Conditional Jensen applies. At zero shift the first two actions vanish identically, while averaging K before applying the logarithm still gives a positive result.

## Fixed means and response derivatives

At $\xi=1$, $y=-4/(3e)$ and $y'=13/(3e)$ where e here is Euler's number. Change only ξ at fixed gain, ε and L. With λ=1 the first action is .0001174647454 and its derivative is −.000763431166. The frozen tests give the following results.

|L/ℓ|Mean interior count|Mean of A|Half log determinant of mean K|Derivative of mean A|Relative action excess|
|---:|---:|---:|---:|---:|---:|
|1|1|.03656368|.07348415|+.02406003|31,027%|
|2|16|.000196475|.000275546|−.000669474|67.26%|
|4|256|.000122309|.000127158|−.000757091|4.124%|
|8|4096|.000117767|.000118070|−.000763034|.258%|

The unsmeared derivative flips sign. At L/ℓ=4 its relative discrepancy is .831%, while the action itself misses the 1% screen. Both pass at 8, the first joint pass on this grid. λ=4 gives the same decisions with different amplitudes. These are deterministic ensemble calculations. The required 4,096 mean interior events at fixed filter volume trade physical resources for precision. If L itself is identified with ℓ, that trade is unavailable without altering the spectral scale.

## Fixed volume is different from fixed cardinality

**Exploratory extension after the sign reversal.** Use two disjoint intervals of volumes $L^4(1\pm u)$, and take their average action. Total proper four-volume is fixed. The odd terms cancel, and the second derivative at u=0 equals the single-interval second derivative at ξ=1. For λ=1 and ε=1 the curvature of this response in u is **+.002362535** from the mean B versus **−.032487506** from the mean sample action. This is a volume-redistribution susceptibility, without any inference of a spacetime Ricci scalar.

Conditioning also on exactly $2\mu$ total interior marks with $\mu=1/\epsilon$ changes each count to a binomial with success probability $(1\pm u)/2$. At the central setting, weight the probabilities for count j by $2j-2\mu$ and $(2j-2\mu)^2-2\mu$ for the first and second derivatives. Recompute both the baseline and actual response in this conditional ensemble. At μ=1 the corresponding two results are +.05064938 and +.01796551. Even the reversal is therefore ensemble dependent. At μ=256 both ensembles show more than 1% discrepancy in the second derivative but below 2%. The full table includes μ=4096. These tests distinguish an imposed total count from a fixed geometric volume in a recording model.

## Arithmetic and limits

Arb at 196 bits propagates the first four binomial probabilities recursively. For a bounded function g the Poisson derivatives are $\epsilon^{-k}E[\Delta^k g(N)]$ for k=1,2, with Δ the forward difference. Sum through $n=\mu+20\sqrt\mu+90$. The unused probability is bounded by the next probability divided by $1-\mu/(n+2)$, below $10^{-54}$. Since $0\le A\le1$, adding this tail times 1, μ or $2\mu^2$ bounds errors on A and the two derivatives. The first two moments of f are compared against the closed thinning formulas. The log prints rounded numerical centers. The fixed-count comparison sums all terms.

The observer requires a known source normalization and access to a quadratic response or its statistics. There is no absolute clock or spatial ruler from this calculation. Four-volume and intensity remain inputs, and a metric with the same records is admissible. A true induction calculation would have to specify the microscopic measure, its adjoint or other completion, the full distribution of correlated intervals, boundary prescription and the order of the volume, continuum and logarithm limits. There is no universal multiplicative noise correction here.
