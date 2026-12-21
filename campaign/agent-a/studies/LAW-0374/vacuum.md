# Vacuum stability of a scale that moves the fermion thresholds

[Forecast and inputs](vacuumplan.md) · [Threshold and thermal calculation](vacuum.py) · [All scores](vacuum.log)

This audit assumes the proposed Einstein metric $h=\rho^{1/2}g$, a canonical real φ, $\sigma=d\phi/M$ with reduced Planck mass M, and a fermion mass $m(\sigma)=m_0 e^\sigma$ in h units. If ρ is dimensional, its reference unit must be supplied. Work at fixed h, fixed ultraviolet matching in h units and a fixed subtraction point. Keep the low electromagnetic coupling fixed. Assume the leading threshold law $\Lambda_3\propto e^{2\sigma/9}$ at fixed high-scale strong coupling. The change in $\ln(m_e/\Lambda_3)$ is then $7\Delta\sigma/9$. This quantity can distinguish physical evolution from an exact common change of units. The vacuum term below comes from one free Dirac species with multiplicity n. No electroweak or nonperturbative QCD vacuum calculation is implied.

**Result.** A vacuum constant and an $e^{4\sigma}$ term can match the vacuum value and the first derivative at a chosen point. In this particular matching prescription they leave **negative** curvature. An independent adjustment of the second derivative is needed for a stable light mode. A larger potential or an exactly factorized matter sector can change this conclusion.

## What is fixed, and what is adjustable?

In units ℏ=c=1 write $A=n m_0^4/(16\pi^2)$, $L=\ln(m_0^2/\mu^2)$ and $D=\partial_\sigma$. The one-loop Grassmann determinant in flat h with modified minimal subtraction gives
$$
 V=\Lambda+b e^{4\sigma}+A e^{4\sigma}(3/2-L-2\sigma),\qquad
 D(D-4)V=-8A e^{4\sigma}.
$$
The factor n counts Dirac multiplets, with four spin and particle states already included. Only $e^{4\sigma}$ is needed to absorb this loop's logarithmic divergence. The count of independent **physical matching conditions** is a separate issue. A fixed scale change shifts b. In this two-function basis the differential identity eliminates b and Λ exactly. At σ=0, stationarity requires $b=A(L-1)$. The remaining vacuum is $\Lambda+A/2$. After setting its value the potential relative to the matching point is
$$
 W(\sigma)=A[e^{4\sigma}(1/2-2\sigma)-1/2],\qquad
 m_\phi^2(0)=-8A d^2/M^2 .
$$
For d≠0 this is a maximum. Its inverse absolute mass is an instability scale, not a Yukawa range. Conversely with only a single constant and $b=0$, at $\mu=m_0$ the canonical slope is $4Ad/M$. Adjusting a constant alone does nothing to it. Choosing the subtraction scale without running b would secretly change the matching.

**Second regulator.** In a spherical Euclidean cutoff let $y=e^{2\sigma}$ and $R=\Lambda_{\rm cut}/m_0$. Divide by A, drop a field-independent constant and perform the integral
$$
 -2\int_0^{R^2}u\,du\,\ln(1+y/u)+2R^2y
 =-R^4\ln(1+y/R^2)+R^2y+y^2\ln(1+R^2/y).
$$
The displayed subtraction fixes the independent quadratic power term $e^{2\sigma}$ to its zero finite convention. The logarithmic term and a constant are annihilated by $D(D-4)$ insofar as they are proportional to $e^{4\sigma}$ or 1. Applying the operator to the full expression gives $-8y^2R^2/(R^2+y)$. Independent central differences at 96 decimal digits, with steps 10⁻¹² and 10⁻¹⁶, reproduce this at all 12 settings. The ratio to the dimensional result is .8 at R=2, σ=0, and .999999000001 at R=1000. A finite physical $e^{2\sigma}$ term would alter the result. Thus the agreement tests a matched logarithmic threshold, without equating a power divergence to an observable.

## Scale budgets

For target length L use $m_L=\hbar c/L$ and report $B_L=|m_\phi^2|/m_L^2$. A stable mode of at least that range requires an added term that changes the total sign. When $B_L\gg1$ the allowed residual relative to this isolated correction is at most $1/B_L$. This is a sensitivity measure for independent coefficients, not a likelihood.

|Dirac example|d|Absolute mass in eV|Earth-radius budget|AU budget|Hubble budget|
|---|---|---:|---:|---:|---:|
|Electron|10⁻⁶|2.414×10⁻²³|6.07×10⁻¹⁹|3.35×10⁻¹⁰|2.82×10²⁰|
|Electron|10⁻⁷|2.414×10⁻²⁴|6.07×10⁻²¹|3.35×10⁻¹²|2.82×10¹⁸|
|173 GeV triplet|10⁻⁶|4.792×10⁻¹²|2.39×10⁴|1.32×10¹³|1.11×10⁴³|
|173 GeV triplet|10⁻⁷|4.792×10⁻¹³|239|1.32×10¹¹|1.11×10⁴¹|

The 173 GeV entry is a nominal free heavy threshold, conditional on extending the same scalar coupling that far. A realistic heavy sector also requires electroweak matching and its own symmetry-breaking potential. Do not add the columns as independent observations. In the chosen vacuum matching, $A/(2\rho_\Lambda)$ is about $8.57\times10^{30}$ for the electron and $3.38\times10^{53}$ for the heavy example. These ratios indicate what the chosen Λ compensates. They are scheme dependent. The mass and range budgets apply only if that threshold and local expansion belong to the effective theory.

Inputs are the [CODATA electron energy](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) .51099895069 MeV, M=2.435×10²⁷ eV, ℏc=1.973269804×10⁻⁷ eV m, and reference lengths 6371000 m and 149597870700 m. For a benchmark only, [Planck 2018 under flat ΛCDM](https://arxiv.org/abs/1807.06209) gives $H_0=67.4\pm0.5$ km/s/Mpc and $\Omega_m=0.315\pm0.007$. Adopt $H_0=1.438\times10^{-33}$ eV and $\rho_\Lambda=3(0.685)M^2 H_0^2$. The Hubble mass-squared budget changes by about 1.5% for the quoted H error alone. There is no fit to a scalar cosmology.

## Stability away from the calibration point

Adding $4A\sigma^2$ cancels the threshold curvature at zero. A separately supplied positive mass may then be added. At a new field value the curvature change in units $8Ad^2/M^2$ is
$$
 1-(1+4\sigma)e^{4\sigma}=-8\sigma+O(\sigma^2).
$$
At +10⁻¹² it is negative. At −10⁻¹² it is positive. For the electron and d=10⁻⁶ the absolute change is about $2.25\times10^9 H_0^2$. For a one-Hubble-unit curvature budget this particular quadratic adjustment only tolerates $|\Delta\sigma|\lesssim4.44\times10^{-22}$ near the calibration point. This is not a bound on general field motion. Setting precisely zero curvature without controlling the cubic also fails to give a local minimum.

A wider check models a pure strong-scale vacuum contribution by $C e^{r\sigma}$ with $r=8/9$. This omits all quark-ratio dependence and cannot predict C. With the enlarged potential one has
$$
 V'''-(4+r)V''+4rV'=-8(4-r)A e^{4\sigma}.
$$
At zero first and second derivatives, $C=8A/[r(r-4)]$ and the third derivative remains nonzero. An arbitrary strong vacuum as a function of $m_q/\Lambda_3$, a dynamical second scalar or an additional operator escapes this relation. The two-function and three-function tests illustrate the cost of successive adjustments.

## A displacement sourced by thermal matter

For a free equilibrium gas with zero chemical potential and the mass law above, $D F_T=\rho_i-3p_i$. The same trace gives the energy transfer $\dot\rho_i+3H(\rho_i+p_i)=\dot\sigma(\rho_i-3p_i)$ in the absence of other transfers. Collisions add energy exchange with the bath. The canonical scalar receives the opposite power. For $N=\ln a_{\rm cosmic}$, a radiation background, small displacements, and negligible restoring force during passage, the leading equation is
$$
 \sigma_{NN}+\sigma_N=-3d^2(\rho_i-3p_i)/\rho_{\rm rad}.
$$
Treat the species as a probe of a fixed bath with $\rho_{\rm rad}=\pi^2 g_*T^4/30$, $T\propto e^{-N}$. Starting and ending at rest, integrate using $d(p_i/T^4)/d\ln T=(\rho_i-3p_i)/T^4$. The ideal displacement is $-d^2(7/8)g_i/g_*$ for a fermion and $-d^2 g_i/g_*$ for bosons. The [code](vacuum.py) independently integrates the trace over $m/T,p/T\in[0,50]$ at 128 and 256 Gauss points per axis. For four states and $g_*=100$ both refinements give −.035 and −.040 in units of d². At d=10⁻⁶ the fermion impulse changes $\ln(m_e/\Lambda_3)$ by $-2.72\times10^{-14}$. Inserting this displacement into the locally tuned electron potential changes the curvature by $+7.89\times10^7H_0^2$, or $+7.89\times10^3H_0^2$ at d=10⁻⁷. The calculation ignores the change in entropy degrees of freedom and the residual force after passage. A massive field could subsequently return. The chosen bath is an analytic control, not the actual electron annihilation history or a prediction of today's mass.

## Rival completions and literature

* A field-dependent finite term $+2A\sigma e^{4\sigma}$ cancels this *whole* one-loop shape, leaving one exponential to match. A physical way to obtain factorization for a universally scaled sector is to define all its matter physics and regulator in the metric $e^{2\sigma}h$. Its pure matter vacuum then transforms by the volume factor. [Hertzberg, Sandora and Trodden](https://arxiv.org/abs/1812.03184) discuss both factorization and its limitations. Merely evaluating the same theory at a running subtraction scale leaves the threshold once all couplings run. Holding the strong coupling fixed at a separate h-frame UV scale and predicting $\Lambda_3\propto e^{2\sigma/9}$ breaks exact common scaling. If every scale instead tracks, the proposed electron-to-strong ratio ceases to vary.
* Four real bosonic degrees of freedom of identical mass and σ dependence per Dirac multiplet cancel the one-loop vacuum function at zero temperature in this free example. A small common fractional mass mismatch ε leaves a relative curvature of magnitude about $4|\epsilon|$. Even equal masses do not cancel the thermal trace. In a common bath the two impulses sum to $-.075d^2$ for four plus four states. A populated extra sector must also carry radiation or matter density. No abundance has been calculated. A symmetry maintaining mass equality through interactions is extra structure.
* The general matter-loop sensitivity and thermal mechanism are known. Compare [Doran and Jaeckel](https://arxiv.org/abs/astro-ph/0205206) and [Erickcek et al.](https://arxiv.org/abs/1310.5149). The numerical comparisons above apply them under explicit model choices. Vacuum adjustment, stability of the propagating scalar, and the range required by a proposed experiment are separate tests. A fundamental metric with the same records remains allowed. The unit of time, length, field normalization and expansion history were all supplied.
