# What the 90% gate measures

[Timestamp](https://github.com/prabhatg/no-time-physics/commit/ff1cb0d09b21e3e15b68772156dbb6018ba432e1) · [Frozen procedure](freeze.md) · [Program](design.py) · [Output](design.log) · [Table audit](rc100.md) · [Rows and split](galaxies.tsv)

## Experimental unit and independence

We knew the literature and the [six-object forecast](oracle.md) before freezing the RC100 design. We used no galaxy residual in setting the split, priors or thresholds. The estimand is the chance to reject C if H generates the readings at these design points. Selection of massive rotating systems and the use of fitted radii, dispersions and fractional velocity errors condition that question. A retrospective calculation cannot reproduce a blind survey.

The [final published RC100 Table B1](https://www.mpe.mpg.de/~saglia/journals_pdf/shachar2023.pdf) covers z=.61–2.52. The six Genzel IDs are rows 18, 46, 54, 77, 85 and 91. Do not add their information twice. We sorted SHA256 of the exact prefixed IDs as [specified](freeze.md). Fifty galaxies provide the design for calibration, fifty for the test. No spatial pixels or apertures count as new galaxies.

RC100 lists disk effective radii and fitted circular speeds. The design uses only the speed **error model** (including pressure fraction) and, in a separate sensitivity, a conditioned acceleration proxy. It never subtracts a prediction from a measured speed. The mass construction uses SED stellar mass and a gas scaling estimate, with fitted radius still an important dependence. No independent photometric size posterior or joint dynamical likelihood is recovered. Combining posterior widths as if independent can overstate uncertainties. Treating every mass error as independent between objects can overstate power.

## Forward model

In km/s and kpc, $a_* = c H_0\sqrt{.685}/(2\pi)=2661.62$ (km/s)²/kpc. Use fixed $H_0=67.4$ km/s/Mpc, $E^2=.315(1+z)^3+.685$. C uses $k=1$, H uses $k=E$. This is the equal-today comparison from 0403. A literal substitution of the Hubble radius would also change the present amplitude. For mass M and radius R,

$$
 b=C_d GM/R^2,\quad y=b/a_*,\quad
 \ell_k=\tfrac12\ln\left[R b/(1-e^{-\sqrt{y/k}})\right].
$$

Speeds inside logarithms are in km/s. The thin exponential disk coefficient $C_d=.62595618$ at 1.68 scale lengths comes from the Bessel expression in [oracle.md](oracle.md). It assumes stars and gas trace the same disk. Bulge, thickness, molecular extension, atomic gas and deviations from equilibrium can change the central proxy. We also compute $y_{\rm dyn}=(1-f_{\rm DM})V_c^2/(R a_*)$, conditional on the published decomposition. It cannot be used as an independent predictor of the same $V_c$.

Use $M=M_*+M_{\rm mol}$, molecular mass including helium, and central
$\log_{10}(M_{\rm mol}/M_*)=.06-3.33[\log_{10}(1+z)-.65]^2+.51\,\Delta_{\rm MS}-.41(\log_{10}M_*-10.7)$
with table log offset and solar units. Source [Tacconi, Genzel & Sternberg 2020](https://doi.org/10.1146/annurev-astro-082812-141034), coefficients as printed in [Agora](https://academic.oup.com/mnras/article/530/4/5030/7651286). We hold the scaling-law centre fixed and assign uncertainties to **component masses**. We do not redraw gas from a redrawn stellar mass. The correlated sensitivity varies both together. The table lacks independent gas masses. Subtracting stellar mass from the dynamical fit gives 22 negative values.

|Central estimates|n|10th percentile|Median|90th percentile|Below 1|Above 3|
|---|---:|---:|---:|---:|---:|---:|
|Stellar plus gas y|100|.802|2.938|12.247|14|49|
|Same, z ≤ 1.2|33| |1.587| |10|10|
|Same, z > 1.2|67| |4.052| |4|39|
|Conditioned y|100|.563|2.126|6.375|19|36|

Neither set has any central value below .1. High-z objects have a larger available E, but most have a reduced response because b is large. In [galaxies.tsv](galaxies.tsv), y is the primary centre, y_cond the conditioned proxy, gap the central Δln V, mean_gap its prior average, weight the signed unit-variance filter coefficient. Widths are natural logs. Pressure width zero on 67 and 83 flags the quoted-only treatment.

## Joint uncertainties

Each stellar and molecular log10 mass error is the sum of a common Gaussian zero point (SD .10 dex within that component across all galaxies) and an independent Gaussian of SD $\sqrt{.20^2-.10^2}$ dex. The two channels are independent in the primary model. Their common offsets are drawn once per mock catalogue. For the .7 correlation check mix the entire gas deviation with the stellar deviation at that correlation. The dynamical proxy sensitivity retains the same component shares and fractional errors. The common share is a design assumption, not a measurement.

Independent log-radius, log-dispersion and log-speed widths are $\sqrt{\ln(1+(e/x)^2)}$ for quoted centre x and error e. Centres are medians. A radius draw changes b and the factor R simultaneously. At one disk Re, the source's exponential drift model has $V_c^2=V_{\rm rot}^2+3.36\sigma_0^2$. Set $p=3.36\sigma_0^2/V_c^2$. Holding streaming speed fixed, draw $u=\delta\ln\sigma_0$ and centre
$\tfrac12\ln[1-p+p e^{2u}]$
by its own mean. Subtract its variance from the quoted log-speed variance and fill the remainder independently. The two moments use 96-node Gaussian quadrature. The median pressure fraction is .139, pressure log width .0210 on 98 invertible rows and quoted width .1980. Pressure variance alone never exceeds the printed variance on those rows. The other two centres imply negative streaming speed squared. Use their circular widths directly and repeat without them. Inclination and beam losses are assumed included in the aggregate error. No extraneous precision floor or extra intrinsic scatter was fitted.

The total width is the square root of the mean of the C and H marginal variances, including masses, radius and circular uncertainty. Its 10th, 50th and 90th percentiles are .232, .245 and .284. One cannot use the median as the error on an ensemble mean.

## Test and independent validation

Estimate means and covariances from 65,536 joint prior draws per model with common random numbers. Let S be their mean covariance, d the H minus C mean vector, t test and c calibration indices. The linear innovation is $T Y=Y_t-S_{tc}S_{cc}^{-1}Y_c$. Under S it is uncorrelated with the calibration half. Its optimal linear separation is

$$
D^2=(Td)^T(TST^T)^{-1}Td
=d^T S^{-1}d-d_c^T S_{cc}^{-1}d_c.
$$

The second expression follows by block elimination. For any other weight on TY apply Cauchy–Schwarz after whitening by its covariance. This is a pooled linear statistic. It need not equal the nonlinear likelihood conditional on actual calibration observations. The Gaussian power is $\Phi(D-1.95996)+\Phi(-D-1.95996)$. The threshold for .90 is D=3.24152.

Use the frozen weight $T^T(TST^T)^{-1}Td/D$ on independent simulations. For each of four replications draw 65,536 C mock catalogues for the central 95% acceptance interval, then fresh 65,536 C and 65,536 H for validation. Empirical size .05057 ± .00055 and power .30100 ± .00273 (between-replication SE, four replicates, Monte Carlo only). Simulation power ranges .2933–.3053. The two populations have different variances and are non-Gaussian. The pooled Gaussian benchmark gives .32667 at D=1.51011. Both fail.

|Assumption changed|Gaussian held-out innovation|Test 50 alone|All 100, no split|
|---|---:|---:|---:|
|Primary|.327|.512|.722|
|Drop two noninvertible rows|.296|.474|.701|
|Independent across galaxies|.834|.839|.992|
|.15 dex shared|.332|.451|.655|
|.20 dex shared|.374|.451|.661|
|Stellar and gas correlation .7|.311|.438|.656|
|.25 dex total per component|.287|.466|.666|
|Disk factor .5 / 1|.355 / .265|.570 / .391|.779 / .584|
|Conditioned proxy|.299|.561|.820|
|Exact speed|.729|.876|.973|
|Exact masses|.941|.941|1.000 rounded|

A common shift can resemble evolution over a narrow redshift range. Calibration absorbs some signal as well as noise. Increasing the shared part at fixed total variance also decreases the independent part, so contrasts can improve. The last column shows why “no possible test on 100 galaxies” would be false. None of these diagnostics changes the gate.

**Independent checks.** A separate evaluator used SI units, local derivatives and the difference of squared separations in [linear.py](linear.py). It obtained .353 pooled and .333 with separate variances, .558 even for halved speed errors ([output](linear.log)). For the original six the [information argument](oracle.md) gives a numerical upper bound about .716 at size .05 even with exact speed, radius and component ratio under its stated priors. That result applies only to their six single-radius summaries and its specified observation channel.

**Decision.** No fit, no relative evidence, no predictive tail for a measured sample. Both simple alternatives would have the same normalized nuisance measures with zero additional fitted coefficients. The statistical gate cannot award either hypothesis a win.
