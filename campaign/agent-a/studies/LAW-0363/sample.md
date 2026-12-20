# Same realization, three distinct responses

[Independent design](sampleplan.md) · [Point generation and numerical kernel](sample.py) · [Output](sample.log)

**A single normalization fails even at the level of finite means.** In a fixed causal past, a direct link response, a composition and a triangular solve give different readings on the same preparations. The test concerns finite resolutions ℓ=.15 and L=.30 with respect to a conformal time horizon of one. These resolutions are too coarse for a conclusion about the continuum. Both profiles have vanishing scalar curvature.

## Sampling and computation

I received the scales, two conformal histories, operator conventions and drive from the primary investigator. No analytic scores or integration code entered the simulation. In the flat cone the Poisson mean is $π/(3ℓ^4)$. The lag $u=-η$ has density $4u^3$ for $0<u<1$. Sample a uniform spatial ball of radius u. An independent uniform mark keeps the point in the second order with probability $(1-.6u)^4$. This gives the second Poisson process exactly, including its physical volume dilution. Pairing reduces the noise of the comparison without substituting an ensemble matrix for any order. The expected counts excluding the marked tip are 2068.54 and 188.41, from integrating the cross section times the thinning factor.

Time ordering is used to construct the partial order. Spacelike points remain incomparable. The past cone is causally convex and the chosen source vanishes on the lower boundary. The finite inverse assumes zero earlier history. Define $n_{ij}$ to count the common members of the past of i and future of j for each $j\prec i$. Let
$$
 w_n=ε\sum_{k=0}^3 c_k {n\choose k} ε^k (1-ε)^{n-k},\qquad
 c=(1,-9,16,-8),\qquad ε=(ℓ/L)^4.
$$
On each order the three recursions use $d=4/(L^2\sqrt6)$ and $b=ℓ^2/(2π\sqrt6)$,
$$
 p_i=b\sum_{j\prec i}\mathbf1_{n_{ij}=0} f_j,\quad
 y_i=d\left(p_i-\sum_{j\prec i} w_{n_{ij}}p_j\right),\quad
 z_i=f_i/d+\sum_{j\prec i} w_{n_{ij}}z_j .
$$
They compute $P f$, $D P f$ and $D^{-1}f$, respectively. The first two omit any direct tip source contribution, while the third includes $f_{\rm tip}/d$. The observer requires the source values at the sprinkled events, causal relations, the two scales and a calibrated signed readout. The source weights $f=(1+η)^6$ themselves require the supplied temporal profile.

The driver compiles an embedded C++17 kernel with g++ in a temporary directory. A backward sweep over predecessors makes the later members of each interval available when its count is needed. Bitset intersections implement this count. Eight small orders including the empty past and 64-bit word boundaries are checked against a full incidence matrix, its ordinary square for counts, SciPy binomial probabilities, matrix products and a dense linear solve. All pass to $10^{-10}$. A separate speed check allowed all 2,048 pairs. There were zero missing preparations and zero empty pasts. The first score and the rerun with the additional ratios agree exactly on the original outputs.

## Results

Means and one simulation standard error over independent orders or matched pairs are given below. The paired difference subtracts the flat value from the radiation value. No observational error estimate is implied.

|Tip quantity|Flat|Radiation|Paired difference|
|---|---:|---:|---:|
|$P f$|.0082162 ± .0000247|.0041771 ± .0000178|−.0040391 ± .0000198|
|$D P f$|.131365 ± .000405|.072454 ± .000307|−.058911 ± .000334|
|$D P f-f$|−.868635 ± .000405|−.927546 ± .000307|−.058911 ± .000334|
|$D^{-1}f$|.073328 ± .000062|.065194 ± .000039|−.008134 ± .000055|

Every sampled inverse reading exceeded its same-order link reading. The standard deviation of the individual composition is .01833 in the flat case and .01389 in radiation. The paired composition contrast had standard deviation .01511 and reached +.00962 on one extreme preparation even though its mean is negative. See [the full quantiles](sample.log). A fixed order may behave differently from the mean.

## Extra challenge after scoring

Allow a single free gain. Pick it to map the mean composition to 1 in flat space. On radiation this predicts .55155 ± .00191, where the paired delta-method standard error uses $\mathrm{sd}(Y-rX)/(\sqrt n\bar X)$ for $r=\bar Y/\bar X$. Moving each mean independently by up to five estimated standard errors yields [.53167,.57205]. This is a sensitivity box, without a confidence guarantee. The corresponding radiation-to-flat ratios for the link and inverse are .50840 and .88907. Calibrating an overall multiplier on one profile cannot make these two responses coincide on the other. A contact or an entire change of the propagation rule could alter those ratios. The test does not identify how much of the disagreement is due to finite resolution, time dependence or missing contact.

This simulation uses a provided conformal time and spatial scale. It cannot rule out a metric generating the same records or establish the energy cost of an independent detector.
