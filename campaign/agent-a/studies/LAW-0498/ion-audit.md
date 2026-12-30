# LAW-0498 · Independent ion audit

[Wolf et al., Nature Communications 10, 2929 (2019)](https://doi.org/10.1038/s41467-019-10576-4), Figs. 1–4, Methods Eqs. 9–13 and [PDF p. 4](https://iris.cnr.it/bitstream/20.500.14243/379817/1/prod_422671-doc_174225.pdf#page=4). The authors identify a Source Data file. I could read the article and image but could not retrieve the workbook. The amplitude scores below use printed estimates. The separate detuning analysis is retrospective manual digitization and sensitivity analysis. Run `python3 ioncheck.py` offline.

## What is transferred

The axial oscillator of one magnesium-25 ion has ω = 2π × 1.89 MHz. In the convention D(α) = exp(αa† − α* a), a pure impulse q has |α| = |q|√[ℏ/(2mω)]/ℏ. Thus E_R = ℏω|α|², K_n = ℏω(2n+1)/4 and the quantum information for a signed displacement along a fixed quadrature is 4(2n+1). The resonant experimental drive makes a displacement with a controllable phase. Rotation of a number state makes its direction immaterial. This equivalence presumes the harmonic, linear-drive approximation.

After displacement by A, free phase QFI is 4 Var(a†a) = 4A²(2n+1), by conjugating the number operator by D(A) for real A. For elapsed time the result is

    F_T = 4ω²A²(2n+1) = 16 E_R K_n / ℏ².

At A = 1.6 this predicts 1.4441 and 4.3322 × 10¹⁵ s⁻² for n = 0, 1 respectively. These are theoretical capacities. The experiment uses a physical drive as a reference. No independent duration information was extracted from those capacities.

## Displacement data and rival tests

At the paper's highlighted |α| = 0.59 the classical information estimates are 2.36 ± 0.30 and 5.37 ± 0.63. They use population slopes estimated by finite differences, quantum projection noise and a displacement scale calibrated with n = 0. The printed uncertainties are standard deviations. Use the gate's normal approximation and conservatively count two comparisons, each at two-sided .05/6, giving |z| = 2.6383. These retrospective scores are conditional on the reported settings and errors. Point selection in the original experiment, common calibration uncertainty and finite-difference bias have no extra correction here.

* Equal **measured** information misses by 3.01. Independent errors give z = 4.314. Even the largest possible standard deviation of the difference, 0.93 from the sum of marginal deviations, gives z = 3.237 and two-sided p ≈ .00121. This challenges a rival that also predicts equal accessible performance with the actual readouts.
* If the n = 1 **capacity** were capped at the ground-state value 4, the excess would be 2.175 standard deviations, two-sided p ≈ .0297. This misses the gate. Different efficiencies alone can separate measured information under equal capacities. An unrestricted common capacity cannot be inferred from these two lower probes.

The measured ratio is 2.275. The ideal binary return is R_n(x) = exp(−x) L_n(x)² with x = |α|². Its classical information (dR/d|α|)²/[R(1−R)] at .59 is 3.344 and 9.877, even for perfect detection. Their small-displacement limits are 4 and 12. The limits require care at a zero-probability outcome and the return cannot identify the sign at the origin. Affine offsets and contrast losses degrade the readout and can erase the small-signal advantage. The descriptive contrast F₁ − 3F₀ is −1.71 ± 1.10 under independent errors. Exact tripling of the practical estimator is no consequence of the law.

## A finite phase check independent of the Fig. 1 amplitude slope

Two opposite rectangular drives of resonant magnitude A = 1.6 and duration t_F enclose a wait T = 50 μs. Integrating the complex force in the rotating frame gives a residual magnitude

    β = 2A |sinc(δ t_F / 2) sin[δ(T+t_F)/2]|,

where sinc(u) = sin(u)/u and δ = 2πf is angular detuning. At small detuning the displacement gain is A(T+t_F) per rad/s, consistent with Eq. 3. Dropping pulse duration can bias absolute conversion. For a common β at a given detuning, eliminate it entirely between the two ideal returns using x = β². Then

    r₀ = exp(−x),     r₁ = r₀(1 + ln r₀)².

This finite relation requires ordinary oscillator dynamics and the specified measurement. The local QFI proposal alone cannot predict the full curve.

I used the Fig. 3a markers at the center and ±0.8 kHz, where both colors can be distinguished. From p. 4 rendered at 1191 × 1565 pixels with origin at top left, crop x = 400, y = 133, width 175, height 304 and enlarge 2.5 times. The local horizontal coordinates are approximately 229, 159, 300. Rows 700 and 29 denote populations 0 and 1. These visual readings allow a few pixels of ambiguity. The paper reports 1000 cycles per point and distribution fits. I have no binomial counts or fit covariance.

| Preparation | Center row | Minus row | Plus row | Center population | Mean of sides |
|---|---:|---:|---:|---:|---:|
| n = 0 | 55 | 301 | 261 | .961 | .624 |
| n = 1 | 172 | 554 | 572 | .787 | .204 |

Assume the center is the true return maximum and the population P_n = b_n + (c_n − b_n)r_n has constant nonnegative background b_n and positive contrast per state, with c_n the center population. The blue tails near ±4.8 kHz are below .10. Hence b₀ ≤ .10 is a loose nominal constraint. Let s_n be the side mean. A rival giving both preparations the same normalized response requires equal (s_n − b_n)/(c_n − b_n). The vacuum value is at least .609 and the excited value at most .259. Even perturbing every population by up to .08 in either direction, raising the blue offset cap to .18 and enforcing c₀ ≤ 1, the respective limits are .444 and .402. This is a sensitivity interval, without a confidence level. It challenges **equal finite response** under these assumptions. Equal local QFI is a weaker hypothesis.

For the ideal oscillator relation, assuming symmetric true detunings and a common residual magnitude on both sides, varying b₀ across 0, .04, .08 gives required b₁ ≈ .049, .069, .088. These values are of the scale of the red minima. This inversion is a consistency check with nuisance freedom. The blue sides differ by .060, so drift, centering errors, gain mismatch or detuning-dependent readout warrant explicit tests in a full fit.

There is a separate conditional bound without modeling offsets. If the reported populations represent smooth Bernoulli probabilities, the Fisher length between two settings is at least twice the absolute change in arccos √P. At least one red side lies at or below its side mean. Thus somewhere between −800 and 800 Hz the classical information for frequency is at least 2.42 × 10⁻⁶ Hz⁻² nominally, or 1.19 × 10⁻⁶ Hz⁻² with .08 perturbations. This uses the full measured response, including any detuning-sensitive systematics. It locates neither a central slope nor a free-time QFI.

Fig. 4 gives best overlapping Allan deviations 5.8 ± .3 and 3.6 ± .2 Hz, a resolution ratio 1.61. The interleaved cycles last 6.6 and 7.8 ms. Drift, averaging windows and correlations preclude converting the minima to an independent information ratio. A useful follow-up would vary T at fixed A, calibrate both readouts independently, record both signs of detuning with randomized order and jointly fit raw counts including center and pulse errors. The T-dependent gain would separate free evolution from pulse response. Standard quantum mechanics already predicts the transfer, so agreement alone supplies no discriminator for emergent time.
