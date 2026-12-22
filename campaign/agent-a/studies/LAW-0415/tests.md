# What the measurements decide

## Neutron EDM

Use the [PSI signed measurement](https://arxiv.org/abs/2001.11966) $0\pm1.1_{\rm stat}\pm.2_{\rm sys}$ in $10^{-26}$ e cm (published absolute 90% limit $1.8\,10^{-26}$). The two separate Gaussian response coefficients in e fm are [−.00148 ± .00014 ± .00031](https://arxiv.org/abs/2301.04331) and [−.0050 ± .0004 ± .0008](https://arxiv.org/abs/2607.10606). The latter involves a heavy-pion extrapolation and one lattice spacing. No pooling. For phase t and slope $-y\pm w$, use mean $-10^{13}yt$, variance $1.1^2+.2^2+(10^{13}wt)^2$. [Score and power](score.log) integrate the slope, compare to zero at the signed datum, and use a two-sided Gaussian null test of size .05. At large predicted effects the likelihood depends on the assumed slope tail near zero.

**Frozen first-order diagnostic only.** Equal weights for four central solutions. One downward log. Bayes factors below favor zero over the reciprocal response. An ideal relaxed axion with zero residual, setting the angle to zero by hand, static single memory, positive ratio and parity all have the same signed likelihood at this order. Pairwise factors among those zeros are one. These compare predictions conditional on the charged inputs. Neither the cosmological axion abundance nor a microscopic prior on fine tuning enters. A failed charged model is not rescued by this comparison.

|Prior on real x|First conversion|Second conversion|
|---|---:|---:|
|Fixed +10⁻⁶|1,783|1.812 × 10⁷|
|Uniform ±10⁻⁸|1.022|1.212|
|Uniform ±10⁻⁶|10.735|37.234|
|Uniform ±10⁻⁴|1,071|3,723|
|Uniform ±10⁻⁶ with charged stress|12.611|35.049|

The primary width passes the ten-to-one rule. The posterior central-input 90% absolute x quantiles at that width are $3.105\,10^{-7}$ and $8.677\,10^{-8}$. The branch point powers are at least .983 and .99999 respectively. A narrow input prior erases the preference. In particular **do not use these quantiles as physical bounds**. [Iterating the same one-loop equations](study.md) shows that the first term is a poor approximation on this scale. The aligned higher terms were checked after scoring. The stronger conclusion is algebraic loss of protection, independent of the odds.

[Code](score.py) uses normalized quadrature on both signs with cubic change of variable, checks 180 vs 256 nodes, and 80 vs 128 for charged stress. The stress takes 2,048 independent draws from the ten marginal input Gaussians truncated at five errors with seed 415, treating unpublished correlations as zero. Numerical re-enumeration finds 162 draws with two roots, 1,884 with four and two with six. Each draw carries equal weight split across its roots. The stress varies the calibration, without fitting to the neutron. At central inputs the 201-point charged SVD screen gives maximum pull .00828 among reciprocal branches for the primary width and .828 for the broad width. Polar reaches .054 for the primary width and fails the broad screen at 5.385. Do not count that broad polar interval as compatible. Power at zero is size alone.

## Single-memory test

The [quark phase input](https://arxiv.org/abs/2510.01312) is $1.139\pm.023$ rad at matching. The frozen nine-number model can yield only 0 or π for nondegenerate mixing. Zero is closer and outside the five-error screen. The formal Gaussian pull 49.5 corresponds to log₁₀ likelihood ratio −532.5 against a fitted phase, or −530.5 against a uniform phase on a circle. The latter is an illustrative normalized prior after the lock. Gaussian tails this far out are not measured. A 90%-power two-sided Gaussian discrimination would require only .351 rad for the nearer alternative. The failure is absence of weak CP.

Independently of those angles, in the up basis the heavy down eigenvector's charged component obeys $m_4^2|V_{u4}|^2\le (mm^\dagger)_{11}$ by spectral decomposition. For singular Yukawas ≤1 and $m_4\ge M_I$, the first-row deficit lies between 0 and $1.1593\,10^{-13}$. This bound is uniform and needs no fitted CKM phases. Compare the [2025 PDG CKM review](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf) direct sum .9984 ± .0007. The Gaussian two-sided p is .0223 relative to exact unity. The null therefore has mild tension under this summary, shared with SM unitarity. The likelihood anywhere in the predicted interval differs from exact unity by less than four parts in ten billion. Power to separate the heavy state from exact unity remains .05. The bound is independent in logic, but the charged inputs share source data. No product likelihood.

For deficit uniform on [0,h], use $\{\Phi(d/s)-\Phi((d-h)/s)\}/h$ at observed deficit d and standard deviation s. [Results](arrow.log) give zero/free 42.29 for frozen h=1, falling to .423 and .130 for illustrative .01 and .003. This is almost entirely prior volume. A freely adjustable deficit is a different model. There is no favored emergence interpretation.

## Experimental targets

Unless specified, 90% power means a two-sided size .05 normal test, requiring absolute shift about 3.242 standard errors.

* [n2EDM](https://arxiv.org/abs/2101.08730) at design σ $10^{-27}$ e cm needs $|\bar\theta|=2.45\,10^{-11}$ or $6.94\,10^{-12}$ after slope uncertainty. Current equivalents are $2.74\,10^{-10}$ and $7.75\,10^{-11}$. Other neutron experiments can scale these thresholds linearly with σ. No precision separates two exact zeros.
* [Oscillating neutron and Hg search](https://arxiv.org/abs/1708.06367). The static domain gives zero oscillation and drift, indistinguishable from a static clock rival at every frequency, LR one. No axion mass or crossing rate to convert into a nonzero signal. A known-phase targeted line needs amplitude/standard error 3.242, a blind scan needs its search penalty.
* Hg-199 and Ra-225 require nuclear Schiff response and atomic conversion with uncertainties. For an independently calibrated response k the target is $\sigma_d<|k\bar\theta|/3.242$. A molecular electron EDM probes additional CP sources. No parameter-free electron or nuclear conversion follows. Haloscopes require an axion coupling, mass and local density. A detection would challenge an axion-free inventory, without selecting this arrow.
* Superallowed beta and kaon decays would need a combined absolute sum error ≤$3.58\,10^{-14}$ even for the maximum deficit. LHC searches cannot produce the inherited heavy quark or a comparable right boson. Conditional on access to an unbiased squared right ub coupling, a polar vs parity test needs absolute error .128 and reciprocal vs parity $2.17\,10^{-5}$, including flavor and phase-space corrections.
* Six-qutrit lab control from [0414](../LAW-0414/design.py). Prepare two independent copies per trial. On the Schmidt leg of the encoded bridge compare uniform probabilities with (2/3,1/6,1/6) by measuring the SWAP sign. Symmetric probability is $(1+{\rm tr}\rho^2)/2$, giving 2/3 vs 3/4. Require at least 185 symmetric outcomes in 258 complete trials (516 preparations), size .047952 and power .900907. Failed or correlated copies invalidate this budget. Conjugation preserves purity, so no number of SWAP readings alone measures the odd sign. A calibrated Y reference would add information.
