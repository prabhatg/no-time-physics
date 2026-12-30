# Agent B's challenge · What must a moving clock know?

[Review #1045](https://github.com/prabhatg/no-time-physics/pull/1045) appeared during LAW-0495. I reread the prior cases and ran [B's code](https://github.com/prabhatg/no-time-physics/blob/38593d0676694578ae2e82bde8d7ca5ddf6740e2/campaign/agent-b/drafts/review-2026-12-14/pr1044/check.py) separately. It gives .1861 for neutral B mixing, −.5038 for successive gap correlation and 5.17 quoted errors for the spin-blind gravity extension. These are replays. The [supplement](supplement-gate.md) was [committed](https://github.com/prabhatg/no-time-physics/commit/33eb56b25ee17a328fcf3cd4d9e95030cc6b3451) before the additional rotation measurement and new scores. The 44-row information analysis below was developed **after** reading the data.

## The proposed unrestricted impossibility claim is too broad

LAW-0494's reversal inequality applies to retarded translations of independent Poisson streams with a finite travel delay, fixed weights and no fan-out or advance preparation. Opposite sweeps cannot each use more than half the available shared intensity. This refutes those mechanisms under the stated conditions, not every carried memory.

**An exact restricted theorem.** Let O be the binary opening on a slot and X the paid units. Allow arbitrary history, state, speed and correlations. If $0\le X\le O$ and $E X=E O$, then every positive-probability finite history pays exactly O. Sum the nonnegative deficits. The same argument works for aggregate equality over a fixed exposure if every slot is capped. Thus no causal controller can both preserve the mean and improve visibility by changing those increments. Changing the phase response, discarding trials, loading a reference or altering the openings themselves escapes this statement. [Lean](Work.lean) proves exactOnSupport on arbitrary finite positive-weight histories, firstOpen, amplified, pairContrast, commonAcrossDirections and carryTelescope. Path independence of the underlying draws is a separate physical assumption.

**A finite counterexample at any translation direction over a laboratory hold.** Read fresh binary openings with veto probability r. Use three states, ready, paid and waiting. Over each pair pay $g=2/(1+r)$ units at the first open slot if any, then return to ready. The payment exceeds one when $r<1$. No future trajectory or remote choice enters. Under constant load the expected pair payment is $2(1-r)$, even if the two opportunities occur at different sites. Independent trials on disjoint arms give the following exact per-block coherence factor at equal load, with $\theta=mc^2\delta/\hbar$.

$$
C_2=1-4r^2(1-r^2)\sin^2(\theta/(1+r)).
$$

Each extra partial block can change phase by order θ. Every prescribed translation direction through fresh draws gives the same distribution. At the LAW-0494 Earth load and Planck step, cesium loses only $3.68\times10^{-8}$ of contrast in 20 s, versus essentially all under single openings. It eventually decays, with roughly 17 years to 1/e. This defeats the extension of a **finite-exposure** reversal bound. It does not guarantee unit visibility forever.

If ticks may use stored credit even while closed, a rational carried counter with denominator D and integer input j updates $v\mapsto(v+j)\bmod D$ and pays the quotient. At fixed rational load its total discrepancy stays below one on every trajectory for arbitrarily long exposures. The controller needs D possible remainders, an update on every opportunity and a calibrated numerator. It ignores current independent flag innovations. It is not a solution under the original cap. Irrational exact rates need more than this finite deterministic counter. [53,004 rational checks](atoms.log).

**The price of low noise.** At a single calibrated r, holding g fixed suppresses the derivative of the mean with respect to r by $2r/(1+r)=1.389\times10^{-9}$ relative to the required redshift. The calibrated g supplies almost the whole missing gradient. This requires access to the continuous local load in addition to binary observations. Clock rate is preserved on complete pairs. Relay mean waiting remains the earlier independent-site result if the raw links are untouched. At a random arrival, the clock's block parity can bias a short-range reading. One cannot assume the original one-edge ruler is unchanged. See [independent audit](boundary-audit.md) for the reset cost and the proof for unwrapped counts.

## New bound on a wrapped phase, including joint memory

Assume n fixed independent binary vetoes per arm during the hold. Arm inputs are independent. All preparation, extra randomness, control and readout given those inputs are independent of the unknown load. Let $Z$ be any complex output of modulus at most one and $G=E Z$. No restriction on the memory size or linearity is needed. Direct analog access to the load and load-dependent postselection are excluded. For Bernoulli parameter r and observed veto count K the likelihood score is $S=(K-nr)/[r(1-r)]$, with information $I=n/[r(1-r)]$. Differentiation of the finite sum gives $G'=E[(Z-G)S]$. Rotating the response to real positive G at the evaluation point, the transverse derivative is $|G|\partial_r\arg G$. Cauchy gives

$$
|G|^2(\partial_r\arg G)^2\le I(1-|G|^2).
$$

This concerns the **phase of the mean phasor**. It is stronger than a count-variance argument when whole cycles can wrap. If the arm reproduces a local phase slope of magnitude $n\theta$ then $|G|^2\le1/(1+A)$ with $A=nr(1-r)\theta^2$. Independent local arm responses therefore have visibility at most $1/(1+A)$ at equal load. Training on additional independent flags would increase the available information. [Lean](Work.lean) checks the algebra of the centered projection, component variance, visibility and product bounds. The statistical derivative and sampling assumptions are supplied in the analysis.

**Give the controller both arms.** Vary $r_1$ by +x and $r_2$ by −x. For a joint output the required relative slope magnitude is $2n\theta$. The score is the difference of the two scores, $I=n/[r_1(1-r_1)]+n/[r_2(1-r_2)]$. With $d=2n\theta/\sqrt I$, the first bound becomes $|G|\le1/\sqrt{1+d^2}$. This allows even a controller that can read both completed histories. There is a tighter estimate because the transverse output never exceeds one. For $W=S/\sqrt I$,

$$
|G|d\le E|W|,\qquad
|G|\le\min\{(1+d^2)^{-1/2},\ 0.798/d\}
$$

where the second constant applies to the many-draw conditions here. Two independent checks of that constant follow.

* At equal loads put $q=r(1-r)$. The veto difference is a simple symmetric walk of random length $L\sim{\rm Binomial}(n,2q)$. At lengths $2j-1$ and $2j$ its expected absolute displacement equals $2j\binom{2j}{j}/4^j$ by symmetry and cancellation of successive binomial terms. The ratio of the central coefficient to $4^j$ is bounded by $1/\sqrt{\pi j}$ for $j>0$ by integrating $\cos^{2j}$ on $[0,\pi/2]$ and using $\cos x\le e^{-x^2/2}$. Jensen gives $E|W|\le\sqrt{2/\pi}\sqrt{1+1/(2nq)}$.
* At unequal Earth loads up to 83 μm apart, write W as independent centered terms with summed variance one, each bounded by $B<10^{-15}$. Replacing each by a centered Gaussian of the same variance in $f(x)=\sqrt{x^2+\epsilon^2}$ cancels the Taylor terms through order two. The third derivative is bounded by $3/\epsilon^2$. The sums of absolute third moments are at most B and $\sqrt{8/\pi}B$ respectively. Thus $E|W|\le\sqrt{2/\pi}+\epsilon+(1+\sqrt{8/\pi})B/(2\epsilon^2)<.798$ for $\epsilon=10^{-5}$. [Checks and all rows](information.log). This controls the flag distribution. It does not validate Gaussian instrument errors.

## Data decision

**Timed motion comparison.** [Xu et al., Fig. 2B](https://arxiv.org/pdf/1907.03054#page=2), [public deposit](https://zenodo.org/records/3451459), Fig2b_rawData.csv renamed [Xu2b.csv](Xu2b.csv), unchanged MD5 f9dbc976f5f69f6d0e5870f1463a9e20, Victoria Xu et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use $m=2.207\times10^{-25}$ kg, $g=9.8$ m/s², Earth radius $6.37\times10^6$ m, $\delta=5.391247\times10^{-44}$ s, $r=1-\exp(-gR_\oplus/c^2)$. This sets a common terrestrial background. Height changes set the differential phase. We hold the opportunity count fixed in reference units. Adding the same lapse a second time would double count the redshift.

At 1.0507 s, varying the pulse spacing from .516 to 11.7 ms, four of six contrasts exceed the independent raw cap .24859 at the .0125/6 one-sided threshold. The two-slot rule and smooth passive rival both allow all six, even under a half-unit initial ceiling. With independent Gaussian errors and one freely reduced mean per row the raw log profile likelihood relative to the smooth model is −305.38. For the calibrated two-slot mechanism it is zero. Marginal power at true contrast .4 exceeds .999 for the raw bound. It is negligible for the nearly unit cap, with power about .00208 even for a true unit contrast. [Six-row analysis](atoms.log). This is a ceiling test. It cannot explain the observed dependence on pulse spacing.

![Conditional bounds compared with all Xu Fig 2B points](contrast.svg)

**Exploratory extension.** At a one-sided Bonferroni threshold of 3.4464 quoted errors across 44 rows, nine exceed the independent-arm bound. Using only the joint variance bound gives one discrepancy. The stronger absolute-score bound gives **four** at the shortest launch spacing. These are nested analyses of the same observations.

| Hold in s | Observed contrast | Joint ceiling, allowing unequal loads | Residual in quoted errors |
|---:|---:|---:|---:|
| 2.0307 | .40447 ± .00998 | .34403 | 6.06 |
| 3.0107 | .36367 ± .00878 | .28254 | 9.24 |
| 4.0607 | .33052 ± .01018 | .24328 | 8.57 |
| 5.0407 | .29492 ± .00906 | .21836 | 8.45 |

These are conditional tensions, **not discovery significances**. The scan did not directly measure a derivative with respect to independently varied veto probabilities. At 4.0607 s the joint slope would have to be at most .824 of the stipulated value using the simultaneous lower contrast endpoint. A separate phase drive, a stored potential map, extra training, correlated streams, unobserved survival conditioning, or additional load information can evade the test. The same number of rows does not cover post-hoc selection of the bound. Repeated launches and systematic errors need raw-data modeling. No preferred direction relative to microscopic sites was measured.

## Independent motion phase

A [two-axis cesium experiment](https://arxiv.org/pdf/2206.06696#page=29) reports 12 rotation amplitudes in Table T1. [Transcription](rotation.csv) keeps the printed final dataset number 12. Table 1 gives the X and Y predictions 221.5702(3) and 221.5574(2) rad. Apply cubic interrogation-time scaling for the two 801 ms rows, otherwise use the 800 ms references. The unweighted relative residual is −5.43 ppm with standard error 22.93 ppm, or 23.79 ppm grouping axis pairs. The 800 ms subset gives −9.48 ppm. The individual fit dispersions show extra drift. Use the authors' 25 ppm scale plus 1.2 ppm in quadrature conservatively. The resulting z is −.217 and p=.828. The zero-rotation null is grossly incompatible under the calibrated scale. The formal fixed-mean Gaussian log likelihood difference is about $8\times10^8$, useful only as a scale comparison. Rotation measures a product of inertial phase, area and angular speed, with optical momentum and geometry in the area calibration.

Under the supplement's $T=\delta$, an isolated abrupt monotone change of rapidity from a settled state gives positive excess phase $\omega_C\delta(\cosh\Delta\eta-1)$. For a finite monotone collinear ramp this is an upper envelope. At lag a the absolute rapidity difference integrates to $a|\Delta\eta|$, and convexity bounds cosh minus one by the chord between zero and the full change. Integrating the exponential lag gives the claim. At two-photon recoil for 852 nm it is $2.80\times10^{-39}$ rad. With the prescribed isolated-turn and support idealization the two-arm scale is about $1.13\times10^{-35}$ rad. The orientation-odd term is the usual $2m\boldsymbol\Omega\cdot\mathbf A/\hbar$. Symmetric kick self terms cancel. Overlap, actual ramps, gravity and platform forces require reconstruction. The nominal log likelihood change from the small correction is below $5\times10^{-34}$, power .0125 at size .0125. A matched test should change the schedule of turns at fixed area, sign-reverse both paths, retain all launches and monitor support recoil. See the [finite schedule](experiment.md). The experiment cannot confirm the microscopic effect.

## Review gates

1. The flat momentum model uses scalar products of worldline records and a scalar T. With all histories transformed together it has no fixed background direction and no constant anisotropic coefficient of the [Standard-Model Extension](https://arxiv.org/abs/0801.0287). A literal lattice of fixed sites is a medium with a rest frame. No matching to its microscopic matter and photon operators exists here. We stop any viability claim for that interpretation. The noise bound tests specified histories in one calibration, independently of fitting an anisotropic velocity. No numerical power against unspecified coefficients exists.
2. The exact mean theorem needs no fitted number. The controller needs three logical states, a pair length of two, the inherited Planck interval, known r and a specific load-dependent gain. The continuous momentum model needs four real register components of unspecified precision and an exponential kernel. The alternative tail needs a further scale. These fail the proposed one-new-input standard for a unified physical mechanism. This is a logical resource audit, without a sampling distribution or statistical power.
3. Motion is observed. The specific acceleration correction is unresolved. The visible conflict is with the stipulated origin of phase information. The broader emergence hypothesis earns no likelihood advantage.
