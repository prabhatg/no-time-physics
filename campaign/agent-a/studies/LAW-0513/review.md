# An independent challenge to the Hubble estimator map

[Decision record](gate.md) · [Independent evaluator](review.py) · [Outputs](review.log)

I received the frozen six-channel model, published targets and calibration choices. I derived the following tests separately, without using a supplied numerical implementation. They are retrospective checks. **The proposed mapping to all measured subsets fails Gate 2.** The issue already arises with perfect photometry. Different estimators take different moments of the gain. The number of channels does not determine which moment an experiment measures.

## Three signs from one gain distribution

Let $G$ multiply flux along the observed direction. With $n$ independent equally bright incoherent blocks, $k=6n$, the gamma law has mean one and

$$
\mathbb E[G^s]=\frac{\Gamma(k+s)}{\Gamma(k)k^s},\qquad
b_k=\log k-\psi(k)=-\mathbb E\log G.
$$

These formulas concern complete samples before measurement noise. Three estimators give the following transfers for k in the flow and 6 in the calibration region.

| Blocks in flow | Log-candle ladder | Surface brightness fluctuations | Expanding photosphere, linear H |
|---:|---:|---:|---:|
| 1 | 1 | 1 | .97941 |
| 2 | 1.02194 | .96362 | .98964 |
| 10 | 1.03940 | .93350 | .99792 |
| Infinite | 1.04375 | .92582 | 1 |

**Log-candle ladder.** With a geometric anchor and matched responses in each intermediate host, mean magnitudes give $H/H_*=\exp[(b_6-b_k)/2]$. This requires the same additive magnitude response at both interfaces of each intermediate rung. It can fail for luminosity-function edges, selected samples, spatial blending or integrated light. A simple control is a flux-weighted source sample. Weighting by G gives shape $k+1$ with the same rate k. The mean log gain increases by $1/k$, enough to reverse the effect in a selected near sample. This is an illustrative selection function, not a model of a particular survey.

**Surface brightness fluctuations (SBF).** The [LDN report, sections 3–5 and Table 4](https://arxiv.org/pdf/2510.23823) uses SNe Ia, SBF and megamasers in its baseline. Removing SNe Ia in V13 leaves the latter two. The SBF calibration uses red giant branch tips in Virgo and Fornax with the underlying tip calibration anchored to NGC 4258. The sample comprises 61 SBF targets out to about 100 Mpc. See also [Blakeslee et al.](https://arxiv.org/pdf/2101.02221) for the stellar variance measurement.

Take a Poisson population of stars with luminosities L independent of gain. In a resolution element with mean count N the mean flux is proportional to $N\mathbb E[L G]/d^2$ and its shot variance to $N\mathbb E[(LG)^2]/d^4$. Their ratio picks up the factor $\mathbb E[G^2]/\mathbb E[G]=1+1/k$. Grant identical underlying stellar populations, corrected noise, unresolved independent stellar gains and matched tip transfer between anchor and SBF calibrators. Then

$$
\frac{H_{\rm SBF}}{H_*}=\sqrt{\frac{1+1/k}{1+1/6}}\le 1.
$$

If the gain instead affects entire patches coherently, the spatial covariance changes and this formula need not hold. A maser distance based purely on angular and orbital data is invariant when these quantities are held fixed. Thus even a perfect network need not give the claimed constant positive shift. In particular, for the physically prescribed step scale near 105 Mpc the same-block limit is relevant to V13. Conditional on it, $66.094$ against $73.434\pm1.795$ gives 3.58 nominal standard errors propagating the input scale error independently and 51% normal design power. The alternate BBN input reduces this to 2.98. The precise domain assignments, tip selection, correlations and fit weights would have to be verified before treating this as a rejection.

A scale-free stress uses the two disjoint LDN paths O1 and O2. Their reported estimates are $73.11\pm.92$ and $73.45\pm1.78$. For ratio m, take $z=(O1-mO2)/\sqrt{\sigma_1^2+m^2\sigma_2^2}$. Their observed ratio is .9954. Treating O1 as saturated log candles and O2 as same-domain SBF gives $m=1.04375$, $z=-1.71$. With O2 entirely saturated distant SBF the ratio would be 1.12738 and z would be −4.39. This extreme limit contradicts the scale of much of the real SBF sample. O1 also includes a fundamental-plane contribution and O2 includes masers. Neither idealized ratio is an exact fit to those paths.

**Expanding photospheres (EPM).** The [SHF compilation, Table IV and Appendix A](https://arxiv.org/pdf/2601.00650#page=5) puts EPM in Pure Local. [Vogl et al., Eqs. 4–5 and Table 1](https://arxiv.org/pdf/2411.04968#page=3) infer $R_{ph}/D_L$ from the square root of observed flux divided by modeled photospheric flux with a redshift correction. Keeping colors, redshifts, velocities and explosion times fixed, the inferred single-object H is multiplied by $\sqrt G$. Hence its mean factor is $\Gamma(k+1/2)/[\sqrt{k}\Gamma(k)]<1$ by strict concavity. Its variance in units of $H_*^2$ is one minus that mean squared. In contrast, fitting mean log H gives $\exp(-b_k/2)$.

Using all ten published CMB-frame redshifts from Table 1, integrate the flat matter plus vacuum distance and optionally correct redshifts by dividing $1+z$ by $1+v_{pec}/c$. For the frozen crossover use $c\sqrt{\omega_r/2}/(100\omega_m)$ in Mpc, neglecting vacuum at equality. This follows from $a_{eq}=\omega_r/\omega_m$ and equal matter and radiation terms. The script uses $T_0=2.7255$ K, $\omega_\gamma\simeq2.473\times10^{-5}$ and 3.04 fully relativistic species. Both BBN inputs with or without that velocity correction give six stars with one block and four with two. The hypothetical equally weighted H estimator gives **.98350**, with RMS single-source standard deviation .18084 and gain-only SE .05719 for the mean in units of $H_*$. The actual fit uses a joint likelihood of multiple epochs with velocity and explosion-time uncertainties. Its reported additional scatter $1.2^{+1.1}_{-.7}$ percent applies to a component *uncorrelated* between epochs (sections 6.1 and 6.3). The proposed gain is perfectly correlated across a given star's epochs. A direct sigma ranking against that posterior would be invalid.

## Other groups and early physics

* The [SHF compilation, Tables III–V](https://arxiv.org/pdf/2601.00650#page=5) mixes GW sirens, time delays and dispersion measures in Local ΛCDM. Pure Local also contains masers and chronometer-based calibrations with optical tracers. CMB–SHF contains equality, BAO-derived and SZ plus X-ray information. Holding the geometry fixed protects an ideal time delay, but galaxy catalog incompleteness, magnification priors, and any extension of the optical kernel to other frequencies each require their own response. The category averages use inverse variance weighting. When individual mean predictions differ, the response of the average requires the method-specific means, selection cuts, weights and covariance adjustment. The three names are insufficient.
* For ideal FLRW geometry $D_M H/c$ in the Alcock–Paczyński test cancels the absolute scale. It can constrain shape without determining $H_*$. BAO also constrain $h r_d$. Interpreting the shape measurement as unaltered assumes no gain-induced redshift selection or environmental weighting that biases the reconstructed peak. The BAO+BBN number uses overlapping data and assumes early acoustic physics.
* If the five invisible sectors are cold, noninteracting, gravitationally coupled, adiabatic and dynamically identical, their linear stress is that of one total cold component. The visible baryons couple to photons before drag. Treating all six as identical pressureless fluids through recombination would erase that distinction and invalidate the calibration. Standard CMB transfer additionally needs recombination, perturbation initial conditions, relativistic content, lensing and reionization. [Planck Table 2](https://arxiv.org/pdf/1807.06209#page=16) constrains the total cold and baryon densities under a specified model. No CMB observation of a multiplicity of five follows. A single dark fluid at five times baryon density has the same linear spectra under these conditions.

### An acoustic consistency test with the covariance retained

[DESI DR2 II, Eqs. 2 and 17](https://doi.org/10.1103/tr6y-kpc6) give $\Omega_m=.2975\pm.0086$, $p=h r_d=101.54\pm.73$ Mpc with correlation −.92 and an approximate standard early-physics ruler. Multiply p by $\sqrt{\Omega_m}$ to remove h. The observed combination is **55.384 ± .461 Mpc**, with both derivative terms and their covariance included. The model at $N_{eff}=3.04$ predicts

$$
\sqrt{6w}\;147.05\,{\rm Mpc}\left(\frac{w}{.02236}\right)^{-.13}\left(\frac{6w}{.1432}\right)^{-.23},\quad w=\omega_b.
$$

With [Cooke et al., Eqs. 12 and 14](https://doi.org/10.3847/1538-4357/aaab53) this gives **54.432 ± .065** or **54.672 ± .126 Mpc**. The BBN uncertainties are added in quadrature and propagated with net exponent .14. The nominal primary difference is 2.04 SE, power .066 at the locked threshold for a shift of that size. A ruler error of about .85% itself equals one observational SE. The approximation and altered neutrino convention are not assigned extra error here. This is a diagnostic, with no fresh-data credit or joint score with BAO. The script reports Gaussian log likelihood relative to a saturated mean with fixed propagated variance and normal design power at the displayed discrepancy. Neither quantity corrects for model misspecification.

## Conservation and observational equivalence

Mean-one gain conserves total energy only in expectation. A finite construction divides the sky into M equal angular bins and normalizes their independent gamma powers by their common sample mean. Then the sum of gains is exactly M. One marginal is M times a Beta(k,(M−1)k) variable with second moment $M(k+1)/(Mk+1)$, tending to the result above. Radiation recoil still requires a momentum sink unless opposite bins are paired. Pairing equal antipodal beams gives zero net momentum but supplies an additional long-range angular correlation. No dynamics enforcing this distribution, coherence or the step in averaging has been supplied. Serial scattering normally composes maps rather than arithmetically averaging independent source powers.

An ordinary timed source emitting these same normalized patterns passes the same conditional tests. Alternatively a common differential magnitude zero point reproduces the mean ladder ratio without adding source scatter, and a whole-host gain preserves the single-source marginal while removing within-host scatter. Independent source fluctuations, patch correlations and a common calibration can be separated by measuring both within-host and between-host covariance and the SBF-to-candle contrast at the same distances. The interpretation as counts of microscopic events remains underdetermined.
