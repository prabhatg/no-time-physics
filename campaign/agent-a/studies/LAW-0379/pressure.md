# Can local exchange predict a new pressure?

**Scorecard target.** Replace an independently supplied compression response by one predicted from calorimetry. This could change the shared calibration if the microscopic storage law were derived. It remains a laboratory control. [Design](protocol.md) · [Reviewer extension](extension.md) · [Calculations](pressure.log).

## The scalar stress and its reaction

Let $e=-\delta V$ be a vacuum energy deficit, signature −+++, $c=1$, $T_v^{ab}=-Vg^{ab}$. Total stress conservation implies $\nabla^a T^m_{ab}=\partial_b V$. Matter gains energy $\dot e$ and feels $-\nabla e$ in the local rest frame. Thus $Q=q({\bf x})\cos\omega t$ requires a force density $-\nabla q\sin(\omega t)/\omega$ up to a static gradient. On a face the compressive contribution is area times the pressure difference. Internal stress acts on opposite faces with opposite signs. Both sampled shapes in the log sum to zero net force and give different first moments. The local equality is stronger than conserving only integrated energy.

For a small fixed-number deposition of external energy density D the matter change is D+e. At fixed volume the pressure increment is $\Gamma D+(1+\Gamma)e$ with frozen derivative $\Gamma=(\partial p_m/\partial\rho_m)_n$. For a longitudinal wave in a medium with enthalpy density h let compression be x, $\delta\rho=h x$, $b=c_\infty^2/c^2$ the frozen adiabatic derivative. Take the trial response $\tau\dot e+e=\eta\delta\rho$ in the material frame. It includes compensating momentum automatically. It assumes, provisionally, that the same η applies to heat and compression. With harmonic dependence $\exp(i\omega t)$ the extra pressure per deposited energy is $(1+\Gamma)\eta/(1+i\omega\tau)$. A finite τ gives zero immediate change of e on a step. A measured acoustic waveform requires the propagation and instrument kernels.

A closed localized symmetric stress obeys $\int T^{ij}d^3x=\partial_t^2\int x^ix^j T^{00}d^3x/(2c^2)$ by two integrations by parts with vanishing surface terms. The static or period-averaged integral is zero. Retain supports, photons, drive and rest-mass redistribution. An isolated $3e/c^2$ pressure contribution to gravitational mass or an external clock shift does not follow. For a small strain-biased switch in volume ratio z, an ordinary alternative has total gap $E(z^{-\Gamma}-z)$. The first term gives matter pressure and the second a strain-sensitive energy store. At z=1 energy cancels but pressure is $(1+\Gamma)E/V_0$. At $1\pm10^{-4}$ with $\Gamma=1$, $E=1$ µJ, the switch work changes by about ∓200 pJ from reference. Identically zero gap at all strains cannot supply that work. A complete coherent phase is minus the time integral of the gap divided by ℏ. A whole unbiased sinusoidal period cancels at linear order and tracing an orthogonal store erases interference. The bath can mimic the scalar pressure. See [Giulini on Laue's theorem](https://arxiv.org/abs/1808.09320) and [multireservoir stress](https://arxiv.org/abs/2302.14116).

## Cold fluid obstruction

In a local flat short-wave limit combine continuity and longitudinal momentum, $\ddot{\delta\rho}+c^2k^2\delta p=0$ and $\delta p=b\delta\rho+(1+\Gamma)e$. Put $s=\tau$ times the growth rate, $K=kc\tau>0$, $a=(1+\Gamma)\eta$. The mode equation is

$$
(s+1)(s^2+bK^2)+aK^2=0 .
$$

The cubic Routh array begins $1,1,-aK^2,(b+a)K^2$. Strict decay requires $-b<a<0$. The loss modulus has sign −a for positive frequency, so positive a supplies work. At $a=0$ a pressure-supported wave is undamped and at $a=-b$ there is a zero mode. At $b=0$ either nonzero sign gives growth. Zero coupling has a double zero with possible secular evolution. The cold limit with $\Gamma=0$ therefore excludes a **nonzero pure delayed coupling** in this model. The 18 numerical eigenvalue tests agree. The positive-control case b=.04 and a=−.01 decays. Finite expansion, viscosity, pressure support, nonadiabatic modes or a prompt stiffness change the test. This uses the established subcharacteristic condition for relaxation systems. Lean verifies the polynomial and the sign reduction, not the Routh criterion or a cosmic perturbation solution.

At τ exactly zero a cold total barotrope can instead have $p=-V$, $dp/d\rho=a>0$. With flat expanding background, unit present total density, present $V=.7$, $p=-.7+a(\rho-1)$, energy conservation gives
$$V(z)=.7-\frac{.3 a}{1+a}[(1+z)^{3(1+a)}-1].$$
Requiring $V(1)=0$ fixes $a=0.23821166169\ldots$ by monotonicity on [0,1] (both positive factors multiplying .3 increase) and Arb bisection. This is the minimum constant slope to reach at least that rise in the stated class. Its sound speed is 0.488 c, inconsistent with the cold clustering premise. The boundary value, onset and EOS were supplied. This is not an observational bound on other interacting models. Compare [inhomogeneous vacuum](https://arxiv.org/abs/1203.6776), [Chaplygin versus geodesic transfer](https://arxiv.org/abs/1301.5315), [2026 diffusion models](https://arxiv.org/abs/2603.21675) and [logotropic diffusion](https://arxiv.org/abs/2609.21006).

## A reciprocal alternative with a measurable ratio

Let y be reference temperature times entropy change per reference volume. Write U as energy per reference volume at fixed particle number. At a stationary internal coordinate e assume $U_{ee}=r>0$, $U_{xe}=A=1+\Gamma$, $U_{ye}=1/t$ with $t=T C_{V,\infty}$ per volume. The latter assumes an ordinary matter thermometer when energy moves between sectors. A potential giving these derivatives is
$$U_m(x,y+e)-(1-x)e+\tfrac12(r-1/t)e^2,\qquad U_{m,y}=1,\quad U_{m,yy}=1/t,\quad U_{m,xy}=\Gamma$$
at reference. It explicitly assigns opposite entropy to a hidden store. A bare entropy-free vacuum does not implement it. The derivative of **energy density** includes the change of volume, giving $\delta\rho=h x+y$. Relax e down its gradient with mobility $1/(\tau r)$ and return the dissipated power $U_e^2/(\tau r)$ to heat. This is a local small-amplitude model to quadratic order.

Writing $e_{\rm eq}=\eta_c h x+\eta_h y$, stationarity now predicts

$$
\eta_c h=A t\,\eta_h,\qquad \eta_h=-1/(rt).
$$

Equal nonzero response requires $h=A t$. At ordinary water scales rest energy dominates by about eleven orders. This obstruction assumes the stated mixed derivatives, the inclusion of rest mass, a common conjugate thermometer and passive equilibrium. An active pump or coupling to excitation energy alone escapes it. A change of the zero of energy is physical here because h gravitates.

Eliminating e subtracts the rank-one matrix $(A,1/t)^T(A,1/t)/r$ from the frozen Hessian with diagonal $K_\infty=bh,1/t$ and off-diagonal Γ. For $D_*=K_\infty/t-\Gamma^2>0$ the relaxed determinant times t is $D_*+\eta_h(1+D_*)$. Take $q=-\eta_h$. With relaxed subscript 0, $t=t_0(1-q)$ and $1+\Gamma_0=A(1-q)$. Thus
$$
K_\infty-K_0=(1+\Gamma_0)^2 t_0 q/(1-q).
$$
This prediction is stronger than a rank-one test alone. Rank-one dynamic thermoviscoelasticity is established in [Ellegaard et al.](https://doi.org/10.1063/1.2434963). The coefficients here come from the specific reservoir assignment.

Using the declared rounded water-like input and **hypothetical** q=.004 gives $\eta_c=-5.18\times10^{-14}$, positive determinant, ΔK=4.672 MPa and a speed rise of 1.644 m/s. At $\omega\tau=2$ the predicted storage gain and loss are 0.8 and 0.4 of ΔK. A mixture with equal weights at τ/2 and 3τ/2 has the same loss at 2 but misses the calibration at 1. More generally each positive normalized relaxation has loss $z/(1+z^2)\le1/2$, with equality only at z=1. Saturation at 1 therefore already fixes every visible rate in this ideal mixture class. Near saturation this uniqueness is poorly conditioned. Equilibrium two-sided pressure noise from independent two-state sites in volume V would be $2k_BT\Delta K\tau/[V(1+\omega^2\tau^2)]$ for conjugate pressure, from the exponential covariance with static variance $k_BT\Delta K/V$. A driven source can violate that relation. No rate or absolute density follows.

## What the water data test

[Lahmann et al.](https://arxiv.org/abs/1501.01494) found fitted polarity changes at $3.9\pm0.1$ °C for laser heating and $4.5\pm0.1$ °C for protons, with a proton residual near 4 °C about 5% of its 15 °C signal. The two double-error boxes miss by 0.2 °C. These are waveform fits with systematics, not matched local pressure measurements. An unknown beam offset of 0.6 °C in equivalent response suffices. A [2026 GSI meeting abstract](https://indico.gsi.de/event/23856/contributions/102581/) reports directional effects with heavy ions. It is preliminary. Momentum transfer, ionization, radiation chemistry, directivity, unequal spectral weights and geometry remain. Fitting a universal scalar to these two numbers would double count any relaxation already in the measured thermal coefficients.

A decisive control would match deposition volumes and spectra, reverse beam directions, measure both axial and transverse components, and jointly measure calorimetric loss and sound dispersion on opposite sides of a resolved relaxation. The even part at matched frequency must transfer between probes. The odd part checks beam momentum. Retain directional even anisotropy as a rival. Isolate a common pole before applying the formula. See [IAPWS](https://iapws.org/technical-guidance/release/LiquidWater), [NPL on frequency coverage](https://resource.npl.co.uk/acoustics/techguides/soundpurewater/) and [ordinary water relaxation](https://doi.org/10.1007/978-3-030-44787-8_14). The illustrative 1420 m/s was a rounded relaxed input, not a measured frozen modulus.
