# DESI DR2 | testing dynamics separately from emergence

[Decision before scoring](protocol.md) · [Inputs](desi_mean.txt) · [Full covariance](desi_cov.txt) · [36 checks](survey.log) · [Simulation](volume.py) · [Output](volume.log)

**Decision.** In the specified late-start stochastic model, the primary upper confidence limit on evidence relative to flat constant Λ is .01185. This clears the frozen ten-to-one rule in favor of constant Λ even accounting for Monte Carlo error. This limit describes the numerical integration of one discrete prior. It is neither a survey confidence level for emergence nor a precise posterior odds estimate. A fundamental metric and an emergent one with exactly the same stochastic observation law give a Bayes factor of **one**.

## Background and hypotheses

[0185](../LAW-0185/cosmos/README.md) gave $N_H^{-1/2}=1.38675\times10^{-122}$ versus $\Lambda\ell_P^2=2.84976\times10^{-122}$ for a Hubble-volume proxy. Their ratio 2.055 was $3(1-\Omega_m)$ at .315. The unit and the volume proxy are inputs. A count standard deviation of $\sqrt N$ does not by itself yield signed action increments or fix their coefficient. [0355](../LAW-0355/README.md), [0356](../LAW-0356/README.md) and [0357](../LAW-0357/README.md) already exhibit variation and noise ambiguities.

Use a homogeneous flat FLRW distance law and an unchanging comoving ruler, with no supernova or microwave likelihood factors. The fixed matter reference fraction .315 is a calibration convention shared by both hypotheses. Define $H_*^2=.315H_{\rm ref}^2$, dimensionless volume in $H_*^{-4}$ and $\lambda=\Lambda/H_*^2$. The constant reference has $H^2/H_*^2=a^{-3}+.685/.315$. For the stochastic alternative use
$$H^2/H_*^2=a^{-3}+\lambda/3,\quad \lambda=S/V,\quad
S_{i+1}=S_i+b B\sqrt{V_{i+1}-V_i}\,\xi_i.$$
The independent standard normals are drawn per shell. Amplitude $b\sim U[0,2]$ per history with no constant term. A zero-amplitude draw would be pure dust, not the constant Λ control. The reference $B=3(.685/.315)\sqrt{V_{\rm ref}}=.7209517084$ matches the present rms on the fully accumulated reference cone at b=1. $V_{\rm ref}=.0122126470$. The actual paths use their own evolving volume. The primary test starts at a=.25 with a full past dust cone and zero action, so the reference is a normalization and does not fix any realized present Λ. Initial random action is a separate stress test.

This is the [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274) stochastic-action idea under the specific initialization of 0185. See [Zwane et al.](https://arxiv.org/abs/1703.06265) and [Das et al.](https://arxiv.org/abs/2307.13743) for other prescriptions and cosmological tests. [Barrow](https://arxiv.org/abs/gr-qc/0612128) highlights anisotropy constraints on spatial fluctuations. We take a homogeneous history and do not evade those constraints in a general inhomogeneous model. Related public DESI work exists, including [a preliminary comparison with a validation warning](https://rmwalke.com/research/everpresent-lambda) and [a separate adjudication of selected histories](https://github.com/romainsimon/everpresent-lambda-adjudication). We do not adopt their numbers or claim a first DESI confrontation.

## The 36-dimensional presentation has rank 11

Use [DESI DR2](https://arxiv.org/abs/2503.14738) and the public [Gaussian data release](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) via byte-identical copies from [0384](../LAW-0384/survey.md). [survey.py](survey.py) verifies the original blob hashes. Write $x=\log(1+z)$, $M=D_M/r_d$ and $Y=(1+z)D_H/r_d$. For the six anisotropic bins take $x_iY_i-M_i$ and all pairs of $(x_j-x_i)Y_j-M_j+M_i$ and $M_j-M_i-(x_j-x_i)Y_i$. Divide each by its own propagated error. Call the matrix H. Equalities require a common Y and $M_i=x_iY$. The unused isotropic distance is also a null direction. Thus rank is 13−2=11. For $C=LL^\top$ use the first eleven right singular vectors of HL as rows of W, and apply $P=WL^{-1}$ to both data and model. This whitens the contrast information exactly. Taking 36 independent Gaussian factors would overcount it.

As a control, the old least-favorable nonaccelerating maximum is 2.672472 at .934. With seed 384811 and one million correlated draws, global p=.082128. The one-sided .05 decision stands. This is a test of a different null. It is not evidence for the stochastic model.

## Dynamics and likelihood

Compute $V=4\pi I_3/3$ with $I_j=\int^{\eta}a(\eta')^4(\eta-\eta')^j d\eta'$. Start with $I_j=a^4(2\sqrt a)^{j+1}\mathrm B(9,j+1)$ for past dust. Shift moments exactly by the binomial formula and add the new shell using midpoint scale factor and frozen left-edge H per log-a step. Tag all seven redshifts and today. A nonpositive H² at any grid point including today contributes zero to the evidence. This counts failure to produce the observations against the model. It does not renormalize by the number of survivors. In a control evolution with constant Λ the largest relative distance errors are .004414, .001115 and .0002795 at 8,32,128 steps per interval. Discrete survival is sensitive to the grid. These calculations do not certify a continuum stochastic limit.

For a simulated path construct the 13 distances in units $c/H_{\rm ref}$, including $D_V=(zD_M^2 D_H)^{1/3}$ and the published last pair in its reversed order. Multiply the simulated distances in $H_*^{-1}$ units by $1/\sqrt{.315}$. Put $y=P\,{\rm data}$ and $d=P\,{\rm path}$. Marginalize the common scale $A=c/(H_{\rm ref} r_d)\sim U[22,38]$. For $t=\|d\|$ and $\hat A=d\cdot y/t^2$ the relative likelihood is
$$ W=\exp[-\|y-\hat A d\|^2/2]\,{\sqrt{2\pi}\over16t}
[\Phi((38-\hat A)t)-\Phi((22-\hat A)t)].$$
The Gaussian normalization common to both models cancels. Integrating over seeds and amplitude instead of selecting the best seed implements the predictive complexity penalty. With constant Λ the 11-dimensional best scale is 26.27060 ± 1.98398, minimum χ²=10.61113 and $Z_0=.00151868422$. The full vector gives 29.92074 ± .08288, χ²=14.15426 and $Z_0=.0000109613441$. The compressed fit loses the common coasting direction and much of the scale sensitivity.

## Sampling uncertainty is decisive

Each comparison uses 131,072 independent histories. Seeds are 389001 through 389004 in the order shown. The evidence mean is extremely skewed. ESS below is $(\sum W)^2/\sum W^2$, a concentration diagnostic.

|Substeps and initialization|Survive|11D mean W|ESS|11D upper ratio|13D upper ratio|
|---|---:|---:|---:|---:|---:|
|32 zero, primary|49,348|2.20e−8|1.74|.01185|.03500|
|8 zero|55,425|1.90e−9|4.58|.01175|.03497|
|128 zero|45,182|7.47e−9|1.44|.01178|.03497|
|32 Gaussian|47,143|1.26e−9|2.33|.01175|.03497|

Bounds are one-sided marginal 95% Monte Carlo limits rounded upward. Primary crashes 81,724. The [log](volume.log) gives primary mean SE $1.67\times10^{-8}$, the individual prior-half results (11D upper ratios .02365 and .02351), and the full-data alternatives. Do not interpret reciprocals of raw means as stable odds. Conditioning on survival would change the model. At the primary survival fraction even dividing the upper ratio by the observed survival fraction gives about .0315 as a sensitivity.

**Bound proof.** For $38t<\|y\|-6$ every allowed scale leaves a residual norm above six, so $W\le e^{-18}$. Otherwise replace the CDF difference by one and substitute the lower bound on t. Use
$$ B_0=\min(1,\max(e^{-18},38\sqrt{2\pi}/[16(\|y\|-6)])) .$$
For independent $X=W/B_0\in[0,1]$ the exponential moment is bounded by that of a Bernoulli random variable with the same mean by convexity. Chernoff's lower-tail inequality thus bounds the chance of a sample mean ≤x at true mean p>x by $\exp[-nD_{\rm Ber}(x\Vert p)]$. Solve $nD_{\rm Ber}(\bar X\Vert p)=\log20$ on the upper side. Report $B_0p/Z_0$. This controls random integration error only. It says nothing about prior selection, missing physics, Gaussian survey compression or grid error.

## What a measurement of emergence would require

A measurable signature of this noise prescription is the conditional variance $b^2B^2\Delta V/(V+\Delta V)^2$ of the next λ, with conditional drift $-\lambda\Delta V/(V+\Delta V)$. The standardized increments of $V\lambda$ are independent normals before survival selection, conditional on b>0 and the known past. Finite-bin residuals and their covariance are the appropriate test. A derivative-based $w=-1-\tfrac13 d\log\lambda/d\log a$ is singular at sign changes and the paths are rough. The Friedmann-only rule with separately conserved dust also needs compensating stress or exchange to satisfy the full Bianchi identity. It supplies no perturbation or growth likelihood.

For any law of recorded durations, angles, particle counts and overlaps predicted here, a fundamental metric model can retain the same stochastic histories and measurement kernel. If $P_E(dR)=P_F(dR)$ then any statistic, including the entire DESI likelihood, has the same distribution under the two hypotheses. With matched priors their marginal ratio is exactly 1. This does not prove every conceivable emergent model is mimicked by every metric theory. It removes the claimed exclusive prediction in this programme. Neither time nor distance emergence is required by the results.
