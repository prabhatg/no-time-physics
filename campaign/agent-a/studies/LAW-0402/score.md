# Retrospective test of the frozen prediction

The [0401 protocol](protocol401.md) and [decision gates](gates401.md) precede this score. The ATLAS central result was visible during 0400 planning. Before scoring we expected weak discrimination because the common 95% band spans 15.91 GeV. The instrument is substantially narrower. The first step was to verify the archived 0401 files and regenerate the paired 8,192 draws with seed 401. [Hashes](inputs401.sha256) · [Replay quantiles](lock.log). All draws on both conditional paths converged. No parameter was fitted to ATLAS. The four rejected gravity cells in 0401 have no probability law for two real quark masses and receive no numerical evidence score.

## One observation

Use [ATLAS 2509.15066, §§5–6 and Table 4](https://arxiv.org/html/2509.15066v1) once, through the 13 TeV top-pair cross-section **pole** extraction, $Y=172.79^{+1.52}_{-1.70}$ GeV, NNPDF3.1_notop. The smaller error often quoted concerns direct reconstruction. Table 4 is more precise than the abstract. The experimental component .55 GeV includes luminosity effects. PDF with αs and QCD scales dominate. No extra likelihood for the same events, luminosity or the direct reconstruction. The published extraction has priors and theory choices. Our pre-specified likelihood approximates its summary. This is not a reconstruction of the original cross-section likelihood. See [independent observation audit](reverse.md) for the PDF, acceptance and calibration details.

Write $e=m-Y$. The density $q(e)=2\varphi(e/\sigma)/(L+U)$ uses $L=1.70$ on e<0 and U=1.52 otherwise. Its negative half has probability L/(L+U). Let Q be the CDF. For a measured outcome at fixed m the CDF is $1-Q(m-Y)$, so the longer tail is on the upper **observation** side. Average that CDF over the calibrated predictive distribution, then take $p=2\min(F,1-F)$. Average q over the same draws to get Z in inverse GeV.

Common uses one gravity term for both quarks. Split integrates the up-minus-down correction uniformly over ±.0002, recalibrating bottom and hypercharge at each draw. It does not vary two independent absolute couplings without conditioning. Free multiplies the common mass by exp(δ) with independent δ distributed as N(0,.10²). The normalized integrals penalize added freedom exactly once. No information-criterion surcharge or post-hoc shrinkage.

|Branch|Median true mass, GeV|Z per GeV|Two-tail predictive p|Z common / Z|
|---|---:|---:|---:|---:|
|Common|177.891|.044741|.22510|1|
|Split|177.793|.047045|.30577|.95103|
|Free log shift|integrated|.021498|.77095|2.08120|

A wide predictive distribution can have a large p and little density at the observation. No p below .05 and no odds above ten in either direction. The split/common and free/common ratios are about 1.05 and .48. The 95% **measured** common limits are 169.62 and 186.78 GeV. Multiply each latent mass by exp(.070) and repeat the instrument to get .81615 rejection probability. At −.070 it is .80695. Both miss .90. For a +1 GeV discrepancy power is .055 and for +5 GeV it is .199. Thus the survival of the mass test has little resolving power.

## Shared errors and reproducibility

ATLAS uses αs(MZ)=.1180±.0010, the forecast .1180±.0009. There is no isolated conditional slope in Table 4. In the overlap control let $g=\Phi^{-1}(Q(e))$ and z be the **same** standard-normal strong-coupling coordinate as in the input draw. With residual-rank correlation r put $u=(g-rz)/\sqrt{1-r^2}$. Use $q(e)\exp[(g^2-u^2)/2]/\sqrt{1-r^2}$ and $\Phi(-u)$. These are sensitivity assumptions on the aggregate error. No extra draw of the quoted PDF or αs error.

|Overlap r|Common p|Common/split|Common/free|Power +.070|
|---:|---:|---:|---:|---:|
|−.5|.2353|.9494|2.0903|.8003|
|0|.2251|.9510|2.0812|.8162|
|+.5|.2145|.9448|2.0632|.8326|

[Primary](score.py) integrates δ by Gauss–Legendre on either side of the mass kink (64 and 88 nodes, ten standard deviations). An [independent evaluator](reverse.py) conditioned on the same archived paths integrates the residual first with the lognormal Jacobian. Agreement to 2×10⁻⁸ for printed baseline and overlap rows is a numerical check. It says nothing about theory precision. Independent Sobol scrambles 402–404 plus the official seed span .924–.951 for common/split. [Checks](checks.log). [CT14 replacement and rounded abstract](reverse.log) change no decision. [Primary outputs](score.log).

## What would make a sharp test?

At this prior width even a 50 MeV Gaussian proxy gives power .865 for the .070 log alternative ([0401](../LAW-0401/power.log)). A two-sided Gaussian 5% test requires a displacement of 3.242 total standard errors for 90% power. Resolving 1% near 178 GeV requires ≤.549 GeV total. With .05 experimental this leaves .547 GeV for **all** other independent errors together. A 1 GeV miss needs .308 GeV total. A .50 GeV theory budget and .05 instrument would give .943 power for 1.78 GeV but only .512 for 1 GeV. [Design calculation](design.log).

Prioritize a scheme-stable physical branch, a constraint on mixed operators and crossover, and a controlled sequence of higher-order weak matching and running calculations. A 4 GeV order shift exceeds that .547 budget sevenfold. For a lepton threshold scan target 50–100 MeV on a short-distance mass with αs, width and threshold theory in one covariance. Predict that same mass, rather than promising a 50 MeV pole definition. No future improvement of the detector repairs a failed UV branch.

## A different question • can a single reading identify common dressing?

Exploratory diagnostic, after the locked score. Against the actual **split mixture**, even the most powerful size-.05 test using 25 MeV bins on the ATLAS observation has only **8.81%** power. Under equal model weights the best classification accuracy is **53.29%**. These numbers describe one scalar measurement with the Table 4 error, zero overlap and the frozen discrete ensembles. They do not describe sensitivity to one fixed .070 log shift.

[resolve.py](resolve.py) integrates each measurement CDF over bins from 145 to just below 212 GeV, including both outer tails. Sort by split/common likelihood ratio, randomizing at the last included bin so the common false-alarm probability is .05. Exchanging a unit of common probability from a low to a higher ratio increases power. The equal-prior accuracy is half the sum of the larger probabilities, or (1+TV)/2. At 100 and 25 MeV, total variation is .06583 and .06584. [Outputs](resolve.log).

There is a conservative check on lost sub-bin power. For any randomized test taking values in [0,1], its excess power is bounded by the integral of the positive part of the density difference, TV. Replacing a differentiable density by its bin means costs at most bin width times the integral of its absolute derivative in L¹, by bounding the oscillation separately in each bin. Each translated kernel rises to a peak below .248 per GeV and falls to zero. Mixture averaging cannot increase the integrated derivative beyond twice that peak. Thus continuous TV is at most binned TV plus 2 × peak × width and the sum of the outer tails. Numerically this gives **power below .129** at size .05 even for an unbinned test. The bound assumes the computed finite-ensemble bin probabilities. [Z3](exact.py) checks the pointwise test inequality and the finite margin arithmetic. No interval certification of the quadrature or population prior is claimed.
