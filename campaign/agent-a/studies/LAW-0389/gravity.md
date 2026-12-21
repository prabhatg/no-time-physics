# What the torsion balances actually constrain

[Preregistered choices](protocol.md) · [Lee rows](lee.tsv) · [Limits](limits.log) · [Detector predictions](force.log) · [Point and impulse tests](measurements.md)

## 1. Published experimental results

[Lee et al.](https://arxiv.org/abs/2002.11761) and [J. G. Lee's UW dissertation](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download), §11.4, Table 11.4 give the signed contour and single-template fits. Use the attractive side, $\Delta\chi^2=6.17$. This is an open-data test. [0386](../LAW-0386/force.md) already knew the single-pole crossing.

|Range μm|Fitted α ± σ|Positive limit|Gaussian LR for +1/3 vs zero|
|---:|---:|---:|---:|
|50|.179 ± .142|.494|1.226|
|56|.124 ± .104|.350|.2685|
|63|.0862 ± .078|.251|.01217|
|79|.0437 ± .0485|.140|2.705e−8|
|100|.021 ± .0326|.0813|1.438e−20|
|180|−.000748 ± .0169|.0282|3.000e−85|

The single pole passes at 56 and fails at 63 μm and all subsequent tabulated knots through 180. Interpolate the local crossing at 56.976 μm log-log and 57.178 linearly. Last-place rounding gives 56.945–57.214 μm. $LR=\exp[(2\hat\alpha/3-1/9)/(2\sigma^2)]$ is a separate local Gaussian approximation. Published contours have a different reference, and far-tail extrapolation is only diagnostic. No multiplication across ranges.

[Kapner et al., Fig. 6](https://arxiv.org/pdf/hep-ph/0611184) give an absolute unit-strength crossing at 56 μm. The [same group's radion interpretation, Eqs. 8–9](https://arxiv.org/pdf/hep-ph/0611223) gives $M_*\ge5.7$ TeV in the attractive 1/3 case, about $2400/5.7^2=73.87$ μm from rounded values. [Cembranos, Eq. 11](https://arxiv.org/pdf/0809.1653) quotes 2.7 meV, about 73.08 μm. These are recasts of earlier data. They give roughly 73–74 μm at 95%, without a tabulated likelihood for this band.

## 2. Why positivity helps but does not transfer the exclusion

Suppose a single decreasing positive observable preserves the point-potential bounds, with the same normalization and a monotone rejection threshold. At pole crossing λ, the spring's crossing would be between $\lambda/2$ and $\bar m\lambda$. Lee would then give about **28.5–55.3 μm**, Kapner about 36.5–71.5 μm. The following test invalidates that assumption. Neither bracket is a published spring bound.

**A weaker true result.** For fixed radii and vertical distance use
$$ e^{-\mu d}/d=\pi^{-1/2}\int_0^\infty t^{-1/2}\exp[-td^2-\mu^2/(4t)]\,dt .$$
In a coaxial harmonic n the angular Fourier coefficient of the first spatial factor is $e^{-t(r^2+r'^2+z^2)}I_n(2rr't)$, nonnegative. A derivative with respect to angle contributes n and a common phase. For a co-phased mode with nonnegative radial and depth coefficients the magnitude T of the chosen component is a positive Laplace transform of $\mu^2$. Therefore
$$ \tfrac13 T(1/L)\le \int T(m/L)d\nu(m)\le\tfrac13 T(.5/L) $$
by **mean squared mass one** and the support. This applies before fitting nuisance parameters. At most it gives a crossing bracket from half to one times the single-template range if every further step is monotone.

**Counterexample to the proposed stronger bound.** At n≥1 the term linear in μ in the point kernel is a spatial constant. Torque kills it. For a nonzero ideal mode the derivative of T with respect to $\mu^2$ at zero is negative and finite, from the heat integral near zero behaving as $t^{n-3/2}$ after differentiation. Consequently three times the band torque minus $T(\bar m/L)$ is asymptotic to $T'_{\mu^2}(0)(1-\bar m^2)/L^2<0$. The nominal Lee 120th harmonic at run6373 exhibits the failure. Numbers are correction divided by Newton.

|L μm|Short envelope|Spring|Mean-mass proxy|Long envelope|
|---:|---:|---:|---:|---:|
|50|.015857|.024606|.017591|.086871|
|100|.086871|.101215|.092027|.206787|
|200|.206787|.213746|.212106|.290124|
|400|.290124|.291259|.292550|.321419|

Kapner used oppositely phased plates deliberately canceling Newtonian torque. Offsets and fitted gains in Lee also require the full templates. Even projecting away a common constant sends vectors (2,3) and (1,1) to (−.5,.5) and (0,0). Componentwise ordering fails. A profiled χ² is not a monotone function of each input. [Z3 witnesses](gates.log) and [the Gram ambiguity](../LAW-0388/gravity.md) show why positivity does not supply missing template inner products. A calibrated pointwise potential curve is not a likelihood for this apparatus. Release of complex torques, common geometry responses, covariances and calibration records would allow integration over the band before fitting.

## 3. Fixed Newton benchmark, with uncertainty

Use Appendix A.1, 120th harmonic, 6276 at 164.7 μm and 6373 at 52.1 μm. In-phase readings are .808 ± .0107 and 1.7113 ± .0395 fN m. Follow [the earlier Fourier integral](../LAW-0388/gravity.md). Take coaxial uniform annuli 13–23 mm, depths .054 and .098 mm, front offset .014 mm. With k in inverse mm, radial amplitude $A=2\int_{13}^{23}rJ_{120}(kr)dr/(23^2-13^2)$. A Yukawa of mass μ has harmonic proportional to
$$ \int_0^\infty k A(k)^2\,{e^{-wd}(1-e^{-wd_1})(1-e^{-wd_2})\over w^3d_1d_2}dk,\quad w=\sqrt{k^2+\mu^2} .$$
Here d is front gap including offset. [force.py](force.py) sums the band by second-kind Chebyshev quadrature. For five it integrates the vertical Fourier momentum after contact subtraction using the earlier dilated symbol and large-z leading term beyond 256. Cubic weights on a uniform log momentum grid reuse the radial integration. Mesh and cutoff doubling changes sampled ratios by at most $1.3\times10^{-7}$. This is numerical convergence within an ideal model.

Freeze **one** gain so that Newton alone produces .808 at 6276. For each alternative set $u=T_{6373,\rm model}/T_{6276,\rm Newton}$. Predict $.808u$ with $\sigma^2=.0395^2+u^2 .0107^2$. The other run is affected by the new force too, so this is explicitly the counterfactual Newton calibration benchmark requested. Both runs' residuals are printed. Under this benchmark use the normalized Gaussian predictive density $\exp(-z^2/2)/(\sqrt{2\pi}\sigma)$ for 6373. The scale prior has equal mass at 25, 50, 100, 200, 400 μm. Average, do not maximize. All shapes and strengths are fixed. Results are conditional on the shared calibration convention.

|Model|Relative score|With independent .05 fN m extra scatter per run|SI two-run sensitivity with same extra scatter|
|---|---:|---:|---:|
|Free cone / Newton|1|1|1|
|Spring|.66945|.59254|1.619|
|Matched pair|.66116|.59249|1.606|
|+1/3 pole|.64056|.61294|1.712|
|Degree five|.90386|.67574|1.725|

At 50 μm the spring differs from the matched pair by .001582 fN m, roughly .035 of a propagated standard error. No edge is resolved. With the fixed Newton gain, the spring's numerical +1.96 residual crossing is **92.49 μm** between the weaker envelope crossings at 50.88 and 101.75 μm. This is a conditional diagnostic on one torque. It is not the published 95% surface. At L=100 μm the spring's residuals on the two runs are +.0500 and +.1097 fN m. Ignoring the first because it calibrated Newton would be invalid for a physical joint exclusion.

The independent nominal SI check fixes $G=6.674\times10^{-11}$, uses removed masses .65749 and 1.19856 g from Table 4.2, angular widths near 1.49°, epoxy density 1.162 g/cm³, and subtracts the assumed uniform fill volume. Multiply by $2nG M_A M_P$ times the angular sinc factors, converting the resulting kernel from inverse mm. This gives Newton .780 and 1.596 fN m. The second is already .1155 below the data. Gaussian two-run score ratios without extra scatter are 49.9 for spring, 53.2 for pair, 305 for pole and 438 for five relative to that poor reference. Moving the offset to 0 or .028 mm swings ratios by many orders of magnitude. Those ratios diagnose model inadequacy. They do not establish new gravity. Neither comparison uses a hidden free gain.

## 4. Recompute the absolute ceiling for five

In the fixed-Newton prediction five is nonmonotone. Its 6373 residual crosses +1.96 near 61.56 and 382.95 μm, then −1.96 near 450.67 μm in the numerical scan from 25 μm to 5 mm. These points do not certify all later scales. The prior **absolute** bound already restricted gain, unlike the shape-only likelihood. [Here](limits.py) set gain to exactly one. Apply the [0388 proof](../LAW-0388/gravity.md) $|\tau_{120}|\le31q/L^2$ with $q=1.45172\,10^{-5}$ or $1.52060\,10^{-7}$ fN m·m² for broad geometry and ideal coaxial annuli respectively. It requires bounded nonaxisymmetric mass, extent and a residual budget. Retain the simultaneous 95-run Gaussian quadrature assumption with covariance bounded by the reported error squared. Let $d_{\rm res}$ bound residual true torque and $g_{\max}$ bound gain. A necessary condition is
$$ y-\sqrt{2\log(95/.05)}\sigma\le g_{\max}(31q/L^2+d_{\rm res}). $$
The Rayleigh tail covers any phase and the union bound covers run selection.

|6373 settings|General ceiling|Ideal annulus ceiling|
|---|---:|---:|
|Unit gain, .05 fN m|17.277 mm|1.769 mm|
|Unit gain, zero residual|16.997 mm|1.740 mm|
|Gain up to 1.10, .05 fN m|18.150 mm|1.858 mm|

For fixed-phase Gaussian likelihood the upper ratio to an unrestricted fit is $\exp[-\max(0,y-y_{\max})^2/(2\sigma^2)]$. With unit gain and .05 residual this is below $9.7\times10^{-41}$ at 20 mm for general geometry and $3.6\times10^{-33}$ at 2 mm for ideal annuli. [Arb results](limits.log) include 6276 as well. The conditional millimeter ceilings, single-template contour and ideal transfer scores use overlapping data. None is multiplied into another.
