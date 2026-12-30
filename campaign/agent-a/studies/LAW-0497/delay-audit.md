# Independent audit · Which interaction does the detector time?

I used the [gate](gate.md), the two specified papers and an independent pulse calculation. [Script](delaycheck.py) · [per-case output](delaycheck.log). Two-sided nominal .05/3 corresponds to 2.394 Gaussian errors. The comparisons below use descriptive residuals when errors are not calibrated for the hypothesis. Log likelihoods in the script labeled “if normal” illustrate that assumption only.

## One port in a cavity

[Tomm et al., Eq. 1 and Fig. 1](https://pure.mpg.de/pubman/item/item_3502324_2/component/file_3502325/s41567-023-01997-6.pdf) · [journal](https://doi.org/10.1038/s41567-023-01997-6) · [data](https://zenodo.org/records/7610568) · [Fig. 1c source table](https://zenodo.org/records/7610568/preview/Fig1c___estimatedDelays%2BFWHM_g1.txt?include_deleted=0). The script transcribes the first two columns, preserving source order. Input intensity FWHM and output power peak delay are in ps. The longest pulse, 1,625.697 ps, yields a **164.649 ps** delay with no per-row error in that file. The 12 rows reproduce 144.022 ps mean and 26.899 ps sample SD. The caption reports 12 measurements and the text refers to ten different widths. The spread combines pulse shapes and experimental variation. Treating that SD as the uncertainty on one long pulse or as an error on the mean would change the test.

The reported enhanced lifetime T is 37.5 ps. The one-port limit is 4T = 150 ps. The aggregate residual is −.22 sample SD, compared with +2.57 for 2T and +5.35 for zero. The empty-cavity control was 29.2 ± .4 ps versus 31.7 ± 2.4 ps in the narrowband estimate. These are peak comparisons to the reference without the system. The QD result includes the cavity. Adding 29.2 ps to 150 ps would count it twice.

With angular detuning x, the article's lossless elastic transfer on resonance is

$$
r(x)=\frac{x^2-G^2-i\kappa x/2}{x^2-G^2+i\kappa x/2}.
$$

Here $G/(2\pi)=4.62$ GHz and $\kappa/(2\pi)=20.1\pm1.5$ GHz are cavity parameters. Its central phase slope is $\kappa/G^2=149.88$ ps. In the stated model $1/T=4G^2/\kappa$, so this agreement with 4T is a calibration identity. The actual test is the pulse output. For a transform-limited Gaussian field of width $s=\mathrm{FWHM}/(2\sqrt{\ln 2})$ I locate the dominant intensity maximum after Fourier propagation with field spectrum $\exp(-s^2 x^2/2)$. Separately the centroid is the incident spectral-power average of the phase derivative. For the longest pulse the model gives peak 149.555 ps and centroid 149.715 ps, a peak discrepancy of +15.094 ps. For the shortest pulse the two predictions separate to 107.92 and 119.05 ps. At almost identical widths of 135.09 and 137.09 ps the measured peaks differ by 43.55 ps.

| Fixed comparison across 12 rows | RMS peak residual (ps) |
|---|---:|
| Zero | 146.31 |
| 2T | 73.67 |
| 4T | 26.44 |
| One isolated lossless pole, finite pulses | 27.22 |
| Cavity with emitter, finite pulses | 21.70 |

The last two comparisons use the same pulse widths without fitting. The one-pole calculation uses $(x-i/(2T))/(x+i/(2T))$. The actual Gaussian drive is an approximation, with weak coherent light and a fit to the single-photon contribution. The paper reports cavity loss fraction about .036 and coupling fraction .93 into the cavity. The simplified lossless model ignores both. Neither the likelihood nor power for a comparison of the narrowest bandwidth is fixed by these data. Constant 4T works as a scale, with finite-pulse structure favoring the cavity descriptively. The paper's G does not calibrate a pair of independently switched poles at ±g.

## Light collected from a free atom

[Bourgain et al., Eqs. 1–3 and Figs. 2–3](https://arxiv.org/pdf/1210.0389) give a resonant shift of **42 ± 2 ns** using a Gaussian fit to scattered-photon arrival times relative to far detuning. The lifetime T is 26 ns. The field scattered into the collection channel has a pole amplitude proportional to $1/(x+i/(2T))$. Its central phase derivative gives 2T. A lossless through-port amplitude also has a zero in the opposite half-plane and gives 4T. The two limits, 52 and 104 ns, would miss by 5 and 31 quoted errors if treated as exact finite-pulse laws. Neither long-pulse approximation is adequate here.

I integrate the optical Bloch equations with dimensionless time $u=t/T$, $w=66/26$, $f=\exp[-u^2/(4w^2)]$, $b=\sqrt{0.1/2}$, coherence z and excited population P,

$$
z'=(-1/2+i\delta(u))z+i b f(P-1/2),\qquad
P'=-P-b f\Im z .
$$

Both start at zero. Use normalized detuning $\delta(u)=\delta_0-\alpha T^2u$, with the paper's fitted chirp $\alpha/(2\pi)=5$ MHz/μs. An unweighted least-squares Gaussian with free center, amplitude and width fitted to P gives **43.65 ns** at resonance and a centroid of 45.65 ns. With no chirp the fit gives 43.62 ns. A weak unsaturated pulse at the same width gives 45.11 ns. At ±.12 natural linewidths, the reported laser uncertainty scale, the fitted centers span 40.99–44.31 ns. The experimental baseline depends on the chosen far-detuned traces. Our illustrative average of ±2 linewidths shifts the reference by +3.35 ns. Both the raw and this baseline-subtracted center are within one quoted error of 42 ns. The authors' own measured-envelope calculation yields 42 ns with a fitted chirp. Neither their fitted prediction nor the estimate here is a blind replicate.

For a deliberately mismatched direct-plus-reradiated single output at the same total decay rate, the ideal one-channel input-output intensity in the same units is $f^2+4f\Im z/b+4P/b^2$. It gives a center of **84.09 ns**, still about 21 quoted errors from the reported center if model errors are ignored. Applying a universal four-lifetime shift to every detector fails. Ordinary scattering explains the difference through port selection, saturation and bandwidth. There is no contradiction with the four-lifetime limit in its own geometry.

The script doubles Fourier resolution and halves the Runge–Kutta step, requiring changes below $10^{-8}$ in stated units. That checks numerical stability only. Neither experiment measures conditional path recovery, repeated reuse without a reset, the transverse mass or a clock without an external pulse source and timing electronics.
