# Three-dimensional stress test · what fixes the 4/5 exponent?

[Supplemental plan](thermalplan.md) · [Independent evaluator](thermal.py) · [Integer brackets](thermal.log) · [Agent B #777](https://github.com/prabhatg/no-time-physics/pull/777)

The 3D forecast in [0367](../LAW-0367/audit.md) survives the finite-lag corrections and **all** higher orders for a walk that resamples its axis independently at each step. The same one-step motion and even the same entire one-particle diagonal wave response permit **4/3** if each walker instead keeps its randomly assigned axis. Return probabilities distinguish these models. A static gate or a macroscopic diffusion tensor alone cannot do so.

## Calibration and dynamics

Use the [0366 step response](../LAW-0366/response.md) on an infinite cubic lattice at equilibrium Poisson density $\lambda=8$. The load is $p(k)=\min(1,4/(k+1))$, thermal and load coefficients one. A held infinitesimal strain wave has wave vector $\mathbf q=q(1,1,1)/\sqrt3$ and wavelength $L=2\pi/q$. Here L is independent of the size of a specimen. The time variable is the number of imposed bath updates, the spatial scale a supplied material cell. All predictions concern the mean clamped modulus. The first negative increment is neither a signal velocity nor autonomous growth of strain.

A discrete reversible implementation splits each walker to a uniformly chosen incident edge, then resamples endpoint orientations at fixed edge counts conditional on the strained Gibbs weights. Use heat baths on disjoint edge matchings, covering all edges and returning in reverse order. At zero strain every final endpoint is a fresh fair choice. Each particle stays with probability one half and otherwise makes a nearest-neighbor step. In the rival, mark each particle by a permanent independent uniform axis and use only its two incident edges on that axis. Split the initial Poisson process by mark and preserve the counts on each corresponding line. These restricted equilibrium weights still admit the stationarity derivative of 0366. There are extra conserved quantities. For either rule the single-particle diagonal Fourier multiplier is exactly $\cos^{2t}(q/(2\sqrt3))$, and the displacement covariance is $tI/6$. Non-diagonal modes can distinguish them.

## Exact Poisson reduction

Let $P_t(x)$ be the law of one displacement after averaging any initial mark. The occupancies at two spacetime cells have a common Poisson component of mean $\lambda P_t(x)$ by thinning, plus independent remainders. Differentiating their joint probability generating function with respect to the shared mean inserts $(z-1)(w-1)$, hence one forward difference on each copy. Expanding at zero shared mean gives

$$
 C_q(t)=\sum_{j\ge1} b_j S_j,\qquad
 S_j=\sum_x \cos(\mathbf q\cdot x)P_t(x)^j,\qquad
 b_j=\frac{\lambda^j}{j!}\big[\partial_\lambda^j A(\lambda)\big]^2,
$$

where $A=E p(K)=4/\lambda-e^{-\lambda}(4/\lambda+3+\lambda+\lambda^2/6)$. The gate is bounded, so the series is absolutely convergent and $\sum b_j=V=\operatorname{Var}(p)$. These are the usual Poisson polynomial expansion and independent-walker covariance, as in [Ayala, Carinci and Redig](https://doi.org/10.1007/s10955-018-2060-7). Both displacement multipliers are nonnegative decreasing in lag at every wave vector, including the fixed-axis mixture. The Fourier convolution formula gives the same properties for every $S_j$.

At $B_c=V-b_1$ the step modulus $M=B_c-V+C_q(t)$ equals

$$
 -b_1[1-\cos^{2t}(q/(2\sqrt3))]+b_2 S_2+\sum_{j\ge3}b_j S_j.
$$

Here $b_1=.0253331816954$, $b_2=.0035212668936$ and $B_c=.0042948549184$. The zero wave number retains the full first term of the covariance in the infinite-system sum, so the uniform modulus tends to zero. At every nonzero test wave number M ultimately becomes negative. Differentiate the stationary measure at fixed lag first. The exactly uniform mode and the long-lag limit of a nonuniform mode are distinct.

## Bounding the entire tail and the crossing

With $R=P_t(0)=\max P_t$, $U=\sum P_t^2$ and $D=V-b_1-b_2$,

$$
 U-q^2tR/12\le S_2\le U,\qquad
 0\le\sum_{j\ge3}b_j S_j\le D R U.
$$

Use $1-\cos z\le z^2/2$ and the displacement covariance for the first bound. The second follows by taking out the largest remaining power. The evaluator accepts a first-negative bracket $[l,u]$ only with positive lower bound at $l-1$ and negative upper bound at $u$. Monotonicity of the true response suffices. The crossing at all 12 refreshed wavelengths is pinned to a single integer. The pair approximation replacing $S_2$ by U gets those integers right but misses the actual modulus at L=64, t=3 by about 1%. Direct enumeration there retains 25 orders and bounds the remainder by $VR^{25}$.

For refreshed axes U is the return at lag 2t. The small-momentum multiplier is $1-|k|^2/12+O(|k|^4)$ and is strictly below one off zero on the Fourier torus. Gaussian rescaling in the return integral gives $U\sim(3/(2\pi t))^{3/2}$, with $R=O(t^{-3/2})$. At $t=sq^{-4/5}$ the leading modulus divided by $q^{6/5}$ tends to $-b_1s/12+b_2(3/(2\pi s))^{3/2}$. The error bounds vanish on this scale. Monotonicity at fixed scaled times on either side of its root gives

$$
 q^{4/5}t_*\to \left[\frac{12 b_2}{b_1}(3/(2\pi))^{3/2}\right]^{2/5}=.7874826833\ldots
$$

For fixed axes put $r(t)=\binom{2t}{t}4^{-t}$. Then $R=r(t)$ and $U=r(2t)/3+2r(t)^2/3$. Two independent walkers sharing the same axis can coincide anywhere along it. Others can coincide only at zero. Thus $U\sim 1/(3\sqrt{2\pi t})$. The same bounds now give $q^{4/3}t_*\to [4b_2/(b_1\sqrt{2\pi})]^{2/3}=.36642591\ldots$.

|L in cell units|Refreshed crossing|Fixed-axis bracket|
|---:|---:|---:|
|64|6|11|
|1024|47|344–347|
|8192|245|5292–5302|
|65536|1291|83800–83839|
|131072|2248|210889–210951|

The last five log slopes are .79951404 and [1.32849760,1.32935727] to display precision. These are deterministic brackets, not sampling errors. The first model's last scaled crossing is .7876482. The last three agree to better than 1%. In a post-hoc tuning check the adjacent sign margins guarantee that a stiffness offset below $4.79\times10^{-12}$ in magnitude keeps the final refreshed integer fixed. This sufficient tolerance concerns an exact integer. At fixed positive offset less than $b_1$ the asymptotic scale returns to $q^{-2}$. At a fixed negative offset with B positive the first crossing stays bounded as q goes to zero.

## Numerical details and scope

The 192-bit Arb calculation takes Poisson terms through 179 with tail mass below twice the term at 180, multiplying that bound by $2^j$ for a forward difference. For lag t condition on $2n$ non-idle steps with binomial weights. Their return probability is $\binom{2n}n s_n/36^n$ by counting equal positive and negative displacements along each axis. Here $s_n=\sum_k\binom nk^2\binom{2k}k$ is the sum of squared trinomial coefficients. With $s_0=1,s_1=3$ use
$$
 n^2s_n=(10n^2-10n+3)s_{n-1}-9(n-1)^2s_{n-2}.
$$
To check it, call the summand $f(n,k)$. The recurrence residual multiplied by $n^2$ telescopes as the forward k-difference of $k^3(3k-4n)f(n,k)$. Direct integer path enumeration agrees through lag ten.

The audit used the earlier analytic expressions and estimate, with independent code and no earlier 3D crossings. Literature searches on Gorsky anelasticity, threshold crossings and nonlinear diffusive fluctuations found no direct experimental confirmation of this tuned 4/5 law. See the [0367 comparison](../LAW-0367/audit.md) and [recent work on walkers sharing environmental randomness](https://doi.org/10.1103/k6rd-wwlx), a different correlation mechanism. No novelty claim. This is equilibrium statistical mechanics with prescribed geometry and time updates. A fundamental metric with the same records remains possible.
