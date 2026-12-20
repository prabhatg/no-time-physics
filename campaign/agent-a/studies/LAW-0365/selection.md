# Retention, causal lag and paired records

[Design](protocol.md) · [Numerical test](pairs.py) · [Log](pairs.log) · [Independent interval evaluation and intervention](check.md) · [Physical detector attack](port.md)

## One variation enters two measurements

Condition on a previous pilot $K\sim{\rm Pois}(\lambda)$ and use retention u(K) between 0 and 1. Hold the function fixed when varying λ. Each raw signal pulse is independently Poisson with mean λ in the static test. Keep all preparations including zeros. For conditional independent marks the normalized excess coincidence C and logarithmic compression response R of the mean yield are
$$
 A=Eu,\quad C=\frac{E(Y_1Y_2)}{EY_1 EY_2}-1=\frac{{\rm Var}(u)}{A^2},\qquad
 R=1+\frac{\operatorname{Cov}(u,K)}A.
$$
Differentiate the Poisson weights to get the second identity. Thus $\lambda C\ge(1-R)^2$ by Cauchy. Boundedness also gives $C\le(1-A)/A$. At a flat operating point R=0, throughput is at most $\lambda/(\lambda+1)$. Perfect positive throughput on an open intensity interval is impossible with this fixed bounded gate. The entire function $\lambda e^{-\lambda}\sum_k u_k\lambda^k/k!$ would be constant to zero intensity, where it vanishes.

**Sharp constrained frontier.** At prescribed mean A and covariance, if two real multipliers solve both equations, $q(k)=[a+b(k-\lambda)]_{[0,1]}$ minimizes C uniquely. For any competitor u, $(u-q)(q-a-b(k-\lambda))\ge0$ and the expectation of $(u-q)(a+b(k-\lambda))$ vanishes. Hence $E(u^2-q^2)\ge E(u-q)^2$. [Lean](Selection.lean) checks the finite weighted identity. For infinite support pass by absolute convergence. At (8,4) the proposed $p(k)=\min(1,4/(k+1))$ gives C=.12211744. The Cauchy floor is .10441540 and solving for a,b gives .10451602 at the bounded optimum. These last multipliers are numerical (360 states, gradient tolerance $10^{-11}$). This quieter selector matches two calibration numbers by design and spends two continuous degrees of freedom. The proposed rule instead has an exact optimization property under insertion.

For two earlier independent bins with the same mean λ, require compensation of a common fractional intensity change and of a linear trend extrapolated to the next midpoint. The normalized derivatives b,c with respect to log pilot means must obey $b+c=-1,b+2c=0$ (more recent bin first). Thus the variance floor becomes $5/\lambda$ by projecting on both independent count scores. This is a price for unbiased local linear forecasting. Clipping or bias can avoid the premises. It does not guarantee that the particular predictor attains the bound.

## A one-mark discriminator

Measure A in a single gate, B in a shared-pilot pair, and $B_+$ in a fresh pair given **one extra indistinguishable pilot mark**. Single and paired moments are divided by the known raw means and their product. The Poisson shift identity gives
$$
 B+\lambda B_+-2mA=E[(K+1)u^2-2mu].
$$
Completing the square pointwise and projecting onto [0,1] makes p the unique minimizer. The excess above its specified minimum bounds $E[(K+1)(u-p)^2]$. This is a held-out intervention proposed in independent review, not part of the initial forecast. [Proof, uncertainty budget and finite-moment rivals](check.md). The Poisson shift and unbiased-risk method have classical precedents including [Hudson's identity](https://pages.stat.wisc.edu/~wahba/stat860public/pdf1/yuan.poisson.pdf). The controlled comparison is meaningful only when the electronics cannot tell the extra mark from the others.

|Pilot law, λ=8, m=4|Predicted raw cross moment|Simulation, 262144 launches per setting|SE|Both zero|
|---|---:|---:|---:|---:|
|Shared|17.42382|17.47070|.03769|566|
|Fresh per arm|15.52763|15.50064|.02857|348|
|Shared plus one|13.44720|13.41541|.02929|883|

All pass the five-SE diagnostic. The inserted row is exploratory. The first two rows separate sharing from independent calibration. At this dose the additive-moment simulation is not powered to exclude every matched gate. [Arb results](check.log) bound numerical means directly. The reader predicts R=.08603982. The tiny numerical nonzero R for λ=64,m=1 in the floating point scan is cancellation error. Prefer the interval results there.

**Why mean matching fails on links.** An interval with raw mean d and a shared pilot is empty with probability $E e^{-d u}$, at least $e^{-d A}$. These are .393287 and .373391 at d=2. Replacing the marked process by a homogeneous Poisson process with the same mean changes link statistics. A fresh independent pilot for every single mark would instead Poisson thin at the mean probability.

**Overlap extension.** Share a Poisson component of mean $s\lambda$ and add independent components of mean $(1-s)\lambda$. For identical fixed gates,
$$
 C(s)=\sum_{j\ge1}\frac{(s\lambda)^j}{j!}
       \left(\frac{E\Delta^j u}{A}\right)^2 .
$$
This is the one-cell specialization of [Last and Penrose](https://arxiv.org/abs/0909.3205), equivalently differentiate the bivariate generating function $\exp[\lambda(z-1+w-1)+s\lambda(z-1)(w-1)]$ in s. Bounded u permits termwise summation. Its first term gives the score bound. Vanishing throughput derivatives through order d would give $E\Delta^j u/A=(-1)^j j!/\lambda^j$ up to d and cost at least $\sum_{j=1}^d j!/\lambda^j$ at full sharing. The at-source half-overlap prediction .05600024 is calculated independently by conditioning on the common count. This uses a different premise from general [fluctuation-response inequalities](https://doi.org/10.1103/3hs9-dz3d).

**Attack.** [Antithetic pulse marks](port.md) preserve every conditional single-pulse thinning probability, yet give C=.06114893, below the nominal bound. A four-pulse dependence can pass every three-pulse marginal. [Inserted-pair spoofs](check.md) survive still more checks. The central result therefore requires independent channel noise given the pilot. Randomize and audit mark generation. Test both pilot overlap and four-window coincidences. The same caveat applies to the pressure inference in [gravity.md](gravity.md).
