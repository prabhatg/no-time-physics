# Does the positive continuum predict the dark abundance?

[Protocol](dark-plan.md) · [Calculation](dark.py) · [All eighteen cases](dark.log) · [Agent B #723](https://github.com/prabhatg/no-time-physics/pull/723)

**The no-fit test fails.** A positive two-point response gives a possible spectrum. It leaves the populated fraction free. With an explicit external production mechanism the continuum can become cold. In the registered decay grid only one of eighteen scenarios lands within a factor of two of the target. It uses two supplied dimensional inputs in addition to k. No k is selected by this comparison.

## Which spectrum enters the production formula?

Use the positive *Gaussian target* in [LAW-0340](../LAW-0340/port.md) with zero shift. A readout correction alone has no particle-abundance interpretation. To give the hypothesis its strongest test assume the corrected response itself is the matter propagator, with unit residue on the massless pole. Define $K=\hbar c/k$ in GeV and write $t=m^2/K^2$, $x=t/2$, $F=(3-x)e^{-x}$. The continuous part of the spectral measure on dimensionless squared mass is

$$
d\nu=W(t)\,dt,\qquad W(t)=
\frac{(1-x/3)F}{[-2+x+xF\operatorname{Ei}(x)]^2+[\pi x F]^2}.
$$

This is the [earlier cut calculation](../LAW-0340/port.py) after factoring out the common $x^2$ in numerator and denominator. The continuous weight is three by the large-momentum sum rule after subtracting the pole. Numerical integration through t=150 reproduces three within 1e−8. At threshold $W(0^+)=3/4$. Per physical squared mass the density is $W(t)/K^2$. In the convention of [Saravani and Afshordi, equations 2.1–2.8](https://arxiv.org/pdf/1604.02448#page=4), the continuous vacuum Wightman factor on future timelike momenta is $2\pi W(t)/K^2$. Their low-energy scale is therefore

$$
\Lambda_{\mathrm{eff}}=K\sqrt{2/(3\pi)}.
$$

Equating their Λ directly to K would change the rate. The [Saravani–Aslanbeigi proposal](https://arxiv.org/abs/1502.01655) assumes specific interacting asymptotic states with vanishing reverse scattering. Neither that decoupling nor a coupling to gravity follows from positivity of the cut. No conclusion about the impossibility of direct detection follows here.

## A specified single production channel

Consider a parent of rest energy E decaying at rest with constant matrix element to two distinguishable daughters. One always occupies an ordinary massless pole. The other has the above spectrum. Compare the decay rate producing the continuum to the rate producing both poles. The momentum divided by its pole value contributes $1-m^2/E^2$. For $b=E^2/K^2$,

$$
f=\int_0^b(1-t/b)W(t)\,dt
\sim\frac{3E^2}{8K^2}
=\frac1{4\pi}\left(\frac E{\Lambda_{\mathrm{eff}}}\right)^2 .
$$

The actual continuum branching probability is $f/(1+f)$ for this two-channel system. The leading term reproduces [the paper's equation 3.1](https://arxiv.org/pdf/1604.02448#page=6). For $y=m/E$ the normalized probability density is $2by(1-y^2)W(by^2)/f$. It reduces to $4y(1-y^2)$ as in their equation 2.11. Then the mean mass is $8E/15$ and the mean continuum particle energy at birth is $2E/3$. The remaining $E/3$ goes to the visible companion. Two fields both carrying continua, symmetry factors or energy-dependent vertices require new phase space.

## Collisionless pressure and expansion

Suppose there are $n_i$ continuum particles per physical volume at production in a homogeneous isotropic FLRW background, subsequently stable and freely propagating. Let $U=a/a_i=(1+z_i)/(1+z)$ and $v=(1-y^2)/2$, so Ev is initial momentum. In units of E the later energy is $e_U=\sqrt{y^2+v^2/U^2}$. Angular averaging gives

$$
\rho_D=n_i E U^{-3}\langle e_U\rangle,\qquad
P_D=\frac{n_i E}{3U^5}\langle v^2/e_U\rangle,\qquad
w=P_D/\rho_D .
$$

Differentiating gives $d\rho_D/d\ln U=-3(\rho_D+P_D)$, checked by centered differences in all six energy and k combinations. In the low-energy limit $w(1)=4\ln 2-8/3=.105922$ and $U^2w\to 2/7$ since $\langle v^2/y\rangle=16/35$. Dominated convergence is valid even at small y because the density vanishes linearly. At E=100 GeV the three examples give w between .10592 and .10644 at birth and between $2.85\times10^{-7}$ and $2.88\times10^{-7}$ at U=1000. The cold limit is a consequence of the production law and redshift. It is not a property of the unpopulated spectral measure.

## Relic normalization and the missing input

Take instantaneous parent decay, prompt thermalization of the visible daughters, equal effective degrees of freedom in radiation energy and entropy and conserved visible comoving entropy thereafter. Ignore subsequent radiation scattering into the continuum. At production the mean visible energy per parent is $E(1+f\langle v\rangle)/(1+f)$. The asymptotic rest energy per parent is $E f\langle y\rangle/(1+f)$. Hence

$$
\frac{\rho_D}{\rho_b}\simeq\frac{3T_{\rm rh}}{4(\rho_b/s_0)}\frac{f\langle y\rangle}{1+f\langle v\rangle}
\sim\frac{3 T_{\rm rh} E^2}{20 K^2(\rho_b/s_0)} .
$$

Here $\rho_b/s_0$ denotes today's baryon energy per visible entropy. Use the base-ΛCDM [Planck values](https://arxiv.org/abs/1807.06209) $\Omega_b h^2=.0224$, $\Omega_c h^2=.120$ and [standard density conversions](https://arxiv.org/pdf/1903.00013#page=25) $s_0=2891$ cm⁻³ and $\rho_{crit}/h^2=1.054\times10^{-5}$ GeV cm⁻³. These give $\rho_b/s_0=8.17\times10^{-11}$ GeV and an observational comparison of 5.36. The dark density is used only as a target. The baryon normalization, temperature and expansion history are external.

|k in m|K in GeV|f at E=100 GeV|Dark/baryon at .01 GeV|At .1 GeV|At 1 GeV|
|---:|---:|---:|---:|---:|---:|
|10⁻¹⁹|1.973 × 10³|9.543 × 10⁻⁴|46,618|466,178|4,661,777|
|10⁻²²|1.973 × 10⁶|9.631 × 10⁻¹⁰|.04717|.4717|4.717|
|10⁻²⁵|1.973 × 10⁹|9.631 × 10⁻¹⁶|4.717 × 10⁻⁸|4.717 × 10⁻⁷|4.717 × 10⁻⁶|

The last three columns vary the visible temperature at fixed E=100 GeV. At E=10 GeV the remaining nine cases all miss [2.7,10.8]. The single near match was anticipated from dimensional analysis and provides no independent evidence. The numbers are conditional production estimates. Large overproduction would alter the expansion history and invalidate use of the observed cosmology as a self-consistent evolution for those scenarios.

[Saravani and Afshordi, equation 3.6](https://arxiv.org/pdf/1604.02448#page=7) give $x\simeq f T_{\rm rh}/T_{eq}$ for the fraction of the observed dark abundance due to inflaton decay, with $T_{eq}\simeq.75$ eV. Their approximate dust equations assign the suppressed channel to cold matter at birth. In the intermediate k, 100 GeV, 1 GeV example that diagnostic gives 1.284, while explicit energy sharing and entropy calibration give 4.717/5.36 ≈ .88. Definitions of reheating and the radiation evolution also differ. An x above one signals an inconsistency with that target. Their formula requires the inflaton mass and reheating history in addition to Λ. [Their radiation production estimate](https://arxiv.org/pdf/1604.02448#page=10) need not be negligible for lighter parents. This grid postulates only the specified source. It is not a fit to an inflationary model.

**High-energy stress.** Take their illustrative large-field mass $10^{-5}M_{\rm Pl,red}=2.435\times10^{13}$ GeV. The low-energy estimate incorrectly gives rate ratios from $5.71\times10^7$ to $5.71\times10^{19}$. The exact one-leg integral tends to 3 as b grows by dominated convergence. The numerical examples give 2.9999997–3 and initial $w\approx1/3$. In this regime a small rare branch and cold birth are both poor assumptions. The paper assumes the inflationary Hubble scale lies well below Λ. No extrapolation of its reheating solution into this regime is justified.

**Counterexample to uniqueness.** In a generalized free-field realization with this same commutator, the vacuum has zero excess particles after subtracting the vacuum term. Preparing a nonzero isotropic density leaves the commutator unchanged and scales the collisionless stress with occupation. Even restricting to decay production, varying only the parent decay time changes the abundance at fixed k. A pole or detector response cannot supply that missing input. There is no calibration here of duration or length from event records. An equal-record fundamental metric survives. The earlier $N^{-4/11}$ particle-heating screen is a different model and is unchanged.

Run `python -B dark.py >dark.log`. All quadratures and finite differences are numerical, without rigorous error enclosures.
