# Gravity | one signed limit and two sensitivity analyses

[Frozen decisions](protocol.md) · [Lee paper](https://arxiv.org/abs/2002.11761) · [Lee dissertation, Tables 4.2–4.5, 11.3–11.4 and Appendix A.1](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) · [Input](lee.tsv) · [Calculation](data.py) · [Output](data.log)

## Which sign is measured?

Assume universal scalar exchange with Newtonian strength fixed at large distance, no competing short-range exchange and negligible body response. At separated points contacts vanish. Fourier inversion of $4\pi/(k^2+s/L^2)$ gives $e^{-\sqrt s R}/r$ at $R=r/L$. Thus $V=-G_Nm_1m_2 P(R)/r$ and the radial inward force multiplier is Q, where
$$ P=1+\int e^{-R\sqrt s}\rho(s)ds,\qquad
Q=1+\int(1+R\sqrt s)e^{-R\sqrt s}\rho(s)ds .$$
A negative contribution reduces attraction. Five has $\int\rho=-1$, so both vanish at the origin by domination. At large R the positive density at zero gives $P-1\sim2\rho(0)/R^2$, $Q-1\sim6\rho(0)/R^2$ by rescaling. For the parallel cone take the average of each multiplier with one.

|R|P for five|Q for five|
|---:|---:|---:|
|.1|.4170–.4454|.0521–.0956|
|.3|.9182–.9297|.4410–.4664|
|.4|1.0453–1.0533|.6496–.6685|
|.6|1.1658–1.1705|.9803–.9915|
|.8|1.1948–1.1982|1.1748–1.1821|
|1|1.1876–1.1903|1.2652–1.2705|
|10|1.0071–1.0082|1.0206–1.0219|

[Arb code](static.py) · [Enclosures](static.log). Integrate the upper-bank expression on 50,443 interval cells over [.001,512]. Below .001 the leading logarithm dominates and $0<\rho<1$. Above 512 reuse [0387's Plancherel bound](../LAW-0387/mixtures.md) with 20 radial Laplacians on the exponential times the finite layer polynomial, exact rational squared norm sum and $|\ell K|>.33$. This bounds $\int_{512}^\infty s^{.1}|\rho|$ by .000007. Both damping factors are decreasing. The .05 force enclosure straddles zero. We claim a sign change of the **correction** between .6 and .8, with no uniqueness claim. A laboratory measures torque integrated over extended bodies. Replacing R by the closest gap would discard that geometry.

## Primary result from the signed contour

For $1/[z(1+z)]$ the exact correction is $\alpha=-1$ at range L. This one negative pole shares the UV cancellation with five. Table 11.4 uses a signed $\Delta\chi^2=6.17$ surface. Its absolute-strength column uses a different construction.

|μm|Fitted α ± σ|Lower contour|−1 allowed|Gaussian likelihood vs Newton|
|---:|---:|---:|---|---:|
|20|10.1 ± 6.47|−4.02|yes|.77630|
|22|5.91 ± 3.83|−2.41|yes|.64599|
|25|3.03 ± 2|−1.27|yes|.41375|
|28|1.75 ± 1.17|−.886|no|.19327|
|32|.963 ± .661|−.507|no|.03514|

The crossing lies between **25 and 28 μm** assuming a continuous monotone local contour. Log-log interpolation gives 26.953 μm and linear 27.109 μm. With last-place rounding the combined sensitivity range is 26.938–27.124 μm. It is not a statistical interval. The predicted bracket passed.

For a single Gaussian row $\log\Lambda=(2\alpha\hat\alpha-\alpha^2)/(2\sigma^2)$. Relative likelihoods for Newton, −1, +1 at 25 μm are 1, .41375, 1.88231. Equal prior mass on the five frozen ranges yields evidences 1, .41289, 1.99274. This marginalization penalizes additional range freedom. The likelihood is approximate. At 25 μm the published improvement over 274.99 is 2.49, versus 2.295 from the quadratic. At 50 μm it is 1.69 versus 1.589. Thus the approximation cannot reproduce even the exact one-parameter fits.

**Why the continuum limit from the table remains unidentified.** With a common projected Gaussian residual y and unit templates $t_i$, the rows would fix $b_i=y\cdot t_i=\hat\alpha_i/\sigma_i^2$ and $\|t_i\|=1/\sigma_i$. The deviance is $\|\sum w_i t_i\|^2-2w\cdot b$. Orthogonal to y, the weighted vector lengths are $q_i=|w_i|\sqrt{1/\sigma_i^2-b_i^2/274.99}$. For two templates the squared norm ranges from $(w\cdot b)^2/274.99+(q_1-q_2)^2$ to the same expression with a plus sign between lengths. Alignment and antialignment attain both, preserving the rows. At 25 and 50 μm two negative halves give [20.36,23.86], incompatible with a 6.17 threshold in that surrogate. The signed example (+.5,−.25) spans [5.963,7.712]. Missing off-grid responses and common calibration make the real problem harder. Multiplying rows would reuse data. The one-pole limit cannot be assigned to five. A joint fit needs calibrated torque templates, geometry and calibration derivatives, residual quadratures and covariance.

## Exploratory absolute ceiling on the full five spectrum

Use a separate necessary condition on one measured 120th harmonic. The processed value at run6373 is $1.7113\pm.0395$ fN m at a reported $52.1\pm.7$ μm. The run was selected after seeing the table. Repeat run6276 as a control. Follow [0386's derivation](../LAW-0386/force.md) and retain its sensitivity assumptions. An independent reviewer proposed the annulus refinement.

Write $H=E e^{-zt}$ as in [0387](../LAW-0387/mixtures.md). Jensen gives $1-H\ge z/(z+B)$ with $B=E(1/t)=8\pi(1.01)/\sqrt{24}$. Bounding the U density above by 1.08 yields $H\le1.08(8\pi)/z^2$. Split at z=9. Then $z^2|G_5-\ell|\le\ell\max(9B,1.08(8\pi)(1+B/9))<31$. This bound includes all signs.

* General geometry. With rotating mass variation ≤1.62 g and detector variation ≤.90 g at radii ≤28 mm, the real nth harmonic obeys $|\tau_n|\le31q/L^2$ with $q=2G_N M_A M_P R_P/(\pi\sqrt{n(n-1)})$. Differentiation of the Fourier phase produces the lever arm and a momentum. Angular integration gives Bessel orders n and $n\pm1$ with coefficients of summed magnitude ≤1. Apply Cauchy to $\int |J_n(ak)J_m(bk)|dk/k\le1/(2\sqrt{nm})$ and include real-harmonic doubling as in 0386.
* Coaxial idealization. Assume only uniform annuli generate the 120th harmonic. Use upper masses .67 and 1.22 g, $D=r_o^2-r_i^2\ge .02298^2-.01302^2$ in SI, $b=.02301$ m and angular coefficients ≤1. All miscentering, nonuniformity and other patterns must fit the stated residual. With $A(k)=\int 2rJ_n(kr)dr/D$ the vertical momentum integral of $(k^2+k_z^2)^{-2}$ is $\pi/(2k^3)$. Multiplying by the azimuth, real doubling and n gives $q\le nG_N M_A M_P\int|A_A A_P|dk/k^2$. The radial Laplace Green function identity $\int J_m(kr)J_m(ks)dk/k=(r_</r_>)^m/(2m)$ follows by matching the regular and decaying radial powers with the delta derivative jump. Enlarge to [0,b] in the resulting positive double integral. Then $\int A^2dk/k\le U_n=b^4/[n(n+2)D^2]$. With an extra radius in the integral defining A the corresponding bound is $W_m=2b^6/[3m(m+3)D^2]$. Apply $2nJ_n(x)/x=J_{n-1}(x)+J_{n+1}(x)$ and Cauchy to get $\int A^2dk/k^2\le\sqrt{U_n}(\sqrt{W_{n-1}}+\sqrt{W_{n+1}})/(2n)$ for each annulus. Table 4.4 shows real offsets, so the idealization needs an explicit error budget.

Use $G_N\le6.675\,10^{-11}$ SI. Assume gain at most 1.10 even under altered gravitational calibration, residual at most .05 fN m before gain and centered Gaussian quadrature noise with covariance bounded by the tabulated variance times identity. Then $y-\sigma\sqrt{2\log(95/.05)}\le1.10(31q/L^2+.05)$ is necessary at simultaneous 95% coverage by a Rayleigh tail and union bound over 95 runs, allowing phase selection. These are additional assumptions about a processed scalar reading.

|Geometry|q in fN m·m²|6276 ceiling|6373 ceiling|6373 at gain 1.20, residual .10|
|---|---:|---:|---:|---:|
|General|1.452 × 10⁻⁵|26.38 mm|18.15 mm|19.39 mm|
|Ideal annuli|1.521 × 10⁻⁷|2.700 mm|1.858 mm|1.984 mm|

For a fixed-phase Gaussian likelihood the upper ratio to an unrestricted one-run fit is $\exp[-\max(0,y-y_{\max})^2/(2\sigma^2)]$. At 20 mm in the general case this is below $4.0\,10^{-25}$, at 2 mm in the annulus case below $9.3\,10^{-19}$. No absolute gain bound means no such ceiling. These are conditional **millimeter** bounds on the actual signed continuum, separate from the published **micrometer** one-pole limit.

## Exploratory likelihood across all exits

[Secondary specification](transfer.md) · [Numerical integration](transfer.py) · [Results](transfer.log). Use the same two runs only to compare shape. Let $A(k)=\int_{13}^{23}rJ_{120}(kr)dr$ with mm units, depths $d_1=.054,d_2=.098$ mm, offset .014 mm and reported gap g. Up to a common constant the response is
$$\int k A(k)^2dk\,{2\over\pi}\int_0^\infty dp\,{\cos[p(g+.014+(d_1+d_2)/2)]\prod_i {\rm sinc}(pd_i/2)\over k^2+p^2}\,z[G(z)-G(\infty)],\qquad z=L^2(k^2+p^2).$$
Take the proper real-axis limits and principal scalar contact. For the entire model this is a static ansatz only. The five symbol uses a log-grid spline with the large-z leading term beyond 256. The completion adds $\int h_-(s)z/(z+s)ds$ to K before renormalizing, sampled to 512. The two quadratures give negative-part integrals .69174 and .69166 against .6916433 certified previously. Doubling cut mesh density, vertical and radial frequency resolution and cutoffs changes the largest predicted ratio by .000189. The analytic vertical transform for a Yukawa is $e^{-wd}(1-e^{-wd_1})(1-e^{-wd_2})/(w^3d_1d_2)$ with $w^2=k^2+m^2$, front distance d. It checks Newton and the positive pole. This comparison is numerical.

Calibrate on 6276. For predicted torque ratio u, a common broad flat prior in the mean calibration reading yields predictive mean $.808u$ and variance $.0395^2+u^2 .0107^2$ for 6373. Include the Gaussian normalization. These priors are conditional on the first run, with independent noise and free overall amplitude. Equal prior on 25,50,100,200,400 μm. No second use of the signed contour or absolute ceiling in these odds.

|Model|Minimum absolute pull|Evidence / Newton|Add .05 fN m independent scatter per run|
|---|---:|---:|---:|
|Free cone|1.277|1|1|
|Five|.309|1.352|.851|
|Equal parallel|.435|1.186|.898|
|Minimal repair|.406|1.600|1.035|
|Entire|1.176|.296|.370|
|Spring|.077|1.789|1.064|
|Positive pole +1/3|.078|1.749|1.060|

At L=100 μm the spring predicts 2.12227 versus 2.12624 for the pole. At fixed calibration the difference is .00321 fN m. A prospective 3σ separation needs total propagated error near .00107 fN m, including uncertainty in L. The spring evidence ranges 1.736–1.834 varying offsets from 0 to .028 mm. This is weak discrimination. Flat calibration can accept amplitudes that would violate a restricted absolute gain. The spring to pole odds are only 1.02. No selection of a physical spectrum follows.
