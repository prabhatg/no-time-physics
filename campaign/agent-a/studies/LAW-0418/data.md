# Existing observations constrain parts of the rule

Read the [pre-fit choices](protocol.md), [score code](score.py), [numbers](score.log), [clock design](pilot.log) and [independent Holometer solution](c418.log). These are conditional reanalyses. None of the releases measures simultaneous clock and ruler resets. The earlier spectra and sensitivity scales were public when the question was chosen. There is no blind discovery claim.

## Likelihood

For predicted cross-power A X, data Y and covariance Σ, use the inverse-covariance inner product. The unrestricted estimate is ⟨X,Y⟩/⟨X,X⟩ and its noise SD is $s=1/\sqrt{\langle X,X\rangle}$. Project X off a nuisance column to fit its arbitrary coefficient. A Gaussian power-gain error k gives $s_A^2=s^2+k^2 A^2$ after marginalization. In the scalar likelihood use the full normalizing factor $s/s_A$ relative to zero. Integrate the ratio over uniform A on [0,1] for the free-model Bayes factor. A different prior, for example uniform g, changes this factor. The 95% upper endpoint solves $U=\hat A+1.64485s_U$ and is clipped at zero. Size .05 one-sided rejection of zero uses threshold 1.64485s and power $\Phi[(A-1.64485s)/s_A]$. The column A90 gives 90% power. Weak-signal Gaussian errors and instrument response condition all endpoints. The fitted A is a power, not a wave amplitude.

|Sample|Estimate ± SD|Upper 95%|A90|BF uniform vs zero|
|---|---:|---:|---:|---:|
|Holometer|.111804 ± .115234|.308001|.343649|.38969|
|O4a Hanford–Livingston|−7.6222e−8 ± 1.8724e−7|2.3176e−7|5.4794e−7|1.744e−7|
|O3 Hanford–Livingston check|5.0079e−8 ± 2.8338e−7|5.1620e−7|8.2929e−7|4.114e−7|

Do not combine these factors. The amplitude A=1 loses the optical tests under the specified transfer. For example A=10⁻⁸ remains compatible with the primary comparisons. The same fits apply to the register in fixed spacetime, so none awards emergence a likelihood gain.

## Two nearby Michelsons

Use all 2,413 released frequencies in [holo.csv](holo.csv), identical to LAW-0394, from the [Fermilab release](https://holometer.fnal.gov/data/holo_data_PRL2016.csv) and [2016 analysis](https://arxiv.org/abs/1512.01216). Use the supplied variance and .0287 correlation for consecutive neighbors only. The interferometers share all layers. The central splitter initializes each sortie, a passive end mirror preserves its history, and the projection is unchanged by reversal. With $T=2L/c$, $L=39.06$ m, convert the two-arm contrast to displacement by c/2. The [one-sided prediction](model.md) is $(8/15)A t_P L^2 |F(2\pi fT)|^2$. There is **no relay subtraction** in this data set.

The real null χ² is 2547.78. With k=.10 the unit-vs-zero likelihood ratio is 5.293×10⁻⁸ and nominal unit detection power .99999995. The imaginary fit is −.08112±.11523. Project a constant, rescale errors using the null scatter, or project the old squared-sinc shear template separately and U becomes .48254, .31327 or .56570. Sensitivity depends on shape. A free copy of X destroys identifiability.

One optical ambiguity matters greatly. An old packet may preserve its memory through recycling. If a history common to both arms drops out before the last directional accumulation, the new-innovation weight for k≥1 previous trips is $\log[(k+1)/(k+u)]$ with integral at most 1/(2k). For field weights $(1-r)r^k$ the sum of these amplitude bounds, including the fresh trip, is $(1-r)[1-\log(1-r)/2]$, or .004454 for illustrative r=.999. This is a ceiling for that component relative to fresh DC. An old *tensor* can project differently in different arms. Neither this cancellation nor the example r is a measured transfer. Deriving port and cavity boundary conditions is essential.

## Distant interferometers

Use [LVK data G2502630](https://dcc.ligo.org/LIGO-G2502630/public), Figure 2 spectra and two representative Figure 3 ASDs. [Original file hashes](sources.sha256), [selection](extract.py), [selected rows](gw.txt), [geometry](layout.py). Run python extract.py DIRECTORY on the original files to regenerate the subset. Use 30–50 Hz inclusive, the published flags where provided, finite positive errors and no extra veto. O4a HL has 599 bins with χ²=575.26. O3 HL has 490. Additional O3 HV and LV checks have 502 and 549. HV has very small zero-frequency overlap and fluctuates down by 1.82 SD. Its clipped zero endpoint is a boundary artifact. The [later search through April 2025](https://dcc.ligo.org/LIGO-P2600217/public) is context only.

Use the [published normalization](https://arxiv.org/abs/2508.20721), equations 2–8. Convert each released estimator to real strain cross-power by multiplying by $\gamma(f)3H_0^2/(10\pi^2 f^3)$ with H₀=67.9 km/s/Mpc, using the absolute factor for errors. With site tensors D,E from LAL, baseline r, direction n and $P=I-nn^T$, the propagating wave overlap is

$$
 \gamma(f)=\frac52\left\langle\cos(2\pi f\,r\cdot n/c)
 [2\,\mathrm{tr}(DP EP)-\mathrm{tr}(DP)\mathrm{tr}(EP)]\right\rangle_{\rm sky}.
$$

Evaluate around the baseline with 48 Legendre nodes and 12 azimuths. Halving the polar nodes changes results by less than 2×10⁻¹³. Check $\gamma(0)=2\,\mathrm{tr}(DE)$. For HL this is −.890668, whereas the released wave response varies roughly from −.572 to −.201. The synchronous prediction has no propagation phase. The tensor contraction of the two arm differences gives the constant template $(8/15)t_P\gamma(0)$ after strain calibration. Using the published energy-density limit directly would test a different process.

Assume conventional calibrated strain response for fresh, short round trips and no appreciable frequency dependence from the storage history after calibration. This has not been validated for a microscopic memory interaction. The primary bound is $|g|\le4.814\times10^{-4}$ approximately. Doubling the SD gives U=5.3974×10⁻⁷. Fitting a tensor background with energy spectrum proportional to $f^{2/3}$ gives 3.6798×10⁻⁷, fitting a linear strain tilt gives 4.4064×10⁻⁷. A free flat real cross-power is exactly degenerate for a single pair. Spatial decoherence or unknown response rescales the tested product. The terrestrial bound does not carry over unchanged to local fluctuations.

The weak-signal calculation rounds unit power to one and formally gives log LR₁=−1.426×10¹³. **That extrapolated likelihood is unreliable.** Unit strain ASD is 1.696×10⁻²² per √Hz. The two example median ASDs are 1.025×10⁻²³ and 8.146×10⁻²⁴. Their squared ratios to the model give budgets .00366 and .00231. These show the scale problem independently, assuming additive uncorrelated instrument power. At unit amplitude self-noise, calibration and veto selection could no longer be held fixed. The small-amplitude region dominates the stated uniform-prior comparison. No collaboration endorsement or official limit is implied.

## Matter against a cavity

The [renewed strontium lattice clock](https://arxiv.org/abs/2612.00620), Fig. 3 and Methods, provides a .6 s interrogation and a 40 cm cavity reference at order 1–2×10⁻¹⁶ fractional instability at one second. A positive optical delay lowers a locked resonance. Atom minus resonance therefore **adds** the optical and atomic fluctuations. For many short fresh optical trips the averaged projected field has unit low-frequency weight. The atom has mean weight 1 and second moment 2. Including the twice-cross contribution gives fractional variance

$$
 A(t_P/T)(1/5+2/9+2/9).
$$

Unit RMS is 2.406×10⁻²² at .6 s or 1.864×10⁻²² at one second. Servo transfer, shared oscillators, averaging and the interpretation of Allan deviations preclude a measured reset likelihood from that summary. In a design with 10,000 independent Gaussian shots, known SD 10⁻¹⁶ and a χ² upper-tail test of size .05, unit power is .05 to quoted precision. At the nominal noise mean square, both unit LR and uniform BF round to 1. **No empirical clock BF** is inferred. If the unknown white noise level is free in a single variance, A has zero independent rank.
