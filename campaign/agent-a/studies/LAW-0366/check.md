# Independent check with a fixed number of particles

[Design](checkplan.md) · [Evaluator](check.py) · [Results](check.log)

I received the proposed infinite-volume covariance and the synchronous walk rule before numerical evaluation. No primary implementation or scores were shared. The finite formula and the two exact checks below use independently labelled particles. Precursors include [Diaconis and Griffiths on multinomial chains](https://arxiv.org/abs/1309.0112) and [Ayala, Carinci and Redig on orthogonal fields of independent walkers](https://doi.org/10.1007/s10955-018-2060-7). The ordered layers, neighbor relation, volume per site, and conversion of this count statistic to stress via a coupling are supplied. No proper second or meter is determined. A fundamental metric realizing the same transition and record laws remains possible.

## Canonical formula

N particles start independently and uniformly on the L-cycle. Each particle stays with probability 1/2 and moves by +1 or −1 with probability 1/4 each, independently across particles and integer steps. Write $P_t(x)$ for the displacement law on this cycle, $u=1/L$, and $S=\sum_i p(K_i)$ for the gate sum, with $p(k)=\min(1,4/(k+1))$. Calculate $C_L(t)=\operatorname{Cov}(S_t,S_0)/L$. In a Hamiltonian with a linear term $g e S$ this becomes the fluctuating generalized force covariance per site upon multiplication by $g^2$. It is an unperturbed equilibrium statistic. Retarded work and absorption require an additional dynamical prescription.

For particle b let $I_{bi}$ indicate its presence at i. Expand the local gate in products of $(I_{bi}-u)$ over subsets of the particles. The coefficient on a j-particle product is $a_j(L)=E\Delta^j p(\mathrm{Bin}(N-j,u))$ with $\Delta p(k)=p(k+1)-p(k)$. This follows by taking a discrete difference in each selected Bernoulli variable and averaging out all others. Independence and centering make distinct subsets orthogonal even across two times. Each paired indicator contributes $u(P_t(x)-u)$. The constant drops out of covariance and the linear term cancels exactly on summing the sites. Hence

$$
 C_L(t)=\sum_{j=2}^N {N\choose j}u^j a_j(L)^2
          \sum_{x=0}^{L-1}(P_t(x)-u)^j .
$$

The Fourier coefficients of the centered transition kernel are zero at zero frequency and $\cos^{2t}(\pi q/L)$ elsewhere. Each inner sum is nonnegative even for odd j, by the discrete convolution formula. At fixed t, $N=8L$ and $L\to\infty$, binomial counts tend to Poisson and the finite kernel tends to the infinite line kernel. The coefficient limit is $b_j=8^j(E\Delta^j p(\mathrm{Pois}(8)))^2/j!$. For j≥2 the absolute kernel power sum is at most one, since its quadratic sum is $\sum P_t^2-u$. The convergent majorant $32^j/j!$ follows from $|\Delta^j p|\le2^j$. Consequently the limit is $\sum_{j\ge2} b_j\sum_x P_{t,\mathrm{line}}(x)^j$.

## Direct checks

The independent rational calculation for L=2,3,4 uses one multinomial update per particle. For an origin and destination x, the two Bernoulli indicators have probabilities $uP_t(x), u(1-P_t(x)), u(1-P_t(x)),1-2u+uP_t(x)$ for the four possibilities. The joint count method and the expansion agree exactly at all twelve tested combinations. A first strict-positivity assertion failed on L=2. This cycle mixes in one step. Its covariance vanishes exactly at positive lag, and the check now allows this special case.

For the larger systems, 384-bit Arb enclosures have absolute radii below $10^{-32}$ for C. The log prints rounded values. Counts above 192 are bounded by the 193rd factorial moment divided by 193!, at most $8^{193}/193!$. For j>84 use $|\Delta^j p|\le (j+2)^2$. Indeed $4/(k+1)=4\int_0^1 x^k dx$ contributes at most 4, while the corrections at k=0,1,2 contribute at most $3+2j+\binom j2$ for these j. Thus the tail of the expansion is bounded by twice its first omitted majorant $8^{85}(87)^4/85!$. The step distribution on the line is the centered binomial law with 2t trials and success probability 1/2, folded modulo L for the cycle.

|Lag|Infinite line C|L=128 relative error|L=2048 relative error|
|---:|---:|---:|---:|
|0|.00429485492|−.370%|−.0230%|
|1|.00136855764|−1.566%|−.0973%|
|4|.00070309735|−3.460%|−.2151%|
|16|.00035268520|−7.366%|−.4580%|

All four fixed lags pass 1% at L=2048. A good static match can still fail the lag test. This needs no additional adjustable parameters.

## Where the thermodynamic approximation stops transferring

At $t=\lfloor rL^2\rfloor$, r fixed positive, the j=2 contribution dominates. Parseval gives the centered quadratic sum as $L^{-1}\sum_{q=1}^{L-1}\cos^{4t}(\pi q/L)$. Using signed frequency representatives and $\cos y\le\exp(-y^2/2)$ for $|y|\le\pi/2$ gives a summable Gaussian bound and a centered kernel uniformly $O(1/L)$. Thus the higher powers together contribute $O(1/L^2)$. On the line, $\sum_x P_t(x)^2={4t\choose 2t}/2^{4t}\sim1/\sqrt{2\pi t}$. The largest point probability is $O(t^{-1/2})$. Therefore

$$
 L C_L(t)\longrightarrow b_2\sum_{q\in\mathbb Z\setminus\{0\}}e^{-2\pi^2 r q^2},
 \qquad L C_{\mathrm{line}}(t)\longrightarrow b_2/\sqrt{2\pi r},
 \qquad b_2\simeq .003521266894 .
$$

|r|Cycle to line ratio at L=64|Limiting ratio|
|---:|---:|---:|
|1/8|.15198615|.15040458|
|1/2|.000184844|.000183354|

Both held-out ratios fail transfer by far more than 1%. Absolute signals become small, so resolving this difference in a laboratory requires a separate noise budget.

**Exploratory consequence.** The one-sided sum over all lags satisfies $L^{-1}\sum_{t\ge0} C_L(t)\to b_2/6$. For j=2 the multiplier is $L^{-2}\sum_{q=1}^{L-1}(1-\cos^4(\pi q/L))^{-1}$, tending to $\sum_{q\ne0}(2\pi^2q^2)^{-1}=1/6$ by the same signed-mode bound. For the higher orders the absolute contribution per step is bounded by a constant times the quadratic sum times the maximum centered probability. Both factors are $O((1+t)^{-1/2})$ up to $L^2$ and $O(e^{-c t/L^2}/L)$ thereafter for some c positive, by the Fourier Gaussian bound. Their summed contribution is $O(\log L)$ before division by L. A fitted single correlation time independent of system size cannot reproduce this law. The result does not identify a viscosity without an independently justified stress coupling and bath.
