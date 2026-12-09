# B137 acoustic-distance cross-check

This retrospective calculation starts from the published DESI measurements and the model descriptions preserved in the B137 recovery report. It reproduces both predictions and all four signed residuals to the six decimal places printed in the report. The input translations, implementation, grid selection and output here were produced independently after the results were known. [Historical report](https://github.com/prabhatg/no-time-physics/blob/be3e8858ec61daec11228381ce761eb6ce557c19/docs/B137-publication-recovery.md)

| Study | Scale calibration | Target | Flat ΛCDM prediction (pull) | Flat coasting prediction (pull) |
|---|---|---|---:|---:|
| G431 | Radial distance at redshift 2.33 | Transverse distance at 2.33, measured 39.71 ± 0.95 | 38.388248 (−0.893615σ) | 34.130249 (−3.958028σ) |
| G432 | Transverse distance at redshift 0.51 | Radial distance at 2.33, measured 8.52 ± 0.17 | 8.846720 (+1.389746σ) | 9.924762 (+5.637712σ) |

Distances are ratios to the baryon drag sound horizon, $r_d$. The high-redshift radial and transverse measurements have correlation −0.48 and covariance −0.07752. DESI IV reports statistical uncertainties at this step. The LRG1 angular measurement is 13.62 ± 0.25, including the systematics in DESI III's table. No high-redshift constraint from the combined DESI–SDSS analysis enters here. [DESI IV, section 7.1, equation 17](https://arxiv.org/html/2404.03001v3#S7) · [DESI III, table 18, LRG1](https://arxiv.org/pdf/2404.03000)

In a prescribed spatially flat expanding geometry, let $E=H/H_0$, $h(z)=1/E(z)$, and $m(z)=\int_0^z dz'/E(z')$. The two distance predictions are $D_H/r_d=A h$ and $D_M/r_d=A m$, with $A=c/(H_0r_d)$. The candidate supplies $E(z)=\sqrt{0.30(1+z)^3+0.70}$ and the coasting alternative supplies $E(z)=1+z$. Both calibrate $A$ on the same designated datum within each study. For G431 the transfer multiplier is $k=m(2.33)/h(2.33)$. For G432 it is $k=h(2.33)/m(0.51)$. With calibration $x$ and target $y$, the pull is $(kx-y)/\sqrt{k^2\sigma_x^2+\sigma_y^2-2k\rho\sigma_x\sigma_y}$. Uncertainties treat the model shapes as fixed. G432 adopts the handoff's zero cross-bin covariance assumption.

The radial datum at 2.33 enters both calculations. It calibrates G431 and is the target of G432. The two results therefore cannot be combined as independent evidence. They test relative expansion geometry with an externally supplied statistical ruler and chosen expansion histories. Neither $H_0$ nor $r_d$ is separately measured in these calibrations.

## Numerical reproduction

Run `python3 reproduce.py` with Python 3.8 or later. The script uses the standard library, reads `inputs.json` relative to itself and emits the full comparison on standard output. Numerical agreement can be checked against `results.json`. Floating-point last digits may differ across Python and math library versions.

The main calculation integrates in redshift by composite Simpson quadrature with 1,024 panels. A second calculation integrates in scale factor with 2,048 panels. The difference between their candidate pulls is below 5×10⁻¹²σ in both cases. Coasting uses its exact logarithmic distance integral. The signed coarse-minus-fine differences on the original independently selected 64 and 1,024 panels are −2.844×10⁻⁷σ and +1.779×10⁻⁹σ for G431 and G432 respectively. For comparison with the handoff's recorded magnitudes, an additional 128-minus-1,024-panel diagnostic gives −1.7746373×10⁻⁸σ and +1.1112×10⁻¹⁰σ, within 1.1×10⁻¹³σ of the historical values. This agreement does not identify the missing implementation or its panel counts.
