# Independent check of the arbitrary-memory test

I read [memory.py](memory.py) and its output before preparing this follow-up. [memcheck.py](memcheck.py) repeats selected Xu tests directly from the deposited data using Householder reflections, a Chebyshev basis and a series expansion of the log probability. It does not import the primary code. The directional refinement below was developed after seeing the results.

## Frozen bounds

Let $p_n(λ)$ denote a Poisson mass and $m(t)=\sum p_n(At)u_n$, where $|u_n|\le1$ and **the same** sequence applies at every setting of the scan. It may already average over arbitrary correlated histories. For independent Poisson opportunities the likelihood ratios $p_n(λ+s)/p_n(λ)$ and $p_n(λ+r)/p_n(λ)$ have product expectation $\exp(sr/λ)$ under $p_n(λ)$. Comparing powers proves

$$
\sum_n \frac{(\partial_λ^j p_n(λ))^2}{p_n(λ)} = j! / λ^j.
$$

Cauchy–Schwarz gives $|m^{(j)}(t)|\le\sqrt{j!}(A/t)^{j/2}$. The Charlier interpolation bound in the main script follows by the Chebyshev monic polynomial remainder. For the integrated projected bound use $\partial_λ^2p_n=p_n-2p_{n-1}+p_{n-2}$, taking negative indices as zero. Consequently the sum of the absolute second differences is at most $\sqrt2/λ$.

On an integer block from 0 to h, the linear interpolation error has discrete Green matrix $G_{ij}=\min(i,j)[h-\max(i,j)]/h$ up to sign. Column j sums to $j(h-j)/2\le h^2/8$. Projecting is contractive. Summing over blocks and measurement rows bounds total norm error by

$$
\frac{\sqrt2 h^2}{8\min λ_i}\sum_i w_i,
$$

where w is the multiplier on each row, not its square. For any seminorm dominated by Euclidean norm, convexity bounds the interpolated sum by the weighted endpoint values. Shared nodes have weight h, and the two outer endpoints have weight $(h+1)/2$. At twelve Poisson standard deviations the two omitted tails per row sum to less than $10^{-30}$ by Chernoff bounds at these large means. The added $10^{-9}\sum w_i$ is generous for tails. Floating point is checked by a second computation, not a formal interval certificate.

At Xu 5 s with cap 2.589 billion/s, polynomial dimension 6 and 32 steps per minimum standard deviation, the primary adjusted p upper bounds reproduce as $2.710064\times10^{-6}$ U and $1.183053\times10^{-8}$ W. The frozen procedure at twice this cap is inconclusive.

## Exploratory refinement at 5.178 billion contacts per second

After whitening and projecting away k polynomial directions, let a be the observed two-dimensional quadrature vector and b the orthogonal residual. Write $P_n,R_n$ for the corresponding projections of the same weighted Poisson kernel column. For nonzero a,b let

$$
S=\sum_n |\langle a/\|a\|,P_n\rangle|,\qquad
H=\sum_n |\langle b/\|b\|,R_n\rangle|,\qquad
G=\sum_n\|R_n\|.
$$

Add the interpolation and tail allowance to **each** sum. If the two noise vectors are $a_0,b_0$, projection onto the observed direction bounds the first norm below. Expanding the square of the second gives

$$
\frac{\|a_0\|}{\|b_0\|}
\ge q=\frac{(\|a\|-S)_+}{\sqrt{\|b\|^2+2\|b\|H+G^2}}.
$$

The directions can depend on the observations because this inequality is pointwise for every allowed mean and every noise realization. The fitted **two-dimensional subspace** must remain fixed. Under spherical Gaussian errors after weighting with unknown common scale the exact pure-noise survival function is $(1+q^2)^{-(n-k-2)/2}$. Evaluating it at a pointwise lower bound gives a conservative p value.

| Xu scan | Weight | k | Directional p upper ×1008 at 32 steps | At 128 steps |
|---|---|---:|---:|---:|
| 5 s | U | 6 | .00004205 | .00002441 |
| 5 s | W | 6 | .0000000621 | .0000000312 |
| 10 s | U | 6 | .00001364 | .00000564 |
| 10 s | W | 6 | .002244 | .000001894 |

The last case is sensitive to the conservative grid allowance. Retain the coarser result. Even counting a third method with the two frozen methods via a factor 1512 instead of 1008 would keep these four numbers below .0125. This is an exploratory stress test, with no multiplicity correction for inventing the statistic after inspection. The results share data and do not constitute independent replications.

The conclusion requires a stationary opportunity budget implemented through independent Poisson contacts or valid uniformization, a common response sequence across settings, a fixed readout template, and the specified noise model. A mere cap on expected contacts is insufficient. Selection depending on the hidden history, unmodeled laser phase, within-scan covariance or a readout clock sharing the same contacts could invalidate it.
