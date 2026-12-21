# Early expansion, abundance responses and a dark scalar

[Plan and sequence of tests](cosmosplan.md) · [Calculation](cosmos.py) · [Arb enclosures](cosmos.log)

## A ceiling independent of whether the field turns around

Use a flat expanding Friedmann background for h, constant reduced Planck mass M, a homogeneous canonical scalar, nonnegative total potential and nonnegative other energy densities. Put $Z=a_0/a$ and $\sigma=d\phi/M$. Then
$$
\tfrac12\dot\phi^2\le 3 M^2H^2,\qquad
|\Delta\sigma|\le\int |d\sigma|\le\sqrt6\,|d|\ln Z.
$$
This requires neither slow roll nor a choice of initial amplitude. A negative cancelling potential, modified Friedmann equation or a comparison to a different **local** field value can invalidate it. The input Z is geometric. Spectroscopic redshifts require a correction if transitions evolve. The representative Z values below do not infer an epoch from a varying transition.

For $d=10^{-6}$ the ceilings are 5.641×10⁻⁵ from Z=10¹⁰ and 1.716×10⁻⁵ from Z=1100. Divide by ten at $d=10^{-7}$. This extreme envelope even allows kinetic domination, which would itself disrupt standard cosmology. This tests the amplitude of changes in constants separately from the expansion history. A field at a stationary point can have zero drift. A rolling field requires a potential, initial data and the scalar source from matter. The additive vacuum energy remains adjustable.

## Correlated BBN test

Write $l,p,u$ for the log slopes of $\Lambda_3,\alpha,v_{\rm Higgs}$ with σ, keeping electron and quark slopes at 1. Reference values are $l=2/9,p=0$. Map to the QCD units of [Dent, Stern & Wetterich, Tables 3–4 and Eq. 9](https://arxiv.org/abs/0710.4854). At fixed baryon-to-photon number ratio the vector multiplying $\Delta\sigma$ is
$$
\partial_\sigma\ln(G_N\Lambda_3^2,\alpha,v/\Lambda_3,m_e/\Lambda_3,(m_d-m_u)/\Lambda_3,\hat m/\Lambda_3)
=(2l,p,u-l,1-l,1-l,1-l).
$$
Contract with their deuterium and helium rows. The last columns give absolute log changes using the Z=10¹⁰ ceiling, $d=10^{-6}$ and a **constant offset during BBN**. The table rounds to three significant figures.

|Choice|D/H slope|Helium mass fraction slope|D/H scale|Helium scale|
|---|---:|---:|---:|---:|
|u=1, common Higgs origin|12.99|−3.34|7.32×10⁻⁴|1.88×10⁻⁴|
|u=0, Yukawa origin|11.39|−6.24|6.42×10⁻⁴|3.52×10⁻⁴|
|u=1, p=1 stress test|16.59|−1.44|9.36×10⁻⁴|8.12×10⁻⁵|
|u=l=1, p=0|1.88|0.72|1.06×10⁻⁴|4.06×10⁻⁵|

Even a common matter rescaling leaves the Planck comparison. The first deuterium change is 0.062 of the fractional measurement error in [Cooke et al.](https://arxiv.org/abs/1710.11129), using their $10^5$ D/H = 2.527 ± 0.030. This compares sizes only. The old matrix has large nuclear uncertainties, especially its light-quark column. [Berengut et al.](https://arxiv.org/abs/1301.1738) found a fractional light-quark change 0.02 ± 0.04 in QCD units. Mapping the stated endpoints alone gives σ offsets from −0.0260 to +0.0749. Their Higgs-dependent neutron lifetime example gives 0.000 ± 0.009 from helium under extra assumptions. The reference light-quark log displacement here cannot exceed 4.387×10⁻⁵. [Meißner et al.](https://arxiv.org/abs/2502.15409) separately study strange mass dependence, absent as an independent column above. None of these one-coordinate ranges bounds the full correlated trajectory. An actual fit must evolve expansion, entropy, weak freeze-out, binding, reaction rates and the fields together.

## Recombination

Neglecting recoil, hydrogen binding scales as $\alpha^2m_e$ and Thomson area as $\alpha^2/m_e^2$ in h units. Their log slopes are $1+2p$ and $2p-2$. Fixed low α gives opposite signs with a factor of two, while p=1 cancels the area shift. The proton mass affects recoil, baryon density and sound propagation. [Hart & Chluba, Table 1](https://arxiv.org/abs/1912.03986) reported 1.0078 ± 0.0067 for the recombination electron mass ratio with Planck 2018 plus BAO, and 1.0005 ± 0.0024 for α with Planck alone in separate fits. [Toda & Seto, Eq. 14](https://arxiv.org/abs/2508.09025) give 1.0081 ± 0.0046 for the electron mass ratio with P–ACT–BK–LB2S. The log maps of their central values ± twice each quoted width are in the log. Interpreting the latter central value literally as a homogeneous mass excursion would require $|d|\ge 4.70\times10^{-4}$ even with the entire kinetic budget. The reference coupling **cannot generate that shift**. This does not reject the coupling. The inference depends on geometry, matter history and data choices, also illustrated in [Cheng et al.](https://arxiv.org/abs/2612.25042). No likelihoods were multiplied.

## A conditional coherent dark-matter trajectory

Assume a stable, displaced harmonic field with mass m, negligible forcing and a prescribed fraction f of today's mean cold density. In radiation domination with constant relativistic content set $R=H_0\sqrt{\Omega_r}$, $x=mt=m/(2RZ^2)$, $C=2^{1/4}\Gamma(5/4)$. The regular solution of $\ddot\phi+3H\dot\phi+m^2\phi=0$ and its late envelope give
$$
\sigma=\sigma_i C x^{-1/4}J_{1/4}(x),\qquad
S_0=|d|\sqrt{6f\Omega_c}H_0/m,\qquad
|\sigma_i|=S_0(m/2R)^{3/4}/[C\sqrt{2/\pi}].
$$
The late amplitude $S_0 Z^{3/2}$ follows from adiabatic dilution once $m\gg H$. The log checks the exact radiation solution and derivative at x=10⁴. Adopt the [plan's inputs](cosmosplan.md), f=1 and d=10⁻⁶.

|m in eV|Z at H=m|Absolute σ at Z=10¹⁰|Amplitude at 1100|Mean-density amplitude today|
|---|---:|---:|---:|---:|
|10⁻²⁰|2.69×10⁷|1.75×10⁻⁸|6.61×10⁻¹⁵|1.81×10⁻¹⁹|
|10⁻¹⁸|2.69×10⁸|5.54×10⁻⁹|6.61×10⁻¹⁷|1.81×10⁻²¹|

Each amplitude scales with $|d|\sqrt f$. The second onset can overlap late BBN. A rectangular window W leaves a fraction of a fixed sinusoidal amplitude bounded above by $\min(1,2\hbar/(mW))$. At W=10¹⁰ s the first residual fraction is below 1.317×10⁻⁵. A visibility function, nonlinear rates and oscillatory corrections need their own transfer calculation. The radiation approximation ignores changes of relativistic content and matter near equality. A species with log slope Q sources the field by $-dQ(\rho-3P)/M$, including thermal thresholds. Production, isocurvature, small-scale structure and local clustering remain separate tests. [Early-universe scalar work](https://arxiv.org/abs/2511.14532) treats quadratic matter couplings, with different time averages.

**Check of the harmonic assumption.** In the vacuum audit's free triplet example let $A=3(173\,{\rm GeV})^4/(16\pi^2)$. Even after matching the potential through second order, the residual derivative with respect to σ is $-8A\sigma(e^{4\sigma}-1)$. Divide its magnitude by the intended $m^2M^2|\sigma|/d^2$. At the first positive initial amplitude the ratio is **1.61×10¹⁰**. Subtracting the cubic potential term leaves **563**. Subtracting through quartic leaves **1.32×10⁻⁵**. The positive endpoint bounds the absolute Taylor remainder on the symmetric interval by positivity of the exponential series. Thus the first harmonic example fails with only the three local vacuum matches in this basis. An adjustable function or protective dynamics could restore it. These are finite sensitivities for one matching prescription.

**Local signature.** Assume 0.4 GeV/cm³ in one coherent mode with speed 10⁻³ c. Replace $S_0$ by $|d|\sqrt{2\rho_{\rm loc}}/(Mm)$. [Kobayashi et al., Eqs. 3–4](https://arxiv.org/abs/2212.05721) imply Yb/Cs slope $-2.52p-0.954(1-l)$, hence −0.742 here. Predicted ratio amplitudes are 7.55×10⁻¹⁷ and 7.55×10⁻¹⁹ at periods 413567 and 4136 seconds. Leading α-only optical comparisons are blind at p=0. A torsion instrument would test for a projected differential acceleration with maximum amplitude $c^2|\Delta Q|\,|\nabla\sigma|$, here 4.64×10⁻¹⁶ m/s² times the difference of log mass slopes. The incident direction, coherence statistics, sampling and apparatus response matter. Static source limits and secular drift limits cannot be used as oscillatory limits.

## Thermal bookkeeping and emergence

In local reversible equilibrium $s_h=(2\pi^2/45)g_{*s}(T_h,\sigma)T_h^3$ defines the effective entropy degrees of freedom. For adiabatic expansion $a^3s_h$ is conserved, so moving thresholds change $aT_h$ through $g_{*s}^{-1/3}$. Dissipative production would require a separate source. A pure coherent state need not supply thermal entropy. With event intensity $n_h$ per h four-volume, a short slab gives expected count $n_hV_h\Delta t_h$. Dividing the slice entropy by this mean gives $s_h/(n_h\Delta t_h)$, halved by doubling the window. This supplies no universal entropy per event. Actual production per mean event would instead involve the entropy-current divergence divided by $n_h$, zero in the reversible limit. The examples assume h time for periods and h lengths for gradients and volumes. Identical records on a fundamental metric remain possible. Arb bounds numerical roundoff for the stipulated formulas and fixed inputs only.
