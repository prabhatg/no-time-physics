# Leo T and three clusters as calorimeters

[Forecast on GitHub](https://github.com/prabhatg/no-time-physics/commit/0f6712062218c5121997b3ac6bf27f2f6c453bd1) · [Gas and inputs](gas.py) · [Full scores and profiles](gas.log) · [Independent integration](independent392.log) · [Arb](enclose.log)

## Correction to LAW-0391 and to our own freeze

The inherited cooling numbers have the wrong energy unit. The earlier [Wadekar and Wang §II.C and Appendix A](https://arxiv.org/pdf/2111.08025) print GeV when adopting [Kim Eq. 18](https://doi.org/10.1093/mnras/stab1222), which gives **erg**. [The same authors' later paper, p. 2 and p. 4](https://arxiv.org/pdf/2211.07668) gives **both** 7 and 14.6 in units of $10^{-30}$ erg cm⁻³ s⁻¹. [Wadekar and Farrar, region 1](https://arxiv.org/pdf/1903.12190) give 3.8 in those units with a different cooling model. The conversion is $1\,\mathrm{erg}=10^{-7}\,\mathrm J=624.150907446$ GeV to the precision used. We make no inference about calculations internal to those papers.

At the old .07 cm⁻³, the two #827 endpoints become approximately **1.28 and 2.68 times $10^{-50}$ GeV³**. Withdraw the eight-order claim, its line-width translation and its associated vacuum bound. This does not alter the raw DESI fit. The new test below uses a different density and a one-sided endpoint. Its ceiling prediction **failed**. We retain the literal calculation as a diagnostic. The physically corrected test and all additional sensitivities are labelled amendments.

## What is observed and what is modeled

[Adams and Oosterloo, spatial decomposition](https://www.aanda.org/articles/aa/pdf/2018/04/aa32017-17.pdf) report warm H I median dispersion $7.1\pm0.4$ km/s. The integrated line is broader. We use the former once and approximate its sampling law by a Gaussian. Its spread is not a published likelihood of the heating rate. A uniform centroid shift cancels. Unresolved relative bulk or turbulent dispersion v adds in quadrature. Use the [published isothermal profile and thermometer](https://arxiv.org/pdf/2111.08025) $T(r)=T$ and $s_T=7.1\sqrt{T/6100}$ km/s. This compresses the spatial information into one warm-phase measurement. It supplies no independent radial temperature bins.

**Profile departure.** The figure supplies curves, not machine-readable radial samples. Instead of claiming individual digitized ordinates we reconstruct the core from the published isothermal halo and normalize to its measured warm mass. This changes how the density is obtained relative to the forecast. [Kim §2](https://academic.oup.com/mnras/article/504/4/5475/6258418) gives a Burkert halo with scale radius 709 pc and density 3.8 GeV/cm³ and warm neutral mass $2.8\times10^5 M_\odot$ within 350 pc. In this tracer model
$$\rho(r)=\rho_s/[(1+x)(1+x^2)],\quad x=r/r_s,\qquad
n_{\rm HI}\propto\exp[-(\Phi(r)-\Phi(0))/(6.9\,{\rm km/s})^2].$$
Integrate $4\pi G\int_0^r\rho(y)(y-y^2/r)dy$ for the potential change. Log-interpolate on 25 pc shells with a flat central cell. Use the approximate inner free-electron plateau .0012 cm⁻³ of Fig. 1 for ionized H. Ignore helium in this primary model, gas self-gravity and changes of the fitted density as temperature varies. Thus $\langle n_H\rangle=.0642864$ cm⁻³, from .172 at the center to .0309 at the edge. In the isothermal volume integral the total heat is exactly proportional to the integrated H count. Radial shape cancels at fixed gas mass and cooling anchors. It matters for local balance. If local cooling scales as $n_H^2$, the ratio of heating to cooling at global equality varies from .46 to 2.57. A steady mixed solution requires redistribution. Independent equilibrium in every shell would give a different bound.

The approximate metal law in Eq. 2 gives $4.30\,10^{-30}$ erg cm⁻³ s⁻¹ with this second moment and [Fe/H]=−1.74. The Lyα term of Appendix A with the reconstructed electron and H profiles gives $6.96\,10^{-30}$ at 7552 K, close to half of 14.6. These order checks support the unit correction. At 6000 K the H-only cooling time is .362 Gyr, long enough that steady state needs independent justification.

## Forward likelihood and decisions

Following the gas idea discussed by [Albertini, Nasiri and Panella](https://arxiv.org/abs/2409.02188), assume stationary in situ heating with no outflow or extra sinks. The new likelihood is our own. Set $C_0=7\,10^{-30}$ in cgs, convert to GeV and define
$$k_0={m_H\hbar C_0\over 3\langle n_H\rangle},\quad
H=h+f k_H/k_0,\quad
H(T)=A(T/6000)^{.6}+B\exp[118348(1/7552-1/T)].$$
The two anchors fix A=.98339046 and B=.95677021. This monotone interpolation absorbs the weak Lyα denominator into its normalization. Extrapolation beyond the anchors is a model choice. Solve for T and use the peak-normalized likelihood
$$\mathcal L=\exp[-(\sqrt{v^2+s_T^2}-7.1)^2/(2\cdot .4^2)].$$
Use $h\sim U[0,2]$ and v uniform on 0, 2 and 4 km/s. The rate prior is uniform from zero to the stated upper endpoint. Under the point null integrate the same h and v priors. With $K=f k_{\max}/k_0$, the alternative heat density is the length of $[0,2]\cap[H-K,H]$ divided by 2K. This pays for the rate range once. At K=0 take the null limit. There is no extra reward for a duplicate model name.

Calculation | Upper prior in GeV³ | $Z_0$ | $Z_1$ | $Z_0/Z_1$ | Alternative posterior 95% in GeV³
---|---:|---:|---:|---:|---:
Frozen literal units, diagnostic only | $10^{-51}$ | .17298 | .005956 | 29.04 | $8.84\,10^{-53}$
Corrected units, same prior | $10^{-51}$ | .17298 | .17406 | **.994** | $9.50\,10^{-52}$
Corrected, prior rescaled with units | $6.24151\,10^{-49}$ | .17298 | .005956 | 29.04 | $5.51\,10^{-50}$
Corrected, wider | $10^{-48}$ | .17298 | .003718 | 46.53 | $5.52\,10^{-50}$
Rescaled but h at most .5 | $6.24151\,10^{-49}$ | .0000232 | .00933 | .00249 | $5.08\,10^{-50}$

**Decision.** With the original parameter budget neither side clears 10. The corrected posterior hugs that narrow prior. The rescaled prior penalizes excessive heating and favours zero. Starving ordinary heat reverses the preference. The upper tail is cooling-sensitive. For the rescaled run 22.9% of alternative evidence comes from below 6000 K and 24.6% above 7552 K. Metal-only continuation gives a posterior endpoint $1.29\,10^{-50}$. The one observation constrains total heating. A, B and C and the angular rival at a common gas response tie exactly at $Z_1$ because the likelihood retains only the homogeneous heat. The first three cost one additional fitted rate relative to zero diffusion or ΛCDM, which both give $Z_0$ assuming identical gas physics. Any additional normalized prior on a completely invisible transport parameter integrates to one, even though the parameter still counts as supplied. This is not a cosmological model comparison or a spatial fit of any reservoir to Leo T.

**Interval validation.** On each of 12,000 thermal-width intervals from 0 to 12 km/s, [Arb](enclose.py) bounds each Gaussian on the entire slab and weights it by exact prior mass differences. The CDF numerator is $H_+^2-(H-2)_+^2-(H-K)_+^2+(H-2-K)_+^2$, denominator 4K. The last slab covers the whole compact prior. This encloses the literal odds in [28.952,29.130] and the corrected ones in [.9913,.9962]. CDF probes bracket each posterior quantile. The independent evaluator integrates twice in a power of temperature and differences the corners of a rectangle. Agreement concerns the stated model and constants. It cannot reduce profile uncertainty.

### A prior-independent conditional endpoint

For nonnegative h, cooling increasing with temperature, known f and Gaussian measurement, take $s_*=7.1+1.644854(0.4)$ and $T_*=6100(s_*^2-v^2)/7.1^2$. The pivot covers the true mean with probability .95, so $f k_H\le k_0 H(T_*)$ is conservative. Taking v=0 maximizes it. In a repeated experiment use the measured width in the pivot with the thermometer held fixed. This is a one-sided conditional construction. The upper credible limit may exceed this because the two procedures answer different questions.

Net f | v=0 | v=2 | v=4
---:|---:|---:|---:
1 | 2.296 | 1.719 | 1.286
.1 | 22.96 | 17.19 | 12.86
.01 | 229.6 | 171.9 | 128.6
0 | no limit | no limit | no limit

Entries are $k_H$ in $10^{-50}$ GeV³. For f=1 this improves $10^{-44}$ by about 436,000 at v=0. With density ±25% at fixed anchors the v=0 endpoint spans 1.84–3.06. With cooling scaling quadratically it spans 1.72–2.87. Using the 3.8 cooling normalization gives 1.25. A finite-age check for monotone warming from cold at constant density and without sinks adds $m\hbar k_B T_*/(2t)$ to the bound on $fk_H$ by integrating the energy equation. At ages .1, 1, 10 Gyr the endpoints become 8.44, 2.91, 2.36. Unmeasured transport can remove this constraint entirely.

## Three independent objects, one conditional plasma calculation

[Pratt et al., Table 1 and §2](https://eprints.soton.ac.uk/151971/1/pratt.pdf) give bolometric luminosity inside $R_{500}$, temperature $T_3$ in [.15,.75] of that radius and $Y_X=M_{\rm gas}T_3$. Use the first three complete rows. For $N_p=.75 M_{\rm gas}/m_p$, $y=N_{\rm He}/N_p=1/12$, $N_e/N_p=1+2y$, divide $L_1 m_p\hbar/(3N_p)$ in consistent units by
$$1+y/4+(1+2y)m_p/m_e\quad\text{or}\quad 1+4y+(1+2y)m_e/m_p$$
for independent common k or common $k_i/m_i^2$, respectively. Report the resulting proton k. Neglect binding masses and assume retained thermal energy from all species.

RXC | $L_1$ in $10^{44}$ erg/s | $T_3$ keV | $Y_X$ in $10^{13}M_\odot$ keV | Common k | Common fractional rate | Cooling Gyr
---|---:|---:|---:|---:|---:|---:
J0003.8+0203 | 1.88 | 3.87 | 7.69 | $6.36\,10^{-52}$ | $1.02\,10^{-48}$ | 62
J0006.0−3443 | 4.13 | 5.18 | 22.74 | $6.33\,10^{-52}$ | $1.02\,10^{-48}$ | 84
J0020.7−2542 | 6.52 | 5.55 | 22.41 | $1.09\,10^{-51}$ | $1.74\,10^{-48}$ | 53

These are conditional necessary ceilings in GeV³ under steady radiative balance. Simultaneous extrema of quoted errors multiply both ceilings by [.937,1.067], [.901,1.110], [.943,1.059] respectively. These boxes are not joint confidence intervals. $Y_X$ and temperature share data. Cooling times estimated with $T_3$ exceed a Hubble time and the second system is disturbed. No joint likelihood or robust exclusion follows. For comparison adding independent free electrons to Leo T's warm model would give $6.51\,10^{-52}$ versus $2.30\,10^{-50}$ under the two laws. Bound atomic electrons were never counted separately. No evidence here selects either species law.
