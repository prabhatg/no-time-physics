# Testing a single scalar range with distributed clocks and forces

[Forecast and extension](bathplan.md) · [Independent calculation](bath.py) · [Replay](bath.log)

**Result.** In an empty test region, a static clock dipole and an acceleration flux can determine the range with no prescribed source charge. The same two coefficients predict a dynamical test for an incident dark field, including coherent interference. The required precision, sensor coverage and bandwidth defeat the examples here. In particular, replacing a surface average by six samples can produce large false failures even with perfect sensors and one scalar.

## Two surface integrals, then a prediction

Use local h coordinates with measured geometry and synchronized clocks. Work to linear order about a stationary background. Take the *change* in a local log clock ratio $y=K\sigma$ and the differential acceleration of two test materials instantaneously at rest $\mathbf a=-Q c^2\nabla\sigma$. Here $Q$ is the difference of their log mass slopes in σ, $\sigma=d\phi/M$ and $M$ is the reduced Planck mass. Use the same materials throughout. Assume a local, linear Klein–Gordon equation
$$
(\partial_t^2-c^2\nabla^2+W)\sigma=J,\qquad W=(c/\lambda)^2=(mc^2/\hbar)^2.
$$
Use a region of volume V with outward normal n. Define volume means $Y=\langle y\rangle$, $\mathbf A=\langle\mathbf a\rangle$ and surface observables
$$
\mathbf P=V^{-1}\oint y\mathbf n\,dS,\qquad
F=V^{-1}\oint\mathbf a\cdot\mathbf n\,dS.
$$
P has units of inverse length, F of inverse time squared. Integrating the gradient and the field equation gives, with $b=Q/K$,
$$
\mathbf A=-bc^2\mathbf P,\qquad F=-b(\ddot Y+WY)+Q\langle J\rangle .
$$
The first identity is kinematic. The second tests dynamics. Fields produced anywhere outside V, incident waves and their reflections enter without specifying a radial profile. A prescribed smooth weight ψ supported inside the apparatus also works, replacing each surface integral by the negative integral against $\nabla\psi$ and normalizing by $\int\psi$. All observables then use the same weighting.

* In a static source-difference run with $\langle J\rangle=0$, infer $b=-A_i/(c^2P_i)$ from a resolved dipole component. Hold out the other components. Infer $W=-F/(bY)$ from the monopole. Require a real positive W for a stable finite range. An unknown additive clock offset ruins the monopole, so subtract controlled reference records.
* For a different source, another shape or a halo field at angular frequency ω, predict $F_\omega=b(\omega^2-W)Y_\omega$. A short record needs no Fourier approximation. For $w=w'=0$ at both ends and $X_w=\int wX\,dt$, predict $F_w=-b(Y_{w''}+WY_w)$. Use smooth windows and independently characterized instrument transfer. A broad window can erase the signal.
* A vanishing dipole cannot calibrate b. Alternatively two resolved nonzero Y readings at different squared frequencies determine slope b and intercept $-bW$ from F/Y. Unequal source charges cancel. At the rotor study's 0.8 and 1.6 mHz the leverage $\Delta\omega^2/W$ is only $8.43\times10^{-22}$ for λ=1 m. A null monopole requires zero flux, without determining W. Retain undivided equations near zeros. No amplitude-only fit may discard phase reversals.

These are tests of a local operator and common response coefficients. Two fields with the same b and squared frequencies W and 2W are indistinguishable by these averages if the second field contributes a fixed fraction f of total Y. The inferred value becomes $(1+f)W$. Changing f from 1/4 to 1/2 after calibration leaves a residual $-bWY/4$. Conversely a single field with environment-dependent coefficients or higher derivatives can fail. A rank-one nuisance that also satisfies the local equations survives. A verification does not establish that the field supplies cosmological dark matter.

## Coverage can dominate the result

Use a unit-radius ball in meters and $\sigma=\cosh(z/\lambda)+0.3\sinh(z/\lambda)$ per unit central perturbation. The two static calibrations recover b and λ for 1 and 1000 m. The alternative calibration at $\omega^2=0,W/4$ also predicts the withheld wave. Independent 64-point quadrature integrates the field over cross sections and acceleration on the boundary for eight static or oscillatory examples, including the zero-wave-number limit. For plane waves with $x=kR$, the volume multiplier is $3(\sin x-x\cos x)/x^3$. This covers a standing cosine as well. An odd standing wave centered on the ball gives Y=F=0 despite nonzero local gradients. At any one frequency, the pointwise identity
$$
 |\mathbf a|^2/(b^2c^4)-\tfrac12\nabla^2|y|^2=(\omega^2-W)|y|^2/c^2
$$
shows why discarding interference in a local power comparison can fail.

**Counterexample for six normal accelerometers.** Add a static solution
$$
 U(\mathbf r)=\sum_{i=1}^3\cosh(r_i/\lambda)-3\,\frac{\sinh(r/\lambda)}{r/\lambda}.
$$
Its angular mean vanishes on every concentric sphere because the second term subtracts the rotational mean. It vanishes at the center and contributes exactly zero true flux. Normalize the addition to 0.01 at the six axis points relative to a unit central spherical background $\sinh(r/\lambda)/(r/\lambda)$. At all six points its outward derivatives agree. The apparent fractional flux errors are **0.1113** at 1 m and **1.20×10⁵** at 1000 m. The large latter error reflects the tiny true static flux. This is a regular interior solution requiring suitable external boundary data. The construction puts no bound on the resources for generating it. Off-axis scans, independently bounded multipoles or a controlled quadrature error are essential. The ball would have to lie entirely inside the external sources' empty cavity. A rotor crossing the ball invalidates the vacuum identity.

## Expansion and a local halo wave

For a comoving region of flat expanding h spacetime, replace the spatial gradient by the physical gradient and use proper areas and volumes at each time. The comoving mean commutes with differentiation at fixed comoving labels. Its equation acquires $3H\dot Y$ inside the parentheses. At 67.4 km/s/Mpc the ratio $3H/\sqrt W$ is $2.19\times10^{-26}$ for λ=1 m. A locally supported instrument does not follow that Hubble flow. In local inertial coordinates the curvature scale for a meter is roughly $(HR/c)^2\sim5\times10^{-53}$ for $|\dot H|\sim H^2$. Terrestrial tides and motion require separate subtraction. Cosmological production and the changing thermal potential can set the incoming state and renormalized W. A time-varying W cannot simply be taken out of the window.

For illustration set $d=10^{-6},K=0.35,Q=0.003$. Put 0.4 GeV/cm³ of **local** energy density into one plane wave with $k\lambda=10^{-3}$. The dimensionless amplitude is $|d|\sqrt{2\rho_{\rm loc}}/(M\hbar\omega)$ with energy density in natural units. This stipulates the density independently of production. Frequencies and amplitudes are synthetic.

|λ|Rest frequency|Excess frequency|Mean clock amplitude|Mean outward normal acceleration amplitude on R=1 m|
|---|---:|---:|---:|---:|
|1 m|47.713 MHz|23.86 Hz|1.81×10⁻³⁰|4.64×10⁻²² m/s²|
|1000 m|47.713 kHz|0.02386 Hz|1.81×10⁻²⁷|4.64×10⁻²⁵ m/s²|

The point acceleration amplitude is $1.39\times10^{-18}$ m/s² for both, mostly cancelling across the sphere. The dynamical flux near threshold requires W precise to appreciably better than a part per million. At 47.7 MHz light travel across a meter already matters for phase. Mechanical transfer, aliasing, the velocity-dependent force on moving probes, clock interrogation, source subtraction and intra-array calibration all need independent controls. These figures give no demonstrated laboratory reach.

## A hot medium modifies the pole

Consider a deliberately simple neutral fluid at rest with mass density ρ, number contrast u, sound speed s and log mass slope q. Keep the expansion of $\rho c^2(1+u)e^{q\sigma}$ through quadratic order and add compressional energy density $\rho s^2u^2/2$. Subtract equilibrium terms. Neglect trace corrections of relative order $P_{\rm gas}/(\rho c^2)$, independent changes of elastic constants, wall displacement and self-gravity of the gas. Linear number conservation and damped longitudinal momentum balance give
$$
 J=-8\pi Gd^2q\rho(u+q\sigma),\qquad
 (\partial_t^2+\Gamma\partial_t-s^2\nabla^2)u=q c^2\nabla^2\sigma.
$$
For a bulk Fourier mode with convention $e^{-i\omega t}$ the inverse scalar response $D=c^2k^2+W-\omega^2$ acquires
$$
 \Pi=B\left(1-\frac{c^2k^2}{s^2k^2-\omega^2-i\Gamma\omega}\right),\qquad
 B=8\pi G d^2q^2\rho .
$$
The first term comes from the second mass derivative. The second represents pressure-driven matter redistribution. Its static sign reduces stiffness, with stability requiring $D(0)+\Pi(0)>0$ for each nonzero allowed mode in this model. Near sound resonance even one fundamental scalar has a second coupled mode. The propagator depends on frequency and wave number separately. An identical medium can still multiply a separable source and target response by a common function. Altering the medium or its overlap between columns can change a fitted range. For a sealed rigid volume, integrating $\dot u=-\nabla\cdot\mathbf v$ with zero normal flow gives $\langle u\rangle=0$ from initial number balance. Uniform q and ρ then leave only $W+B$ in the integrated flux law. This cancellation fails for subvolumes, weighted averages, spatially varying composition or moving walls.

Take ρ=1.2 kg/m³, s=340 m/s, q=0.28, k=π/m, $\Gamma=sk/1000$, T=300 K and λ=1 m. Then $B=1.58\times10^{-22}$ s⁻². The static ratio Π/D is $-1.26\times10^{-28}$ and the magnitude at sound resonance is $1.26\times10^{-25}$. These are **off-shell** transfer corrections for this chosen acoustic mode. They cannot bound a general shift at $D=0$. Classical equipartition for one real compression mode of effective volume 1 m³ gives rms $u=\sqrt{k_BT/(\rho s^2 V_{\rm eff})}=1.73\times10^{-13}$. The mode's pressure is 2.40×10⁻⁸ Pa rms and the corresponding scalar fluctuation near sound resonance is about 10⁻⁵² in σ. Direct pressure, optical-index and thermal forces require their own noise budgets. Acoustic damping requires a fluctuating bath in equilibrium. These are integrated single-mode estimates, with no detector bandwidth or spectral likelihood implied.

## Scope and precedents

[The 1993 Gauss-law experiment](https://doi.org/10.1103/PhysRevLett.70.1195) used gravity gradients in an inverse-square test. [Hees et al.](https://arxiv.org/abs/1807.04512) treat both clock signals and differential accelerations for scalar dark matter. [Clock fifth-force proposals](https://arxiv.org/abs/2207.14310) and [separated clock and cavity measurements](https://arxiv.org/abs/2312.13723) address related responses and baselines. [Bean et al.](https://arxiv.org/abs/0709.1128) analyze coupled fluid instability in cosmology. [Minimal targets for dilaton detection](https://arxiv.org/abs/2408.16816) studies the early thermal potential. The contribution here is a conditional joint calibration and its coverage and medium failure tests. The identities follow from standard field theory and integration. No priority or detected field is claimed. Both elapsed time and spatial integrals use h geometry and calibrated instruments. Equal records in a fundamental metric remain possible. Arb enclosures concern fixed inputs. Floating-point quadrature is a separate implementation check.
