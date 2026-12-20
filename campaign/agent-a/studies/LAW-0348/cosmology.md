# What the joint distance data say

[Design](additional.md) · [Data projection and hashes](compress.py) · [Baseline check](compress.log) · [Normal equations](normal.json) · [Likelihood](likelihood.py) · [Original outcomes](likelihood.log) · [Replicates](replicates.csv) · [Importance check](importance.py) · [Refined scores](importance.log)

## Theory boundary

The unsigned pair process gives a count fluctuation per volume proportional to $V^{-1/4}$ in large rooted diamonds. Signing the edges gives $V^{-1/2}$ with a nonzero third moment. The latter is a candidate stochastic *input*, not a conserved cosmological stress. In unimodular gravity, varying the volume constraint can leave a cosmological integration constant. The trace-free Einstein equation with separately conserved matter implies its spacetime gradient vanishes by the contracted Bianchi identity. Conjugacy of total four-volume and Λ does not make a homogeneous function Λ(t) with vacuum pressure consistent.

We therefore score a separate published stochastic expansion law, [Zwane, Afshordi and Sorkin, Model 2, equations 2.9–2.10](https://arxiv.org/pdf/1703.06265#page=5). We embed its background as a conserved effective fluid compatible with the trace-free equations, with the independent integration constant set to zero. With $\rho_{\rm de}=\rho_m\Omega_{\rm de}/(1-\Omega_{\rm de})$ use $p_{\rm de}=-\rho_{\rm de}-\partial_{\ln a}\rho_{\rm de}/3$ and $\rho_m\propto a^{-3}$. Then total energy is conserved even at a zero of the density. [Lean conserving](Pairs.lean) checks this algebra. This supplies a pressure and a prior. It does not solve the perturbation equations, radiative vacuum problem or derive that prior from counts. The earlier two-redshift scatter diagnostic was a different model.

## Data and nuisance parameters

Use the [DESI DR2 all-tracer compressed BAO files](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) and [Pantheon+ corrected magnitudes and STAT+SYS covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR). The frozen plan follows source inspection and precedes likelihood scoring. SHA-256 checks identify all four inputs. Keep all 13 BAO entries and the 1,590 light curves with zHD>.01, including their off-diagonal covariance. No absolute calibration or SH0ES distance prior is used. We assume zero cross-survey covariance. These are supplied data products, not raw galaxy or photometry fits.

With $x=\ln(1+z)$, take $G=\operatorname{atanh}\Omega_{\rm de}$, zero-mean Gaussian before conditioning, covariance $\alpha^2 e^{-\mu(x-x')^2/2}$. This μ is the GP parameter, unrelated to the dose. Condition on $G(0)=\operatorname{atanh}(.685)$ and take $\Omega_m=.315$ today. This consumes today's value and removes its prior probability. The simulation uses
$$
 G(x)=e^{-\mu x^2/2}\left[G(0)+\alpha\sum_{j=1}^{48}Z_j
 \sqrt{\mu^j/j!}\,x^j\right] .
$$
The exponential series gives the conditional covariance directly. At the largest x=1.25 and μ=4 the omitted relative variance is bounded by the Poisson(6.25) tail from 49 upward. Expand in a supplied flat matter plus dark fluid background, neglecting radiation over these redshifts. $E^2=H^2/H_0^2=\Omega_m e^{3x}/(1-\tanh G)$ stays positive. All draws are scored. No failed histories were trimmed.

Use dimensionless comoving distance $\chi=\int_0^z dz'/E$. The BAO template uses $\chi,1/E,(z\chi^2/E)^{1/3}$ in file order by type, times a common freely fitted $c/(H_0r_d)$. Magnitudes use $5\log_{10}[(1+z_{\rm HEL})\chi(z_{\rm HD})]$ plus a free constant. Profile both nuisance parameters separately on each history by inverse-covariance projection. There is no calibration of the early sound horizon or independent Hubble constant.

To rebuild, run **python compress.py /path/to/cache** with network access or supply the four hash-matched files 48sn, 48cov, 48baomean and 48baocov. This computes the Gaussian quadratic forms on a cubic spline basis for $5\log_{10}(\chi/z)$, factoring out the origin behavior and projecting out the magnitude offset. The archive uses [normal.json](normal.json), so the likelihood replay is offline. The comparison between 64 and 128 spline cells also doubles the integration grid from 256 to 512 Simpson panels. Refined spot checks use the first 64 draws of each original replicate and 20 highest-weight draws per importance replicate. Baseline SN χ² changes by less than $10^{-6}$ versus direct quadrature. Separate direct dense-covariance calculations by a reviewer gave SN **1403.768519**, BAO **14.154257**, total **1417.922776**, $c/(H_0r_d)=29.920740$ for constant Λ. This reference is fixed, not the best possible ΛCDM fit.

## Integrate over histories instead of picking a favorite

Report $R=E[\exp(-(\chi^2-\chi^2_{\rm ref})/2)]$ under the conditioned history law. This is a ratio of **mean profile likelihoods**, neither a Bayes factor with nuisance priors nor a p-value. The decision threshold $R\ge e^{-3}$ is a project sensitivity choice. The first eight Sobol scrambles of 4096 draws each gave effective sample sizes below 30 in every cell. Those estimates are unresolved. In particular the reference can be beaten by individual histories. The [original best seeds](replicates.csv) are not tests of the model average.

We kept all original results and made a separately labeled numerical repair. Fit a Gaussian importance proposal on the first 16 Gaussian coefficients using least squares with the unit normal penalty. Use the Gauss–Newton curvature with SD inflated by 20%, capped at 1. Leave the other 32 coefficients standard normal. For a proposed block $v=m+Cu$, apply the exact log weight $\log|\det C|+(\|u\|^2-\|v\|^2)/2$. Average the weighted likelihood over eight new scrambles with 2048 draws apiece. This changes sampling, not the model or grid.

|α|μ|Refined R|Effective weight count|Relative SE|
|---:|---:|---:|---:|---:|
|.25|.1|3.92 × 10⁻⁴³|15440|.000019|
|.25|1|.0000469|14170|.00027|
|.25|4|.001325|13330|.00076|
|.8|.1|6.72 × 10⁻¹²|14910|.000019|
|.8|1|**.007076**|14110|.00027|
|.8|4|.0004766|11670|.0022|
|1.6|.1|.0001301|14860|.00012|
|1.6|1|.002243|13670|.00023|
|1.6|4|.00003519|8263|.0054|

Weight counts are $(\sum w)^2/\sum w^2$ for likelihood-weighted samples. Errors describe scatter of scrambled replicate means. Neither diagnoses all missed modes. Refined half-sample log scores and integration changes are in the [log](importance.log). Maximum checked absolute χ² change among the high-weight points was below .0001. None of the nine tested points clears .0498. This does not exclude a continuous parameter region, other present matter fractions, other stochastic models, or a cosmology derived from the signed triangle process. A new prediction requires deriving the pressure and time correlations from those records with a common calibration, then holding out distances and growth data.
