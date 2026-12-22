# Independent check of the reserved mass score

I used the shared seed-401 draws from the original 0401 functions and independently read [ATLAS, Sections 5, 6.1 and 6.2, Tables 3–4](https://arxiv.org/html/2509.15066v1). I had the forecast, gate and draws. I wrote this evaluator before reading the primary score or its implementation. This is a retrospective cross-check. It does not independently reproduce the RG transfer or ATLAS reconstruction.

**Target audit.** The ATLAS combination uses 140.1 inverse femtobarns. Its cross section is 829.3 pb with statistical, systematic, luminosity and beam errors 1.3, 8.0, 7.3 and 1.9 pb. The luminosity calibration has 0.83% uncertainty. The published combination upweights 2015–16. The all-events 827.5 pb result is a different weighting, not independent data. Use the pole summary once, with no extra luminosity or cross-section likelihood.

The Top++ NNLO+NNLL extraction uses NNPDF3.1_notop for the principal mass and CT14 as a check. Both omit LHC differential top-pair data. The conventional PDF4LHC21 cross-section curve is not the principal mass fit. The 172.57 ± .29 GeV comparison relies on direct reconstruction, a different mass interpretation. ATLAS estimates a .12 GeV effect per 1 GeV mismatch between simulation and pole masses in the acceptance correction.

Table 4 gives 172.79 GeV with lower and upper widths 1.70 and 1.52. Contributions in that order are .55/.55 experimental, .89/1.00 PDF plus strong coupling, and 1.48/1.00 QCD scales. The theory errors dominate. ATLAS uses αs=.1180±.0010 for the baseline, compared with .1180±.0009 in 0401. Neither the isolated αs mass derivative nor a covariance with the 0401 inputs is specified by this table. Do not treat the whole PDF component as an independent additional αs error. CT14 on the same data gives 173.00 with widths 2.04 and 1.84. Use this as a replacement control only. The frozen two-piece approximation represents the summary rather than the original Bayesian extraction.

**Independent integration.** In [reverse.py](reverse.py), R=M−Y is mass minus measured mode, so its left side has the larger width for the ATLAS summary. Let q be its normalized two-piece density and Q its CDF. For each mass m the measured-mode CDF at y is 1−Q(m−y). With latent correlation r, the standard-normal rank of R conditional on the sampled standard-normal αs coordinate z is normal with mean rz and variance 1−r². This gives a valid sensitivity model with the original marginal widths. Positive r describes higher inferred mass at fixed observation with increased αs. Reverse the sign for a correlation with measured minus true mass. No measured copula is asserted.

For the free alternative, integrate over the experimental residual *first*. For each draw m average the lognormal density and CDF of m exp(δ) at y+R using the conditional R law, δ normal with rms .10. This keeps the shift Jacobian. Integrate each half-axis to 14 standard widths by Gauss–Legendre with 72 nodes and repeat with 88. The code checks normalization and agreement to 1e−11 on the finite ensemble. No such tolerance applies to the estimated predictive distribution in nature.

|Input, zero overlap|Two-sided p common / split / free|Common over split|Common over free|Power at +.070|
|---|---|---:|---:|---:|
|Table 4|.22510 / .30577 / .77095|.9510|2.0812|.8162|
|Rounded abstract|.22417 / .30493 / .77069|.9504|2.0775|.8167|
|CT14 replacement|.25724 / .33496 / .77956|.9732|2.2112|.7945|

Power uses the central 95% common predictive limits on **measured** mass, multiplying each true mass by exp(.070) under the alternative before the same additive instrument response. The baseline limits are 169.62 to 186.78 GeV. At r=±.5 the baseline common p spans .2145–.2353 and the common/free ratio spans 2.063–2.090. The broad shift rival can give the largest p and the lowest density simultaneously. No model is selected decisively, and the power target fails. No score here creates a physical gravity fixed point.

Recreate the exchange file in a working directory with 0401 predict.py and compiled path.so, then run python reverse.py. The exchange file can be discarded. See [reverse.log](reverse.log).

~~~python
from predict import inputs, sample
import numpy as np
d=inputs(seed=401)
np.savez('locked.npz',d=d,c=sample(d),s=sample(d,split=True))
~~~
