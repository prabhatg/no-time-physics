# Does the predicted recoil feature appear in the measured aCORN bins?

[Decision saved before digitization](wish-gate.md) · [Pixel measurements and quadrature](wish.py) · [Numerical record](wish.log) · [Original veto](../LAW-0508/record.md) · [Previous projection](../LAW-0508/spectrum.md)

**It does not reproduce across runs.** The proposed veto preferentially removes protons with very little initial axial momentum. In aCORN that reduces one time-of-flight group around a particular electron energy, making the inferred angular coefficient a less negative there. The higher precision NG-C data have a small shift in the opposite direction. NG-6, an earlier run with different thresholds, has a positive contrast. Neither is an independent replication of the published overall coefficient. This is a shape check using a different summary of overlapping data.

## Measurements

The [2024 reanalysis by Wietfeldt et al.](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956316#page=5) gives a near-unchanged radiative-corrected a and, after recoil-order conversion, **$a_0=-.1053\pm.0018$** for comparison with leading-order beta predictions. Equating the older combined $-.10782$ to the zero-recoil coefficient misses this distinction. The conversion of the overall average is not a binwise correction. I used the plotted energy dependence directly, fitting away any common offset and linear trend. No independent statistical weight is given to either overall number.

I digitized 15 points each at 100, 120, …, 380 keV with 20 keV bin width. NG-C field directions in the 2024 Fig. 7 overlap, obscuring markers and bars. Following the fallback in the protocol, I used separate plots in [Hassan et al., Fig. 27](https://arxiv.org/pdf/2012.14379#page=41) and [Fig. 28 bottom](https://arxiv.org/pdf/2012.14379#page=42) for NG-C. For NG-6 I used 2024 Fig. 6, already combined over field directions. These releases differ slightly in correction procedure. A run contrast may include that difference. I did not find tabulated joint event counts and the necessary covariance and detector response for these figures.

The first arrays in the script are the measured vertical pixel centers and half-distances between statistical error caps. Pixel origin is the upper left, coordinates starting at zero. The two 1224 × 1584 images have vertical calibration pairs (143.5,604) and (609,1023.5) for $(0,-.20)$ in a, respectively. In the 1179 × 1584 image that pair is (150,382). For each marker I isolated a 15-pixel horizontal window at the tick-based position. I used a blue excess over green for the two blue point plots, and dark pixels with blue greater than red for the purple plot. I measured the weighted center of the thick central marker and the strongest rows above and below for the cap locations. The digitized arrays are supplied for offline replay. The original figures are the sources for checking those readings.

| Plot | Recovered inverse-variance constant fit | Published fit | Recovered / published $\chi^2$ for 14 df |
|---|---:|---:|---:|
| NG-C up | −.10830 ± .00197 | −.10834 ± .00197 | 13.94 / 13.80 |
| NG-C down | −.10697 ± .00187 | −.10690 ± .00187 | 17.45 / 17.20 |
| NG-6 | −.10874 ± .00299 | −.10898 ± .00301 | 19.93 / 19.76 |

## A shape statistic with no fitted height or tilt

Take simple means of five bins per band, with low, middle and high centers of 140, 240 and 340 keV. The coefficient contrast $D=\bar a_M-(\bar a_L+\bar a_H)/2$ is exactly zero for any affine background. Equal field weights give the NG-C result. The null assumes no remaining curvature. This is a stronger assumption than letting detector response vary freely.

| Plot | Low | Middle | High | D ± diagonal statistical error |
|---|---:|---:|---:|---:|
| NG-C up | −.10528 | −.10645 | −.10910 | +.00074 ± .00462 |
| NG-C down | −.09824 | −.11112 | −.10591 | −.00905 ± .00443 |
| NG-C equal-field average | −.10176 | −.10879 | −.10750 | **−.00415 ± .00320** |
| NG-6 | −.12200 | −.09893 | −.11071 | **+.01742 ± .00683** |

## Independent response calculation

The previous calculation integrated two transverse disks. I used axial components and integrated out the relative azimuth analytically. Use natural units in keV. For electron kinetic T, total E, momentum p and antineutrino energy $q=782.33-T$, set $z=|p_{e,z}|$, $u=|p_{\nu,z}|$, $e=\sqrt{p^2-z^2}$ and $n=\sqrt{q^2-u^2}$. Require $e\le149.6$ keV to the precision of the electron aperture. The proton cutoff P is about 217.6 keV. Both are calculated using $e_{\rm charge}Br/2$ for 36.3 mT and the two collimator radii of 2.75 and 4 cm. Use this common ideal geometry as a proxy for both runs. A permitted relative azimuth has cosine at most $(P^2-e^2-n^2)/(2en)$. With $\theta$ the arccosine of that ratio clipped to [−1,1], set $J=1-\theta/\pi$, $L=-en\sin\theta/\pi$. The two unnormalized branch rates are proportional to

$$F(\beta)[E q J + a_0(L\pm z u J)]\,dT\,dz\,du.$$

This follows by changing the two angle cosines to axial momenta in the ordinary allowed-beta density. The simple Coulomb factor and $a_0=-.10687127$ match the prior inputs. The two lost fractions at each point are $[1+((z\pm u)/7.45381952)^2]^{-4}$. The opposing longitudinal branch contains nearly the entire loss. Reverse both longitudinal momenta and the prediction is unchanged.

Integrate over all true energies on a midpoint grid, with split Gauss–Legendre quadrature in z and u. Break the latter at the angular acceptance transitions and near $u=z$. Smear both group yields separately into observed bins with Gaussian $\sigma(T)=s\sqrt{T/(230\,{\rm keV})}$. There is no adjustment to measured a. In each observed bin write the integrated ordinary yields as $A+a(B\pm C)$. Invert their asymmetry by $a_{\rm inferred}=AX/(C-BX)$ on the marked yields and subtract the same no-veto calibration. This maps the effect into a shift of the measured coefficient, conditional on the ideal acceptance and on identifying the two flight groups by the two longitudinal signs. For events beyond about 400 keV true energy this identification becomes problematic. Removing this influx changes the predicted contrast by under .000001. The discretization check changes the contrast by .0000016 from order 10 with 1 keV steps to order 22 with .5 keV steps.

| Resolution s at 230 keV | Maximum opposite-group loss after migration | Predicted D |
|---|---:|---:|
| 15 keV | 5.56% | +.02199 |
| 20.6 keV | 4.66% | +.02074 |
| 30 keV, primary proxy | 3.53% | **+.01771** |
| 50 keV | 2.25% | +.01103 |

The 20.6 keV sensitivity check follows from the [NG-6 detector FWHM of 16.8% at 363 keV](https://link.aps.org/accepted/10.1103/PhysRevLett.119.042502#page=7) under square-root scaling. None of these choices is a measured full NG-C migration matrix. At the primary resolution an extra ±5 keV offset gives contrasts .01678 to .01834. The earlier 11.29% at 230–240 keV was a true-energy prediction. The largest predicted deficit after this migration occurs at measured bin center 220 keV.

## Error budget and challenge

For two run comparisons at two-sided family size .025 the Gaussian critical value is 2.498. Resolving the primary contrast from zero at 90% power needs a total SE of .00469. Conditional on diagonal plotted statistical errors, the Gaussian log likelihood relative to an unconstrained contrast is $-(D-D_{\rm model})^2/(2s_D^2)$.

| Run | No-veto residual in SE / log likelihood | Veto residual in SE / log likelihood |
|---|---:|---:|
| NG-C | −1.30 / −.84 | −6.83 / −23.35 |
| NG-6 | +2.55 / −3.26 | −.04 / −.001 |

The NG-6 control marginally fails the diagonal no-veto test. The difference between run contrasts is 2.86 statistical SE. Pooling would conceal this inconsistency. A two-pixel error on every center with signs chosen against the discrepancy can shift D by .00183 in NG-C and .00345 in NG-6. Also enlarging every half-bar by two pixels leaves NG-C 5.65 diagonal SE from the veto and NG-6 1.80 from the null. Treating the plotted errors as marginal standard deviations with **arbitrary correlations** gives the sharp upper bound $\sum_i |w_i|s_i$ for the contrast error. With the same pixel allowance the NG-C discrepancy then falls to 1.10 SE. Such a bound permits even statistical errors in separate field runs to be perfectly correlated. It is an intentionally extreme stress test. Common calibration offsets and linear energy drifts cancel. Neither exercise covers unknown coherent curvature. A hidden shape correction of at least .01093 in maximum bin magnitude would be needed to remove the full central NG-C discrepancy at fixed pixel readings and fixed prediction.

The publications identify an energy threshold change between runs. [Hassan et al., Sec. VI](https://arxiv.org/pdf/2012.14379#page=13) report approximately 1.2% of protons excluded in NG-6 and less than .02% in NG-C, with other changes in mirror and focusing response. The [2024 analysis, Figs. 4–5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956316#page=4) shows that radiative corrections depend on the specific time-of-flight separator. The calculation above does not propagate that separator, hard photons or recoil through trajectories. A simple Fierz-only rescaling $a/(1+b m_e/E)$ with $b=\pm.02$ generates under .000028 in contrast, an illustrative smooth rival only. The experimental corrections would need to be recomputed for a nonstandard spectrum.

A momentum-dependent collection probability set to the predicted retained fraction exactly copies each marked group count. At the observed bin level the slow-group efficiency need only fall as low as .96467 for the primary model. Conversely a compensating change in fast relative to slow response could obscure the veto. A useful discriminator requires independent group-specific trajectory calibration, time-of-flight sidebands, and the two-dimensional migration and correction covariance for each field orientation. The contrast disfavors a common fixed feature under the stated assumptions. There is no calibrated exclusion level for an arbitrary microscopic theory and no determination of when the first record was made.
