# What survives gravitational tests?

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/773) · [Frozen comparison](supplement.md) · [Local calculations](local.py) · [Intervals](local.log) · [Photon calculation](light.py) · [Profile](light.log)

## Which action?

The interacting populations in the [step experiment](response.md) are a medium with a preferred rest frame. Their conservative long-wavelength sector can be written with two displacements u and z. Set $e=-\partial_xu$, $\eta=-\partial_x z$, $v=\dot u$, $j=\dot z$. These obey the two continuity equations identically. Take

$$
S_2=\int dt\,dx\ \{(w v^2+h j^2)/2-F(e,\eta,y)\},\qquad
F=\tfrac12B e^2+C e\eta+\tfrac12D\eta^2+g e y+\tfrac{T}{2V_\perp}y^2.
$$

Here w and h are supplied inertias, $D=T/\lambda$, $C=g\,\operatorname{Cov}(p,K)/\lambda+a$ in the Poisson limit. At fixed y the variation gives both force equations of the [independent study](stress.md) without drag. The cross energy exchanges work locally. For example the material-only quadratic energy rate contains $-(C\eta+g y)\dot e$ after removing the full stress flux. The other sector and interaction account for the opposite term. Add the dissipative potential $\zeta j^2/2+T\dot y^2/(2\gamma V_\perp)$ to the Lagrange–d'Alembert equations, including the internal coordinate y. The resulting loss is heat to the bath. The relaxation approximation has only one residual time scale. It does **not** reproduce the full continuum of rates in the discrete covariance. That is why the exact microscopic step uses the transition rule directly.

This is a linear material realization of a [multifluid](https://arxiv.org/abs/2202.06760) with an internal variable. A covariant parent for two conserved currents can use $\int\sqrt{-g}\,\Lambda_m(-J^2,-I^2,-J\cdot I)$ with particle-conserving variations, plus Einstein gravity and the other matter. It still needs an equation of state, entrainment and bath. No unique covariant completion has been obtained. In the concrete linear action the kinetic eigenvalues are w,h. Its relaxed gradient matrix is positive exactly for $D>0,\ B>g^2 V_\perp/T+C^2/D$. The principal cone imposes the separate bound in [stress.md](stress.md). Positive inertia eliminates a linear kinetic ghost here. The .016 case fails the gradient test. At .04 with w=h=.5 and λ=8 the static and characteristic tests pass. The exact walk has a positive relaxation spectrum at zero strain, which is weaker than quantum spectral positivity. No interacting relativistic QFT follows.

With just Einstein gravity outside a compact, stationary, electrically neutral sample and no pilots or other fields outside, there is no propagating new vacuum field. The monopole is the total gravitating mass including supports and energy. Exterior $\gamma-1=0$, no extra vacuum Yukawa force, zero differential *free fall* in the test-body limit and no predicted dimensionless clock drift. The interaction range for direct loading is a cell. Redistribution through connected material can travel farther. A mediated vacuum interaction would require another assumption. Pressure changes internal modes and can source gravity. The measured elastic modulus does not fix G or the mass of a single pilot.

## The scalar alternative is already known

In the [0365 variational example](../LAW-0365/stress.md) use $g_E=(F/M^2)h$ with $F>0$. Matter sees $A^2 g_E$ where $A=M e^\tau/\sqrt F$. The coefficient $Z=K+3F_\tau^2/(2F)$ must be positive for a new healthy scalar. Define $(d\varphi/d\tau)^2=Z/(2F)$. This gives the standard Einstein-frame normalization in [0334](../LAW-0334/field.md). The common charge is $d\ln A/d\varphi$. At Z=0 the transformation to a propagating scalar is singular. The exact compensated GR rewrite in 0365 is a separate limit.

A concrete competing action adds to the contact sector

$$
\frac{1}{16\pi G_*}\int\sqrt{-g_E}\,[R_E-2(\partial\varphi)^2-4V(\varphi)] -
\sum_{A,i}\int m_{Ai,0}\exp(\alpha_A\varphi)\,ds_{Ei}
$$

with the rest masses included only once. A dependence of gauge kinetic coefficients on the scalar must be included separately if used to compute the composite charges. Both number currents persist. In homogeneous cold matter $\dot\rho_A+3H\rho_A=\alpha_A\dot\varphi\rho_A$. The field gains the opposite work by its sourced equation, preserving total stress. A gauge invariant mass variation commutes with the global charge and leaves the conserved electric current intact. The perturbative vacuum mass is $\sqrt{V''}$ on a stationary background, fifth-force potential proportional to $\alpha_A\alpha_B e^{-r\sqrt{V''}}/r$ in the weak, unscreened limit. We use a locally massless scalar, hence infinite nominal range. Static local formulas assume the present background varies slowly. A potential or screening can change every limit quoted here.

Universal constant charge is massless Brans–Dicke with $\alpha^2=1/(2\omega+3)$. The conformal perturbation adds opposite scalar pieces to the metric potentials, giving $\gamma=(1-\alpha^2)/(1+\alpha^2)$ with the measured orbital normalization. A matter-dependent scalar instead belongs to the dilaton or coupled quintessence family. In that case use the [0334 approximation](../LAW-0334/field.md) $\alpha^2\simeq(8d)^2$ for the delay estimate. It is a common-charge proxy, not an exact nonmetric ephemeris. For the test bodies use the leading [Damour–Donoghue nuclear charges](https://arxiv.org/abs/1007.2792) including binding, with one-loop matching log 2. Write $\alpha_A=d q_A$. The proxies Ti-48, Pt-195 and Fe-56 give q=7.428252, 7.416453 and 7.426225. Neglecting this small difference would erase the strongest test along this direction.

$$
 \eta_{\rm Ti,Pt}=\frac{d^2 q_{\rm Fe}(q_{\rm Ti}-q_{\rm Pt})}
 {1+d^2 q_{\rm Fe}(q_{\rm Ti}+q_{\rm Pt})/2},\qquad
 \dot\alpha_{\rm em}/\alpha_{\rm em}=4d\dot\varphi .
$$

## Three held comparisons

Use the published [Cassini time delay](https://doi.org/10.1038/nature01997), [MICROSCOPE final test](https://arxiv.org/abs/2209.15487) and [optical comparisons of Lange et al.](https://arxiv.org/abs/2010.06620) chosen in LAW-0334. Treat errors as independent Gaussians as stated in the [design](supplement.md), including quadrature addition of the two acceleration errors. No reassessment of mission systematics. This reuses known results, with no discovery significance attached to the three-point exercise.

|Exterior scenario|Best charge|χ²|χ²+2k|Upper profile crossing|
|---|---:|---:|---:|---:|
|GR and dust|fixed|1.959|1.959|—|
|Local contact only|unidentified|1.959|1.959 or 3.959 with one design cost|—|
|Universal Brans–Dicke|0|1.959|3.959|.0037902|
|Contact plus specified long-range coupling, fixed roll|d=5.9722×10⁻⁸|1.748|3.748|2.2620×10⁻⁷|
|Same ray with zero roll|0|1.959|3.959|2.1597×10⁻⁷|

Both scalar fits pay for one exterior charge. Shared background inputs and fixed material settings cancel in that comparison. Charging also for the specified contact adds two to the exchange score. Counting a decoupled parameter is a sensitivity test only. The reference profile increment 3.841459 is a convention, with boundaries at zero. The best exchange fit gives $\gamma-1=-4.57\,10^{-13}$, $\eta=3.13\,10^{-16}$, and drift $2.39\,10^{-19}$/yr. Dust wins this limited penalized comparison.

Separately requiring every pull within 1.96, the Arb calculation gives universal charge ≤.0034698912 and $d\le2.10478563\times10^{-7}$ for the fixed ray (rounded). Time delay alone would allow .0004337364 in d, clocks .000000789. The positive predicted η makes the signed bound tighter than 0334's absolute envelope. [Z3](gates.log) brackets that intersection. These are individual cuts with fixed matching, approximate nuclei and roll, **not** joint 95% limits on arbitrary couplings. If only dark matter is charged, ordinary-body bounds need not apply at all.

Taking the pilot charge to equal 8d forces its relative long-range attraction below $2.84\,10^{-12}$. At the chosen roll $10^{-12}$/yr and $H=7\,10^{-11}$/yr the current exchange per Hubble time divided by pilot density is at most $2.41\,10^{-8}$. The scalar kinetic fraction is separately $6.80\,10^{-5}$. These local numbers cannot reconstruct an expansion history. Λ, potential, roll, cold initial densities and thermal history remain inputs. In the 0365 s=0 dust limit the dark-to-baryon density ratio is a free product of rest-mass and number ratios. The approximate 5.4 benchmark is compatible and unpredicted. The loaded, warm material has pressure and cannot simply inherit that dust interpretation.

## Hidden light

Reusing [0365's normal equations and data specification](../LAW-0365/sky.md), profile 1590 Pantheon+ light curves and 13 DESI DR2 BAO entries at 128 interpolation intervals in flat matter plus Λ. Use full within-block covariance, zero cross covariance, fitted common Ω, offset and BAO scale. The visible fraction relative to transparency is $\eta_{\rm bare}^{-2\alpha}$. The free minimum is α=−.133504. Unit loss gives Δχ²=61.5473 or 7.845 Gaussian-equivalent standard deviations in the one-parameter comparison. Transparency gives .79984. Negative α is diagnostic brightening. [Numerical log](light.log).

* At Δχ²=3.841459 from the unrestricted optimum, α reaches .15746. At its fitted Ω this corresponds to 2.371% loss at z=1.
* Restrict to α≥0. The optimum is 0. At Δχ²=2.705543 the upper crossing is .14457. With Ω=.30711 this corresponds to 2.178% loss at z=1.

These are profile conventions. The percentages are transformations at the fitted geometry, without a separate profile over missing flux. No inference covers an arbitrary hidden channel. A grey loss can be absorbed in the intercept, and redshift-dependent luminosity evolution can offset the entire template. Constraining those possibilities needs independent sources, distances and calibration.
