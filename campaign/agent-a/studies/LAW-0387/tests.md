# Two measurements and the power-host stress test

## Published CMB and BAO comparison

The [protocol](protocol.md) chose the Planck 2018 one-parameter extension with BAO. [Planck VI, abstract, §7.5 and Eq. 65](https://arxiv.org/pdf/1807.06209) gives $N_{\rm eff}=2.99\pm.17$ and reference 3.046. [Data](planck.tsv) · [Computation](data.py) · [Results](data.log). Approximate this marginal summary by a Gaussian, with other physics, free streaming, initial perturbations and the usual BBN consistency prescription unchanged. No separate BBN factor was multiplied. This is a test of a conditional radiation budget, without rerunning the CMB likelihood.

Let the occupied relativistic continuum carry the energy of one bosonic degree of freedom with temperature ratio $r=T_X/T_\nu$. Against one neutrino and antineutrino, the ratio of energy densities is $r^4/[2(7/8)]$. Thus the shift is $4r^4/7$. It is the integrated **energy** that must meet this assumption. The propagator normalization is a matrix element and does not count thermal states. A continuum could be empty, nonthermal or have a different density of states.

|Assumption|Predicted value|Pull|Two-sided Gaussian p|Likelihood vs baseline|Decision at 1.96|
|---|---:|---:|---:|---:|---|
|No added radiation|3.0460|.329|.742|1|Retain|
|r = 1|3.6174|3.691|.000224|.001163|Reject|
|r = 1/2|3.0817|.539|.590|.9128|Retain|

The upper edge corresponds to $\Delta N_{\rm eff}=.2772$ or r = .83456 under this model. It is a symmetric Gaussian test, without prior truncation at zero. Equal prior odds for the two thermal choices give about 785 to 1 for the cooler choice. The equal two-point prior has evidence .457 times the baseline. A continuous uniform r on [0,1] gives .700. The data do not favor either extension over the baseline. Planck already discusses thermal relic limits. The application here is to the specified population. The scale weights have identical conditional likelihood at a given r. No measurement of L or its prior follows.

**Abundance and coldness.** The radiation-only cases above cannot be all the cold dark matter at recombination. As a separate illustration, suppose one bosonic number density decoupled relativistically, survived without dilution beyond the standard temperature ratio and became nonrelativistic. With [PDG photon and critical densities](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-astrophysical-constants.pdf), $n_X=410.7(2/11)r^3$ per cm³. Matching $\Omega_c h^2=.120$ alone requires number-weighted masses 16.93 eV at r = 1 or 135.46 eV at r = .5. The relativistic Gaussian test above cannot be reused for that nonrelativistic epoch. In a collisionless population, $P/\rho$ is the energy-weighted average of $v^2/3$. For an illustrative coldness target below .001, at most .006 of energy can have momentum at least the mass. A relativistic distribution violates this. A genuinely cold population requires production, mass distribution, decoupling history and a structure-growth test. None is supplied by mixing scales.

## One more spacelike reading

For the [fixed rival from 0386](../LAW-0386/challenges.md) measure the complex field amplitude per calibrated sinusoidal static source, with known common normalization, known L and identical contact subtraction. Calibrate at $|\mathbf{k}|L=1$. At $|\mathbf{k}|L=\sqrt2$ infer the inverse response K including the specified contact. With $a=49/16$, $b=47/16$ and $r_z=b/(z+a+\sqrt{(z+a)^2-b^2})$ the rival adds $-\pi(.0003)z^3(1-z)r_z^8$. This is zero at calibration and **+8.247489145 × 10⁻⁷** in K at z = 2.

The [interval calculation](data.py) uses the negative-support onset above 8 and $A=\int h_-/s$ from [0386](../LAW-0386/moments.log). At z = 2 the added numerator lies between $2A/(1+2/8)$ and $2A$. Thus the minimal K lies in [.84259,.85997]. The response G itself falls by [1.1152,1.1620] × 10⁻⁶, about one part per million. For expected 3σ separation the combined standard error in K must be at most $2.74916\times10^{-7}$, or conservatively $3.71\times10^{-7}$ in G. Include uncertainty in L, wave number, source amplitude, gain, offsets and the correlated calibration reading. These are theoretical precision targets. No physical source coupling accurate to this level has been established. The result separates this pair only. An unrestricted rival can also match z = 2.

## What raises the success rate?

[Reader and independent check](records.py) · [Trial records](trials.tsv) · [Distributions](records.log). Use the [0386 exponent and clock conventions](../LAW-0386/clocks.md) and [record-only pulse](../LAW-0386/challenges.md). The common mechanism here is order sampling. The impulse tests direct links on a prepared geometry. It does not test any of the mixed inverse equations.

For $a(t)=(3t)^p$, set $D=4+4p$, $F(T)=T^D$ and $c(D)=\prod_{j=0}^3(D-j)/(2D-j)$. Color A has Poisson mean N/2. Form m disjoint pairs and estimate c by the fraction comparable divided by two. Solve for D. In color B generate independent Poisson increments of the nested past fractions at $1/3,4/9,5/9,2/3,.72,1$. These exactly realize the joint count law of the earlier probes. Use the inferred ages $(M_j/n)^{1/\hat D}$, including the same ordering and visibility gates. No host label, true age, exponent, redshift or density enters the reader.

The independent pulse is generated from the [previous aperture integral](../LAW-0386/reconstruct.py). Integrate the empty probability over x uniform in [0,2] then draw the binomial total. Equal records are used for both shot budgets and the first quarter of shots is shared. Write $R=(M_3/M_0)^{1/\hat D}$. The score is

$$Y=\frac{4E}{J\sqrt\pi}\left[\int_0^1 6v(1-v)(1+v(R-1))^{\hat D-4}dv\right]^{1/2}.$$

The exposure changes were frozen. The specific non-power host, nested random streams and 100,000-preparation check are exploratory. Seed vectors [387, host, log₂N, trial] plus a final 1 for the pulse. The high-statistics check uses [387,387,host,log₂N]. Missing outcomes count as failures. Each row has 32 primary preparations. Mean intervals are conditional Student intervals.

|Matter records N|Shots J|Within 3%|Mean [approximate 95%]|10th / 50th / 90th percentiles|Integrated success ± MC standard error|
|---:|---:|---:|---|---|---|
|2²⁴|8,192|13|.9912 [.9663,1.0161]|.927 / .985 / 1.065|.2902 ± .0006|
|2²⁴|32,768|11|.9910 [.9686,1.0135]|.926 / .976 / 1.073|.3222 ± .0011|
|2²⁸|8,192|19|1.0146 [.9995,1.0297]|.971 / 1.015 / 1.074|.4965 ± .0002|
|2²⁸|32,768|18|1.0127 [1.0022,1.0233]|.967 / 1.018 / 1.043|.7300 ± .0005|

Every primary matter reading was usable. The high-cost 18/32 has exact binomial interval [.377,.736]. The old 8/32 and fresh 13/32 use the same algorithm at equal cost. The difference alone is sampling variability. Primary pairs happen to decrease when only J increases. In the larger check, integrate the exact binomial CDF conditional on each of 100,000 independent record draws. A vectorized bisection and 20- versus 32-node Gauss quadrature agree to $10^{-9}$ on the score coefficient. Higher shot count helps on average. The quoted Monte Carlo errors exclude model and calibration error.

**Variance floor.** Conditional on the records, $E\sim{\rm Binomial}(J,q)$, so the relative standard deviation is exactly $\sqrt{(1-q)/(Jq)}$ and cannot be lowered by collecting more geometry records at fixed shots for this estimator. For matter $q=.067413726$. The shot floors are 4.109% and 2.055%. With $U(c,\log(M_3/M_0))$ the mean score at fixed counts, the leading record variance is

$$\frac{2c(1-2c)U_c^2+2(F_0^{-1}-F_3^{-1})U_{\log}^2}{N}.$$

The first term uses $m\sim N/4$ and the second uses nested Poisson covariance. The record standard deviation falls from .0691 to .0173. The finite-aperture limiting mean is 1.00365. This separates the $N^{-1/2}$ and $J^{-1/2}$ scales from asymptotic bias.

**A failure outside calibration.** Set $a(t)^4=[(3t)^8+(3t)^{12}]/2$. The host is a positive sum of the two volume laws. Normalize its cone terms with weights proportional to $3^{D_i-4}B(D_i-3,4)$ for $D_i=12,16$. Then $F(T)=\sum_i w_iT^{D_i}$ and the one-direction pair probability is $\sum_{ij}w_iw_j B(D_i+D_j-3,4)/B(D_i-3,4)$. Average the two aperture polynomials before exponentiating. This gives $\hat D\to16.6707$ and $Y\to.90793$. At the largest budget 4/32 pass and the integrated estimate is .1450. With both exposures diverging the success probability tends to zero. More records can sharpen a wrong answer.

**Time.** The matter gap median relative error changes from 2.07% to .881% in the primary runs. The clock rate is root-N at fixed interior epochs. An invariant transition over equal conformal windows still predicts 7/5 and 37/19 for radiation and matter, versus 1 for the flat density copy. Drift by the corresponding ratio erases the distinction. Equality of material standards and absolute units remain assumptions.

**Distance.** At age .5 and separation .8, common fraction $f=.1^{D-1}(.1+.2D)$ gives exact zero-count probability $e^{-Nf/2}$. In matter it falls only from .999790 to .996650. Reaching a 95% chance of even one common record requires total expected exposure $2.397\times10^{11}$ versus $3.525\times10^7$ in radiation. A single record does not imply an accurate distance. Coeval identification remains external. No comparison excludes a fundamental metric reproducing these records.
