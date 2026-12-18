# A shared nonlocality length in a causal diamond

[Registered test after B #640](b-plan.md) · [Generator](diamonds.py) · [Interval intersections](intervals.cpp) · [Estimator](bd.py) · [All grid results](bd.log)

## Which action and what it fixes

Use the four-dimensional [Benincasa–Dowker operator](https://arxiv.org/abs/1001.2725) in signature −+++, unit light speed and action in units of ℏ. A flat Alexandrov interval has proper duration T and volume $\pi T^4/24$. Poisson density is $\ell^{-4}$. Set $r=\ell_k/\ell$, $\epsilon=r^{-4}$ and let $n$ count strict interior events between a related pair. Put
$$F(n)=\sum_{j=0}^3 (1,-9,16,-8)_j {n\choose j}\epsilon^j(1-\epsilon)^{n-j},$$
omitting j>n. This is the binomial average of the four local layer coefficients. Use
$$B\phi=\frac4{\sqrt6\,\ell_k^2}[-\phi(x)+\epsilon\sum_{y\prec x}F(n)\phi(y)],\quad
S=-\frac{\ell^4}{8\pi G}\sum_x B1(x).$$
Since the interior expectation approaches $\Box\phi-R\phi/2$, the matching is $\int R\sqrt{-g}\,d^4x/(16\pi G)$ subject to boundary terms and scale separation. For dimensionless prefactor β multiplying $N-\epsilon\sum F$,
$$\beta=\frac{4}{\sqrt6}\frac{\ell^4}{8\pi G\,\ell_k^2},\qquad
G=\frac{\ell^4}{2\pi\sqrt6\,\beta\ell_k^2}.$$
This is an exact normalization convention. Keeping the normalization of the continuum Einstein term fixed varies β as $r^{-2}$. Holding β fixed instead changes G. Counts alone determine neither the overall action coefficient nor the microscopic length. Geometry, volume measure and light cones are inputs to this test. There is no solution of the dynamical gravitational equations here.

## Independent mean calculation

Report $S$ divided by $\ell^2/(8\pi G)$, i.e. $4\sqrt\epsilon(N-\epsilon\sum F)/\sqrt6$. Equivalently it is the conditional expected unweighted action of a thinned set divided by $\sqrt\epsilon$. With original mean M put $y=M\epsilon$. For a point in the unit diamond the kth moment of its past-volume fraction is
$$J(k)=12\int_0^1dv\int_0^vdu\,(v-u)^2(uv)^{2k}
=\frac6{(2k+1)(2k+2)(2k+3)(k+1)}.$$
Condition on the later point. The ordered-pair moment of interval fraction to k is $J(k+1)J(k)$, including probability 1/20 for the specified orientation at k=0. The mean Poisson kernel is $e^{-x}(1-9x+8x^2-4x^3/3)$. Its series coefficient relative to $(-x)^k/k!$ is $(k+1)(2k+1)(2k+3)/3$. Hence
$$E[S_{\rm scaled}]=\frac{4}{\sqrt{6\epsilon}}\left[y-y^2\sum_{k\ge0}\frac{(-y)^k}{k!}\frac3{(k+1)(k+2)^2(2k+3)(2k+5)}\right].$$
[Exact reduction](checks.py) and Arb evaluation use increased precision for cancellation and an alternating remainder after the terms decrease. The large-diamond benchmark is the area of the joint $\pi T^2/\ell^2=\sqrt{24\pi M}$, consistent with [Machet and Wang](https://arxiv.org/abs/2007.13192). The flat action has a nonzero boundary mean. Comparing variance to that mean is not a measurement of the bulk vacuum energy.

## Experiment

Generate 1024 independent diamonds per M with no inserted tips. Choose the time sign equally, spatial radius limit $U^{1/4}$ for uniform U, time magnitude one minus this limit, and a uniform spatial ball at that time. Sort by time and retain strict causal pairs. Count intermediate points by packed future and past intersections, cross-checking dense matrix multiplication below 220 points. Coordinates drop out after forming the order. Each compressed raw file has one row per realization, the event count followed by counts for n=0,1,… with trailing zeros omitted. The same histories serve every smoothing length, making the grid estimates correlated.

| M | First sampled r with sample SD below mean | Sample mean | Variance | Exact mean | Exact / joint | Both criteria |
|---|---|---|---|---|---|---|
| 128 | 1.25 | 62.26 | 709.3 | 62.58 | .6370 | none |
| 512 | 1.25 | 152.74 | 11435 | 150.67 | .7669 | none |
| 2048 | 1.375 | 336.78 | 39548 | 328.45 | .8358 | 1.375 and 1.5 |

The second criterion requires the exact mean within 20% of the joint. At M=2048 the pointwise approximate 95% jackknife interval for mean minus SD changes from [−89.1,−34.6] at 1.25 to [123.9,152.0] at 1.375. The code uses 32 leave-one-block-out estimates. These intervals are numerical, not simultaneous coverage or a continuum threshold proof. At r=1 the measured SD/mean rises from 6.56 to 19.1 across the sizes. Strong smoothing can trivially reduce variance by erasing the boundary response.

**Inference.** The three grids have no common passing ratio. For the largest grid alone, condition a discrete prior on passing both criteria. Equal masses give probabilities (.5,.5) and mean 1.4375 for r. Mass proportional to 1/r gives (12/23,11/23) and mean 1.43478. This is a design filter on synthetic runs. The [matter test](matter.md) rejects the unmodified stable-wave hypothesis at either ratio. Its massless speed alone is insensitive to r, so such timing data leave the prior unchanged. No observational posterior for an absolute length follows.
