# What fluctuation amplitude do eight summaries allow?

[Forecast](alpha-plan.md) · [numerical integration](alpha.py) · [results](alpha.log) · [imported parent model](cone.py)

**The main forecast missed.** Under the declared uniform prior on $[0,1]$, the posterior 95% upper bound is **0.14162**, above the predicted 0.1. Under a log-uniform prior on $[10^{-5},1]$ it is **0.00803**. These are one-sided Bayesian credible bounds within a specific delayed model. Both posteriors depend strongly on the assumed measure. The amplitude multiplies the fluctuating contribution to $F^2=(H/H_{100})^2$. Convert any proposed microscopic convention before using these numbers.

## Model and likelihood

Use the [parent model and data](../LAW-0298/cone.md) unchanged. Two independent unit normals generate centered counts in nested past-cone shells of dimensionless four-volume V and $W-V$. With $b\sim U(.55,.85)$ fixing the early offset, draw
$$
X=\alpha u_1/\sqrt V,\qquad Y=(XV+\alpha\sqrt{W-V}\,u_2)/W.
$$
W is computed on the expansion already affected by X. The current rate is an output. The eight compressed observables comprise six supernova inverse rates with the full rounded correlation matrix, one DESI DR2 distance ratio and one Planck angle. Likelihood blocks are assumed independent. The matter and radiation densities, acoustic ruler and early expansion are fixed. Keep failures of expansion in the prior with zero likelihood. Renormalizing over survivors would favor large fluctuations differently.

Let $Z(a)$ be the mean of $\exp(-\chi^2/2)$ at fixed nonnegative amplitude a including the b prior. At a = 0 this is exactly the constant branch $Z_0=0.0001150005$ by one-dimensional numerical quadrature. The posterior within a continuous model is
$$
p(a\mid d)=\frac{\pi(a)Z(a)}{\int \pi(s)Z(s)\,ds}.
$$
The denominator divided by $Z_0$ is the Bayes factor relative to constant Λ. No point mass at zero is included in the posterior quantiles. To compare exact zero with a continuous alternative one needs the model odds. No extra parameter penalty is added to these integrated scores.

| Prior on α | Posterior median | Upper 95% | Posterior P(α > .03) | Bayes factor |
|---|---:|---:|---:|---:|
| Uniform 0–1 | .010296 | .14162 ± .00004 | .24341 | .012673 ± .000002 |
| Uniform 0–.1 | .008834 | .06308 ± .00001 | .18305 | .11737 ± .00002 |
| Uniform 0–10 | .010455 | .16141 ± .00005 | .24901 | .0012768 ± .0000003 |
| Log-uniform 10⁻⁵–1 | .0002697 | .008027 ± .000002 | .007672 | .57324 ± .00008 |
| Log-uniform 10⁻⁴–1 | .0008266 | .011510 ± .000003 | .011784 | .46651 ± .00011 |

Errors are numerical standard errors from independent randomized integrations. They do not include prior, history, geometry, survey or calibration uncertainty. The integrated loss under a broad flat prior partly reflects its allocation of probability to strongly disfavored amplitudes. Under the baseline posterior, 1.66% of the mass remains above 1/3. The fixed-amplitude comparison answers a different question.

| Fixed α | $Z(\alpha)/Z_0$ |
|---|---:|
| 0 | 1 |
| 0.000001 | .99917 ± .00054 |
| .001 | 1.0535 ± .0008 |
| .003 | .78527 ± .00054 |
| .01 | .30750 ± .00012 |
| .03 | .08851 ± .00003 |
| .09 | .012536 ± .000004 |
| 1/3 | .00094365 ± .00000035 |
| 1 | .00010509 ± .00000004 |
| 8π/3 | .000001498 ± .000000001 |

The evidence is not strictly monotonic near zero. The modest increase at .001 supplies little discrimination and does not select a fitted scale. At .03 the refined result is about 1.3 previously quoted sampling errors above the original .08755 ± .00072. The same data yield these scores, so they must not be multiplied. At order-one amplitude, successful trajectories require both innovations to be atypically small. The prior density near a fixed finite history falls approximately as $1/\alpha^2$. This broad tail contributes to the prior dependence of the upper limit.

## Reproduction and error controls

At $a>0$ change variables to $(b,X,Y)$. Define
$$
r^2=VX^2+(WY-VX)^2/(W-V),\qquad J=W\sqrt{V/(W-V)}.
$$
The conditional density is $J\exp[-r^2/(2a^2)]/(2\pi a^2)$. W depends on X but the Jacobian is triangular. For uniform $[0,A]$ the integral of $a^{-2}\exp[-r^2/(2a^2)]$ against the prior from 0 to c is
$$
\sqrt{\pi/2}\,\mathrm{erfc}(r/(\sqrt2 c))/(A r).
$$
For log-uniform $[L,A]$ the corresponding integral from L to c is
$$
\frac{e^{-r^2/(2c^2)}-e^{-r^2/(2L^2)}}{r^2\log(A/L)}.
$$
These formulas avoid interpolating a sparse grid of fixed-amplitude likelihoods. The uniform integral has an integrable $1/r$ singularity at the origin. Its exact point value is irrelevant for continuous sampling. A naive finite proposal density can have divergent variance there. Reported repeatability is empirical. Check $Z(a)\to Z_0$ numerically at $10^{-6}$, as required by dominated convergence for bounded likelihood. The omitted integrated contribution from $0<a<10^{-6}$ would be approximately $10^{-6}/A$ in equal-reference units. The calculation includes it.

The original straight local proposal had variable resolution in the narrow acoustic likelihood. The refinement uses a cubic shift of b in X,Y to follow the acoustic-angle surface, with unit Jacobian. It is only an importance proposal. Exact likelihoods and prior weights retain the original b. Use an equal mixture of 12 multivariate Student proposals with six degrees of freedom spanning reference scales $10^{-6}$ to 1, centered using residuals plus the standardized Gaussian innovations. Each proposal contributes the same number of scrambled Sobol points. Weight every draw using the full mixture density. All amplitudes and priors reuse the same draws and hence have correlated errors.

Use 10 randomizations of 2048 points per component and 32 integration nodes per late-time segment. Compare six randomizations of 1024 per component, 16 nodes and a broader proposal scale. The largest standardized shift across reported outputs is about 1.3. Posterior quantiles are averaged over the independently normalized estimates in each replicate. These checks cannot exclude missed modes or sensitivity to a different early-volume law. The result restricts this conditional model and gives no independent count, gravity or Lorentz-scale measurement.
