# LAW-0166 · Can DESI identify the kinetic signal?

**VERIFIED scope.** Independent survey audit for Agent A. [Protocol](protocol.md) and [hashes](protocol.sha256) preceded scoring. Shared inputs are the LAW-0165 expansion prescription, LAW-0166 cosine and integer helpers, and rational interval arithmetic. The survey evaluator separately assembles the history bounds and the distance integrals. This is retrospective. The directly quoted ratio check and the null deformation below are exploratory. Manuscript on hold.

**CONDITIONAL measurement.** Use the six anisotropic baseline bins of DESI Collaboration, [DR2 Results II, Table IV, p. 14](https://air.unimi.it/retrieve/00b2335f-93a3-4dcc-a767-924a9c2b6001/2503.14738v3_redu.pdf#page=14), [arXiv:2503.14738v3](https://arxiv.org/abs/2503.14738v3). [desi.txt](desi.txt) transcribes the printed means, standard deviations and within-bin correlations including the systematic budget. BGS supplies only the isotropic distance. LRG3+ELG1 supersedes separate overlapping entries. Retain all six eligible bins. Use the tabulated effective redshifts as points. Survey angular and spectroscopic calibration, tracer selection, fiducial reconstruction and the BAO compression are external. No raw detector rerun or independent event clock is claimed.

For flat FLRW let $E=H(z)/H_0$, $M=D_M/r_d$, $H=D_H/r_d$ (dimensionless in the residual), $D_H=c/H(z)$. A common sound ruler cancels in

$$
F=M/H=E(z)\int_0^z\frac{du}{E(u)},\qquad
R(F)=\frac{M-FH}{\sqrt{s_M^2+F^2s_H^2-2F r s_M s_H}}.
$$

**VERIFIED algebra.** The squared denominator is the variance of a linear contrast at each fixed prediction. It avoids treating the ratio of noisy means as a Gaussian variate. The power to test absolute distances and relative normalizations across bins is deliberately discarded. Both histories have $(\Omega_m,\Omega_r,D_0)=(0.3,0.00009,0.69991)$. The constant control sets $D=D_0$. For the trial, with $a=1/(1+z)$, $u=a^3 d\delta/d(H_0 t)$, the inherited equations in derivatives by $a$ are

$$
E^2=0.3a^{-3}+0.00009a^{-4}+D,\quad
u'=2.1a^2\cos\delta/E,\quad
\delta'=u/(a^4 E),\quad D'=-u^2/a^7.
$$

**CONDITIONAL bounds.** Start at $a=1/1100$ with zero $u,\delta$ and impose $D(1)=D_0$. For this branch $E\ge\sqrt{0.3}a^{-3/2}$ implies $|u|\le 2.1a^{9/2}/(4.5\sqrt{0.3})$, hence $|\delta|\le (2.1/4.05)a^3$ and $D-D_0\le (2.1)^2/(3\cdot4.5^2\cdot 0.3)<1/4$. Thus the cosine is positive, $u,\delta,1/E$ are increasing and $D$ decreases. [compare.py](compare.py) intersects monotone bounds seven times, integrating powers of $a$ exactly. Each cell uses endpoint bounds for $1/E$ times the exact integral of $a^{-2}$, including the fractional first cell. Re-evaluate the background at the exact quoted redshift and bound $D$ by adjacent nodes. Integer divisions and square roots round out. These are numerical enclosures conditional on the inherited solution and the printed input digits. They exclude observational uncertainty except as weights in the residual.

**VERIFIED arithmetic.** Rounded central summaries from [compare.log](compare.log) follow. R and Λ denote rolling and constant predictions. The last column is $(F_R-F_\Lambda)H/s_{M-F_R H}$.

|Tracer|z|Reported F|F rolling|F Λ|Residual rolling|Residual Λ|Separation|
|---|---:|---:|---:|---:|---:|---:|---:|
|LRG1|0.510|0.622 ± 0.017|0.59475|0.59057|1.619|1.880|+0.253|
|LRG2|0.706|0.892 ± 0.021|0.87511|0.87182|0.825|0.989|+0.162|
|LRG3+ELG1|0.934|1.223 ± 0.019|1.24218|1.24231|−1.013|−1.020|−0.007|
|ELG2|1.321|1.948 ± 0.045|1.96912|1.97935|−0.489|−0.713|−0.226|
|QSO|1.484|2.386 ± 0.136|2.31428|2.32983|0.498|0.380|−0.117|
|Lyα|2.330|4.518 ± 0.097|4.45866|4.50689|0.603|0.101|−0.501|

**VERIFIED sensitivity.** At 35,200 subdivisions the descriptive sum of squared residuals is [5.16516, 5.18829] for rolling and [6.20937, 6.22377] for Λ. At 8,800 the bounds are [5.13019, 5.22269] and [6.18784, 6.24544]. Ignoring negative correlations inflates the fine scores to [7.26338, 7.29580] and [8.72674, 8.74689]. As a cross-check, using the separately printed marginal F values directly gives [5.09587, 5.11822] and [6.03611, 6.05000]. Those means need not equal M/H evaluated on the two means. The largest projected separation is below 0.504 standard deviations. Its six-bin Euclidean norm lies in [0.63280, 0.64140]. No bin clears the predeclared single-error threshold. For a three-error separation at Lyα alone one would need a projected ratio error below roughly 0.016 at unchanged central predictions, about sixfold tighter.

**CONDITIONAL interpretation.** Defining $p=E_R/E_\Lambda$, the ratio $F_R/F_\Lambda=p(z)\langle 1/p\rangle$ uses weights $dz/E_\Lambda$ along the ray. Higher expansion therefore need not increase F. The low-z excess reverses between 0.706 and 0.934. The coarse mesh alone fails to establish the sign at 0.934. Both models survive this screen. The scores omit cross-bin covariance and are neither a full likelihood nor a detection significance. No calibration or model parameter was adjusted.

**REFUTED inference.** A present tangent in the DESI-preferred quadrant does not reproduce the preferred expansion trajectory. DESI II Eq. (9) uses a full $w_0+w_a(1-a)$ history. Its BAO-only preference is mild. Adding a CMB anchor and supernova data changes the constraints and the favored histories cross below −1 near z ≈ 0.4 (see the paper's discussion of phantom crossing). The inherited positive-energy canonical model has $1+w=u^2/(3a^6D)\ge0$ everywhere. A robust crossing with the same matter, gravity and continuity assumptions would rule it out. The combined-data likelihood remains **UNRESOLVED** here.

## Exploratory adversarial check

**VERIFIED counterexample, point-compressed data.** A continuously differentiable F would give $\partial_z\ln E=(\partial_z F-1)/F$ away from zero. Six bins cannot give that derivative uniquely. Inside the gap $(0.706,0.934)$ set $x=(z-0.706)/0.228$, $G=x^3(1-x)^3$ and perturb $h=1/E$ by $\epsilon G'(x)$. Leave all other redshifts unchanged. Both the perturbation and its first derivative vanish at the joins. Its integral vanishes. Even the separate M and H at every listed bin are unchanged. At z = 0.82, h itself is unchanged but its redshift derivative shifts by $-3\epsilon/(8\cdot0.228)$. With fixed matter and radiation the corresponding shift in $\partial_z D$ is $3\epsilon/(4\cdot0.228 h^3)$. This changes the kinetic test even with an unchanged local expansion value.

**CONDITIONAL rival.** Sufficiently small nonzero perturbations preserve positivity of D and its strictly positive redshift derivative on the compact gap for the rolling history. A general canonical scalar can realize this by integrating $(d\phi/dz)^2/\bar M_P^2=\partial_z D/[(1+z)E^2]$ and reconstructing its potential from the remaining energy. That extra freedom puts this rival outside the frozen cosine family. Exact degeneracy is only claimed for the compressed point observables. Actual survey windows or independent redshift derivatives could expose it.

**VERIFIED replay.** From the enclosing checkpoint run `bash survey/replay.sh` with Python 3.12.16 and z3-solver 4.15.4. [ident.py](ident.py) checks the polynomial joins, a sufficient positivity domain, midpoint slope change after clearing denominators and the continuous inversion identity in QF_NRA. [ident.log](ident.log) records negated queries. Differentiation, integration and physical reconstruction are analytical. The survey score itself uses integer and rational bounds. The strongest outstanding test is independently resolved expansion and rotation derivatives over the same redshift window.
