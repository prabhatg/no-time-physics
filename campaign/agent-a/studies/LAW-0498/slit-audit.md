# LAW-0498 · Recoiling slit and a conditional bound on timing information

**Finding.** Heating the slit reduces the coherence of opposite recoils. A thermal model reproduces the overall trend with a substantial cold-end discrepancy. The experiment measures one spatial Fourier component per preparation. It leaves the temporal sensitivity of a known single kick unmeasured.

## Inputs and convention

[Zhang et al., PRL 135, 230202 (2025)](https://doi.org/10.1103/93zb-lws3) ([published text](https://qoqi.nju.edu.cn/DFS/file/2026/03/20/20260320174705843cbyfdn.pdf?iid=102545), pp. 2–4) reports axial ground population $0.91^{+0.03}_{-0.02}$ from Raman sidebands after cooling. That would correspond to $\bar n\simeq0.099$ for a thermal distribution. The initial occupation varies with heating. Use the eight paired occupation and fringe estimates in [arXiv:2410.10664](https://arxiv.org/pdf/2410.10664), p. 18, Fig. 4b. The published caption specifies initial thermal preparations at 10.49 mK. Fig. 3a has conflicting marker assignments between caption and text. Fig. 4a follows active scattering at 6.7 MHz in 1 μs bins over 15 μs with visibility falling from 84(4)% to 23(4)%. Its precession, heating and excited-state antitrapping prevent reading this as free evolution after one kick.

Set $q=\hbar k$ for an axial photon, $x_0^2=\hbar/(2m\omega)$, $\eta=qx_0/\hbar=q/(2\Delta p_0)$ and $a=2\bar n+1$. The stated upper ground-state rms width $1.60q$ gives $\eta=0.3125$. Independently of the fringe heights, [Steck, Table 3](https://www.steck.us/alkalidata/rubidium87numbers.1.6.pdf#page=15) gives 3.7710 kHz for the rubidium-87 D2 recoil. Using the published axial frequency 36.0 kHz gives $\eta=\sqrt{3.7710/36.0}=0.32365$ for full projection. The nominal width implies 38.615 kHz under the same assumptions. These two calibrations may share apparatus errors. Retain both without fitting either, pending a projected wavevector, trap and width calibration with uncertainties.

The balanced photon count fringe has an interference term proportional to the overlap **amplitude**. With opposite kicks, its visibility is

$$
V=|\mathrm{Tr}(\rho e^{2iqX/\hbar})|
=\left|\int dp\,\rho(p-q,p+q)\right|
= e^{-2\eta^2a}
$$

where the last equality uses a thermal Gaussian with position variance $a x_0^2$. This follows by tracing out the atom. The exponent agrees with Fig. 4b. Squaring the overlap as printed in Eq. (2) would double the pure-state exponent with these rms widths.

## Descriptive replay

[slitcheck.py](slitcheck.py) records marker centers and bar extents in pixels, including the crop origin and axis calibration. [slitcheck.log](slitcheck.log) gives all values. These are readings of the preprint plot. The journal cites open data in ref. 32. I could not resolve that dataset from the accessible copy. No fitted curve was sampled. Rounding below is for readability.

| Mean phonons | Visibility ± plotted vertical bar | Width prediction | Frequency prediction | Predicted thermal phase QFI |
|---:|---:|---:|---:|---:|
|0.129|0.835 ± 0.014|0.782|0.768|0.311|
|0.400|0.711 ± 0.034|0.704|0.686|0.217|
|0.701|0.670 ± 0.029|0.626|0.605|0.163|
|0.766|0.684 ± 0.030|0.610|0.588|0.154|
|0.934|0.502 ± 0.032|0.571|0.548|0.136|
|1.337|0.466 ± 0.022|0.488|0.463|0.106|
|2.045|0.408 ± 0.033|0.370|0.344|0.077|
|2.656|0.282 ± 0.022|0.292|0.267|0.062|

Unweighted rms visibility residuals are 0.0463 for the width prediction and 0.0559 for the frequency prediction. Leaving the slit in its ground state for every row gives 0.3060. Treating the hot momentum width as a pure minimum-uncertainty wave packet, $V=\exp(-2\eta^2/a)$, gives 0.4117 and the wrong slope. That rival would require a squeezed position distribution at the readout phase. These descriptive checks test motional models. They cannot reject a competing rule for unobserved timing information.

The largest signed width residual is +0.074 at $\bar n\simeq0.766$. At the coldest point the excess is +0.053. Allowing a hidden horizontal bar of one marker radius there gives a prediction range 0.764–0.801 vs the plotted vertical range 0.821–0.849. Moving each center by up to three pixels per axis changes a width residual by at most 0.0086. At the hottest point the large asymmetric occupation bar alone gives 0.215–0.424. The bars are labeled one standard deviation. The first two horizontal bars are obscured and the third overlaps another point. The stress ranges carry no confidence level. Missing marginal errors, calibration uncertainties and possible preparation correlations preclude a calibrated family test under [the gate](gate.md).

Independent Gaussian jitter of 16.5 mrad at the signal phase would lose only 0.000136 in relative contrast. That rms was measured at the 1064 nm reference. It cannot calibrate signal visibility by itself. A uniform 5% contrast loss increases the width rms residual to 0.0631. Attenuation alone cannot explain a positive residual. Detector background, mode balance, axial projection, initial distribution and fringe estimator bias need independent checks.

## Information per known recoil

Take a single directed kick and define $\phi=\omega T$. Thermal position data are Gaussian with variance $a x_0^2$. Their classical location information $1/(a x_0^2)$ attains the spatial QFI. Immediately after the kick, the slope of mean position versus phase is $q/(m\omega)=2\eta x_0$ while momentum has zero slope. Thus ideal position readout locally attains

$$
F_\phi=F_T/\omega^2=4\eta^2/a,\qquad
K=\hbar\omega a/4,\qquad
16E_R K/(\hbar\omega)^2=4\eta^2 a.
$$

The ratio is $1/a^2$. The excess kinetic variance of a mixture carries no corresponding increase in accessible phase information. Directly, for number weights $p_j$ the phase QFI is $4\eta^2\sum_{j\ge0}(j+1)(p_j-p_{j+1})^2/(p_j+p_{j+1})$, omitting zero denominators. This follows from the nearest-neighbor momentum matrix elements in the kick frame. Geometric weights give the thermal formula, a single number state gives $4\eta^2(2j+1)$. The script independently evaluates the spectral sum and the thermal average of $e^{-2\eta^2} L_j(4\eta^2)$ at two truncations, 128 and 256. Both agree with the closed results to below $10^{-8}$ for all points and both calibrations.

At equal kinetic energy, $j=1$ predicts $V=0.5013$ and $F_\phi=1.171875$, whereas thermal $\bar n=1$ predicts $V=0.5566$ and $F_\phi=0.130208$. A test would alternate these preparations, verify the number weights independently, deliver a known axial kick and sample a small calibrated delay against a second oscillator. Resolve the full quadrature likelihood including detection blur, verify optimality or bound QFI independently by tomography. A suboptimal readout can always lose information. Standard timed quantum dynamics gives the same predicted split.

## What one finite harmonic can bound

For thermal states $(-\log V)F_\phi=8\eta^4$. Even without thermality choose a fixed phase offset so the mean of $\exp(i\theta)$ is real and positive, with $\theta=2qX/\hbar+\theta_0$. Translating the state changes the mean of $\sin\theta$ with slope $2qV/\hbar$. Its variance is at most $1-V^2$ by Jensen's inequality on the cosine. Cauchy–Schwarz with the position score gives

$$
F_X\ge (2q/\hbar)^2 V^2/(1-V^2),\qquad
F_\phi\ge 16\eta^4 V^2/(1-V^2).
$$

The second step assumes the stationary kick transfer. Either bound survives replacing true visibility with an attenuation-only lower bound. With the nominal width the cold point would give a phase floor of 0.3524 if exact, above the thermal prediction 0.3105. Reducing visibility by one vertical bar gives 0.3166. This is the same cold-end tension propagated through a nonlinear inequality, with no independent time observable. Measuring a phase-aligned second harmonic would replace the variance ceiling with the exact $(1-\langle\cos 2\theta\rangle)/2$ for the ideal distribution. A difference between this lower bound and a timing readout still requires readout calibration and the single-kick, stationary assumptions.
