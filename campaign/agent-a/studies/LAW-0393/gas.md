# A second quiescent dwarf and a shared hydrogen rate

[Preregistration](https://github.com/prabhatg/no-time-physics/commit/1d11d69ba8a361112b3f353f4d7aa089d2d4d418) · [Inputs and likelihood](joint.py) · [Tables](joint.log) · [Separate evaluator](independent393.py) · [Interval checks](balls.log)

**The test.** Does one constant rate k per H atom fit two warm gas systems? The first is Leo T under [the corrected 0392 model](../LAW-0392/gas.md). The second is the transition dwarf LGS 3. [Miller et al.](https://arxiv.org/pdf/astro-ph/0108408) found no significant star formation over the last 100 Myr. This is the sense in which it is quiescent. Its gas still has noncircular motion. Before scoring, we chose it for the published single-component profile and maps. The data summaries were known, as was the earlier Leo T score.

## From the public profiles to two observables

* **Leo T.** Use the measured spatially decomposed warm dispersion $7.1\pm.4$ km/s from [Adams and Oosterloo](https://www.aanda.org/articles/aa/pdf/2018/04/aa32017-17.pdf). As in 0392, use the isothermal 350 pc reconstruction with $2.8\,10^5$ solar masses of neutral H and .0012 cm⁻³ ionized contribution. Thus $\bar n=.06428635$ cm⁻³. Interpolate the two cooling anchors 7 and 14.6 in $10^{-30}$ **erg** cm⁻³ s⁻¹ at 6000 and 7552 K by a sum proportional to $T^{.6}$ and $\exp(-118348/T)$. [Kim, Eq. 18](https://doi.org/10.1093/mnras/stab1222) and [Wadekar and Wang, pp. 2, 4](https://arxiv.org/pdf/2211.07668) support these units. One erg equals 624.150907446 GeV. These inputs supersede 0391.
* **LGS 3.** [Young and Lo, §§3.2–3.5 and Figs. 10–15](https://doi.org/10.1086/304909) give integrated H I dispersion $9.1\pm.3$ km/s, 2.7 Jy km/s flux, $4.2\,10^5$ solar masses of H I on their 810 kpc scale, and peak column $1.5\,10^{20}$ cm⁻² in a 35 arcsec beam (140 pc). Use the global line once. The resolved dispersions are a check on thermometry. They are correlated with the same data. [Public paper](https://iopscience.iop.org/article/10.1086/304909/pdf).

Fit a circular Gaussian to LGS 3's mass and peak. This is an approximate deprojection of the published profile, not a fit to raw visibilities. With $N=M_{\rm HI}/m_p$, column peak $N_0$, $r_o^2=N/(2\pi N_0)$ and intrinsic $r_g^2=r_o^2-(140\,{\rm pc})^2/(8\log2)$, the density is $n_0 e^{-r^2/(2r_g^2)}$ with $n_0=N/(2\pi r_g^2)^{3/2}$. This gives $r_g=228.27$ pc, $n_0=.09072$ cm⁻³ and $n_{\rm eff}=\int n^2/\int n=n_0/2^{3/2}=.032075$ cm⁻³. Extend over the whole Gaussian. Reconvolving with 64 arcsec gives a diameter 1.292 kpc at $5\,10^{18}$ cm⁻², between the observed 1.40 and .98 kpc axes but 10.3% above their geometric mean. The model misses ellipticity and unresolved clumps.

The LGS 3 cooling **assumption** per H in cgs is
$$C_L(T)=n_{\rm eff}\left[10^{-27.6+Z} T^{.6}
+x_e\,7.5\,10^{-19}\frac{e^{-118348/T}}{1+\sqrt{T/10^5}}\right].$$
Adopt $Z=-1.5$ and $x_e=.01$ as hypotheses. These are neither measured gas abundances nor determinations of the free electron fraction. Use H I as the H tracer, ignore the difference between H I and total H here and omit He, dust, ionization feedback and radiative transfer. The cooling law uses the [approximate metal and Lyα expressions in Eq. 2 and Appendix A](https://arxiv.org/pdf/2111.08025), with a hot continuation outside their secure range. For Leo T divide the volumetric cooling by $\bar n$. The two summaries concern different apertures. The bulk priors differ accordingly.

## Likelihood and conservative endpoint

Let $K_i(T)=m_H\hbar C_i(T)/3$ in GeV³ after cgs conversion. This is a deposited heat expressed as an equivalent rate. The balance law $3f_i k/(m_H\hbar)$ comes from the massive isotropic diffusion model. The two $K_i(6000)$ are 1.39908 and .611962 in units of $10^{-50}$ GeV³. Model combined ordinary and diffusive heating by
$$K_i(T)=f_i k+h_i K_i(6000),\quad
s_i(T,v)=\sqrt{7.1^2 T/6100+v^2},\quad
L_i=\exp[-(s_i-s_{i,\rm obs})^2/(2\sigma_i^2)].$$
The warm gas is stationary, well mixed and thermally closed except for radiation and the specified power inputs. A centroid shift alone does not broaden a line. v represents residual relative bulk and turbulent velocities. Fixed profiles do not readjust with T. The Gaussian likelihood of summary widths is our approximation.

Take $h_i$ independent uniform [0,2]. Average over equiprobable dispersions {0,2,4} and {0,3,6} km/s respectively. Calling these averages $M_i(k)$, the shared-rate likelihood is $M_1(k)M_2(k)$, conditional on independent measurement errors and the common assumptions. The alternative evidence is its average under $k\sim U[0,K]$. Use **one** rate prior. Multiplying separate Bayes factors would spend two. The null evaluates this same product at zero. Unknown common cooling errors would correlate the two inferences and have not been marginalized.

An additional construction avoids an ordinary-heat prior. Set $s_i^+=s_{i,\rm obs}+\Phi^{-1}(.975)\sigma_i$. With known bulk v, use
$$k\le\min_{i:f_i>0}
\frac{K_i\!\left(6100[(s_i^+)^2-v_i^2]_+/7.1^2\right)}{f_i}.$$
The heat functions increase over the fitted range and $h_i\ge0$. The simultaneous Gaussian upper events have at least .95 coverage by the union bound. Worst case over v is zero for both. For full transfer the two individual 97.5% endpoints are 2.83185 and 69.8274, so the **joint one-sided 95% bound is $2.832\,10^{-50}$ GeV³**. This passes the frozen $10^{-49}$ threshold. The extra system weakens the conservative figure relative to the old 2.296 because the confidence allocation changed. There is no independent gain at zero bulk. For unknown common f replace k by fk. Both f zero leaves no bound.

## Outcomes

All k entries below are multiples of $10^{-50}$ GeV³. $B_{01}=Z_0/Z_1$ favours zero when above one. The primary run used $K=100$ with $Z_0=.00926741$, $Z_1=.000637557$ in peak-normalized units. At equal prior odds **14.54 to 1 for zero** clears the threshold of ten. A posterior endpoint depends on the prior and heat-to-width Jacobian. It need not coincide with the simultaneous confidence construction.

$f_{\rm Leo}$ | $f_{\rm LGS}$ | Prior maximum | $B_{01}$ | posterior 95% | conservative 95%
---:|---:|---:|---:|---:|---:
1 | 1 | 100 | 14.536 | 9.101 | 2.832
1 | 1 | .1 | .948 | .09525 | 2.832
.1 | .1 | 100 | 1.515 | 69.05 | 28.32
.01 | .01 | 100 | .618 | 96.47 | 283.2
0 | 0 | 100 | 1 | 95 | unlimited
.1 | 1 | 100 | .687 | 29.20 | 28.32
1 | .1 | 100 | 38.77 | 9.785 | 2.832
1 | 0 | 100 | 46.53 | 5.518 | 2.832
0 | 1 | 100 | .303 | 68.19 | 69.83

Full transfer, broad prior. Cells are zero/heating odds at fixed velocity widths. Last two columns integrate Leo's v grid.

LGS 3 v km/s | Leo 0 | Leo 2 | Leo 4 | Leo mixture | posterior 95% (mixture)
---:|---:|---:|---:|---:|---:
0 | .0444 | .1695 | 2.957 | .0767 | 18.60
3 | 2.090 | 4.232 | 13.54 | 3.082 | 6.870
6 | 138.11 | 143.94 | 149.16 | 141.94 | .781

The v-dependent 97.5% endpoints are [2.832,1.940,1.323] and [69.83,23.95,.7753]. Take the smaller for each pair. LGS 3 can control the endpoint at v=6. Zero bulk there instead favours heating by 13.0 to 1 after marginalizing Leo's v. At fixed zero k, the LGS 3 weights for v=0,3,6 after seeing the line are .00062,.169,.830. Under the shared alternative they are .118,.797,.085. The width alone cannot distinguish these histories.

### Where the interpretation breaks

1. The central LGS 3 temperatures implied by v=0,3,6 are 10021, 8932, 5664 K, with Lyα accounting for 95.5%, 84.5%, .36% of modeled power. The metal approximation has a nominal range about 300–8000 K. **79.6%** of LGS 3's alternative evidence and 24.1% of Leo's come from above 8000 K. The LGS 3 cooling times are .046, .152, .814 Gyr. A 100 Myr quiet period cannot demonstrate equilibrium.
2. The resolved LGS 3 median is 8.5 km/s and the narrowest reported region 5.6, giving a local temperature below about 3800 K if reliable. A strict common T there would require global nonthermal width at least $\sqrt{9.1^2-5.6^2}=7.17$ km/s at the central values. **None of the frozen grid can do this.** Treat T as an effective one-zone temperature. Exploratory addition of 7.2 to the grid gives odds 22.60, while using only 7.2 gives 214.84. This is a model inadequacy, not a fifth independent observation.
3. Rescaling to Miller's $620\pm20$ kpc changes mass by distance squared and $n_{\rm eff}$ by inverse distance. Odds become 17.16 at 620. Changing Z to −2 or −1 gives 18.85 or 19.77. Changing $x_e$ to .001 or .1 gives 18.88 or 63.57. Results are conditional, especially the hot tail. A resolved two-phase thermal model with electron diagnostics and power transport could change the verdict. The heating preference does not survive reasonable bulk choices in either direction.

**Models.** The gas likelihood is identical for count inertia and modified inertia at identical f,k. No spectral variable enters it. A normalized prior on invisible inertia integrates to one. ΛCDM with the specified gas prescription and no kicks coincides with the point null, which is counted once. Neither odds nor a lower nominal input count demonstrate the material action. No emergent-versus-metric evidence gain follows.

## Numerical audit

[Main integration](joint.py) integrates in equivalent power at 240,000 thermal subdivisions then on a uniform rate grid. The 120,000 run agrees at the precision displayed. [Independent integration](independent393.log) uses a temperature ODE for the heat primitive, inverse root finding and adaptive outer quadrature. They share constants and the model. The evaluator's tiny lower temperature cutoff has negligible numerical effect.

[Arb](balls.py) uses 128-bit arithmetic. For each thermal slab bound the Gaussian over the entire width range and accumulate separate lower and upper step-function integrals in K. All likelihood windows at $k\in[l,r]$ contain $[r,l+2K_i(6000)]$ and lie in $[l,r+2K_i(6000)]$ at f=1. Monotonicity on thermal widths 0 to 12 follows directly from the positive metal exponent and $118348/T>1/2$ there for the Lyα derivative. The window tops are covered. Floating-point bisect only proposes a bracket subsequently certified with Arb. Integrate products of positive bounds over 50,000 rate cells. This encloses broad odds in [14.4863,14.5856], narrow odds in [.94634,.94980], and brackets the broad posterior quantile between 7 and 12. The extra digits of the quadrature quantile are numerical. None of these intervals encloses gas-model error.
