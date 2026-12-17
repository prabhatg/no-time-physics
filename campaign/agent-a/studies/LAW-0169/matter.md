# From the same sprinkling to visible matter

**CONDITIONAL transport rule.** Use the incoming unit timelike velocity as the axis at each step. In the future proper-time annulus $T/2<t<T$, choose the point of smallest relative rapidity Y, update the velocity to the new direction and propagate the particle with fixed rest mass m. T here is a memory horizon. The rule is Lorentz covariant in a supplied Minkowski approximation. It does not extract a preferred rest frame from an unmarked sprinkling. The initial velocity, the interval metric and the species mass are physical inputs. See [Dowker, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0311055) for the full search. The lower cutoff is a new dimensionless rule tested here.

**VERIFIED difference from the original search.** The [independent audit](diffusion/README.md) constructs a positive angular persistence example for the full ball. Its first search reveals a void in the next sampling region. In the annulus, two successive timelike steps each exceed T/2. Their combined proper length exceeds T by the reverse triangle inequality. This puts every new search outside all earlier regions. Conditional on each winner and its excluded region, Poisson independence gives fresh draws on **one** sprinkling. This argument is for one path. Two nearby paths can remain correlated.

## From order statistics to a diffusion scale

**VERIFIED distribution.** The count inside rapidity y has mean
$$
L(y)=\frac{15\pi}{64}(MT)^4[\sinh(2y)-2y].
$$
This follows by integrating $4\pi M^4t^3\sinh^2 y\,dt\,dy$. Thus $L(Y)$ is unit exponential, the direction is isotropic, and t is independent with mean $62T/75$. At $T=1/M$ there is probability .878972 of a first rapidity above .5, hence a speed change above .462c in the initial rest frame. Small-diffusion formulas cannot be applied there. A theory with no swerves at the identical density is a rival.

**VERIFIED common-record falsifier.** Choose the first two disjoint equal-exposure rapidity bins with L endpoints 0,1,2, and counts P,F. Then the event of skipping the first bin is exactly $I=1_{P=0}$. For the unsigned clock C=P+F and signed contrast S=P−F,
$$
\mathrm{Cov}(S/\sqrt2,I)=\mathrm{Cov}((C-2)/\sqrt2,I)=-1/(e\sqrt2)=-.26013005 .
$$
The first-bin win probability conditional on at least one hit is .731059. Independent signed action marks on these same points give **zero** covariance of their signed sum with I because the conditional expectation vanishes. This is a joint law to test with accessible bin records. No detector of Planck events is assumed. Rapidity bins and diamond lenses are different choices of region, which prevents inferring a cosmological correlation from this local identity alone.

**CONDITIONAL transport limit.** Write $C_4=\Gamma(5/3)(16/(5\pi))^{2/3}\,75/372$. Expanding L for $MT\gg1$ gives
$$
k=\frac{m^2 E[\sinh^2 Y]}{6E[t]}
\simeq C_4 m^2 M^{-8/3}T^{-11/3},\quad C_4\simeq .184254015 .
$$
The equality defines the one-step local rest-frame momentum variance rate in natural units. The continuous mass-shell diffusion is an approximation. For the Compton trial T=1/m, let $s=(16/(5\pi))^{1/3}(m/M)^{4/3}$. If W=L(Y), $q=sW^{1/3}$, then $q e^{-2q/3}\le Y\le q$ follows by bounding $\sinh u$ between u and $ue^u$ inside the volume integral. For $W\le200$, $q<6s$. On the remaining tail use $\sinh^2Y\le s^2W e^{W/10}$ for all tested masses. [Outward arithmetic](joint.log) bounds the fractional correction to the leading second moment by $10^{-23}$ at these masses. This bounds the one-step moment, not a full stochastic quantum field theory.

**VERIFIED scale elimination at leading order.** In the externally compensated or balanced equal-exposure model put $\sigma^2=\mathrm{Var}(\rho)=M^4/V$. With the Compton rule, the matter and source tests must obey
$$
k^3\,\sigma^4 V^2=C_4^3m^{17},\qquad
\frac{\Gamma_i}{\Gamma_j}=\left(\frac{m_i}{m_j}\right)^{11/3},\qquad
\Gamma_i=\frac{3k_i}{\hbar m_i^2}.
$$
This cancellation of M uses a trial action quantum and a particular memory law. Choosing T differently or turning off the coupling breaks it. The velocity variance per axis is $2\Gamma c^2/3$ at rest. The emergent count clock does not automatically supply that memory law.

| Particle | k (GeV³) | Γ (s⁻¹) | Axis velocity variance rate (m² s⁻³) |
|---|---:|---:|---:|
| .01 eV neutrino | 7.97×10⁻¹¹³ | 3.63×10⁻⁶⁶ | 2.18×10⁻⁴⁹ |
| .05 eV neutrino | 7.28×10⁻¹⁰⁹ | 1.33×10⁻⁶³ | 7.95×10⁻⁴⁷ |
| Electron | 3.82×10⁻⁶⁹ | 6.67×10⁻³⁸ | 4.00×10⁻²¹ |
| Proton or antiproton | 1.20×10⁻⁵⁰ | 6.20×10⁻²⁶ | 3.71×10⁻⁹ |

**CONDITIONAL bounds.** [Kaloper–Mattingly Eq. 21](https://arxiv.org/pdf/astro-ph/0607485) gives an order-of-magnitude $10^{-61}$ GeV³ benchmark near .01 eV. In the leading annulus model it needs $T/\ell\gtrsim2.82\times10^{15}$ at that mass. The Compton horizon readily passes. The [two LAW-0168 rates](diffusion/README.md) map to axis variance rates $2.58\times10^{-18}$ and $7.46\times10^{-18}$ m² s⁻³. At the proton mass our trial Γ is 4.97×10⁸ times the adopted collapse ceiling, at the electron mass .000536 times it. A universal k and universal acceleration variance have different species scaling. These are moment comparisons, with no automatic transfer of a collapse bound.

## Two independent obstructions

**VERIFIED compositeness.** For A equal masses, momentum conservation under summation requires
$$
k_{\rm CM} \le \left(\sum_i\sqrt{k_i}\right)^2=A^2 k_1
$$
for any covariance matrix, provided kicks of the constituents are unchanged by binding and there is no additional force noise. This is the triangle inequality in mean square. Applying the Compton rule to the whole object requires $A^{17/3}k_1$. At A=87 the excess over the bound is $87^{11/3}=1.293\times10^7$. Thus a scale-free prescription for isolated particles fails as a universal rule under these conditions. Internal binding and the microscopic identity of an elementary object are crucial. The [rubidium comparison](diffusion/README.md) tests the whole-atom assumption against an actual gas. It would need very inefficient conversion of the extra energy into measured temperature.

**VERIFIED more general constraint.** For identical constituents the effective T cannot decrease under grouping in this variance law. Independent constituents require $T(Am)=A^{3/11}T(m)$. With no other scale and unit coefficient the monomial $T=M^{-1}(m/M)^{3/11}$ gives only $9.51\times10^{-6}\ell$ at the proton. That violates the assumed large-horizon limit and gives even worse jumps than a Planck horizon. A common long T requires perfectly coherent kicks for exact grouping. This restricts these closures only. Dimensionless functions, matter state, dynamics of binding or nonlocal averaging could supply a hierarchy without a new fundamental constant.

**VERIFIED resolution challenge, exploratory.** Even providing the rule leaves open how to implement it with order counts. Take two externally fixed adjacent equal intervals of duration T at vanishing rapidity, and their enclosing interval. Let N be the mean small count, so the parent mean is 16N. The relative Poisson errors $\delta_i$ have variances $1/N,1/N,1/(16N)$ and the parent has covariance $1/(16N)$ with each child. Estimating $\cosh y=(L^2-t_1^2-t_2^2)/(2t_1t_2)$ from fourth-root durations gives leading error $\delta_{\rm parent}-(\delta_1+\delta_2)/2$ of variance $7/(16N)$. At the proton Compton scale and a rapidity with L(y)≈1 the signal $\cosh y-1$ is only $3.98\times10^{-50}$ against noise $2.71\times10^{-37}$. The ratio grows like $(MT)^{2/3}$. The simple three-count readout cannot resolve that angle. This is a fixed-probe test of one estimator, not a lower bound on adaptive ranking using all links. The successful kinematics assumes finer metric information.

## Visible-sector tests

**CONDITIONAL electromagnetic trap.** For two transverse kick coordinates, injected energy per time is $2k/(\hbar m)$ with k in eV³, m in eV. For an ideal Penning trap a velocity impulse changes the modified cyclotron orbit radius by $|\Delta v|/(\omega_+-\omega_-)$ and its action by $m|\Delta v|^2/[2(\omega_+-\omega_-)]$ on averaging phase. Thus the direct excess in modified cyclotron quanta per hour is
$$
3600\frac{2\Gamma m}{3 h(\nu_+-\nu_-)}\simeq1.8913\times10^{-6}.
$$
Here h is Planck's constant and the [BASE frequencies](https://arxiv.org/pdf/1901.09860) are 17.845 MHz and 10 kHz. [BASE reports](https://base.web.cern.ch/first-explicit-measurement-heating-rates-cryogenic-penning-trap/) fewer than .1 heating quanta per hour. The much larger 6(1) transitions per hour count both directions. A smooth, externally timed vacuum with deterministic geodesics predicts zero *additional* drift. To distinguish these concrete models, control ordinary forces, damping and mode conversion at the predicted scale, about 53,000 times below that heating benchmark. At matched trap frequencies a free electron would have a drift smaller by $(m_e/m_p)^{14/3}$. The rule assumes zero direct α and μ drift and no spin-dependent torque. Mass-dependent diffusion can heat and broaden lines without changing constants.

**CONDITIONAL radiation and nuclear response, exploratory.** [XENONnT](https://arxiv.org/pdf/2506.05507) models low-energy cancellations, so its CSL limit cannot simply be reused. Instead stress-test a rigid xenon nucleus moving under independent nucleon kicks, with acceleration variance reduced by A=131 and electron response summarized by a radiation amplitude $Z_{\rm eff}$. At wavelengths longer than the nucleus assume incoherent-in-time impulses, flat acceleration spectrum to 30 keV, small recoil, no reabsorption loss outside the detector and no suppression beyond the stated response. Integrating the nonrelativistic electric dipole soft factor $\alpha Z_{\rm eff}^2|\mathbf n\times\Delta\mathbf v/c|^2/(4\pi^2)$ over directions gives $2\alpha Z_{\rm eff}^2|\Delta v/c|^2/(3\pi)$ photons per log frequency. The three-coordinate variance then predicts
$$
\frac{dN_\gamma}{dt\,d\ln E}=\frac{4\alpha Z_{\rm eff}^2}{3\pi A}\Gamma_p
$$
per atom. This is an additional classical response model. The microscopic rule alone gives no gauge-invariant quantum emission kernel.

**VERIFIED conditional arithmetic.** For 20–30 keV the model gives 85,960 photons/(tonne year) for unit effective charge or 2.507×10⁸ for 54. Compare even the *entire* 1–30 keV [SR0 reported rate](https://arxiv.org/pdf/2207.11330) of 15.8±1.3(stat) events/(tonne year keV), assigning three statistical errors extra to the budget, 571.3 events/(tonne year). In the same reporting convention the combined spectral and detection transfer would need to be below .00665 for unit charge or $2.28\times10^{-6}$ for 54. With full transfer the memory horizon would need factors of 3.93 or 34.58 above the proton Compton value. This is a scale comparison with a reported background, not a refit or a confidence limit on the theory. Detector saturation, charge screening, nuclear correlations, radiation reaction, bound-state motion and a colored noise spectrum are material alternatives. An arbitrarily small X-ray transfer survives at unchanged zero-frequency k. A force carrier supplying the recoil energy is still missing.

**UNRESOLVED emergence.** A fundamental-time model with the identical stochastic propagation kernel reproduces the complete event law. A relational model with no kicks predicts the smooth control. A calorimetric, spectroscopic or clock record can discriminate *dynamics*. An ontology needs an independent reason it enforces one of those dynamics.
