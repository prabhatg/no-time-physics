# Why the static rule fails, and which directions matter

The scalar continuum limit with metric matter has the exponential metric and the dynamics of the polarizable-vacuum model. Compare [Ibison, Eqs. 38–44](https://arxiv.org/pdf/astro-ph/0302273) with $K=e^{-2u}$. This historical model is a prior, not a discovery. Here it comes from a particular exchange graph. The following checks isolate the **constant-α metric control**, so they survive removal of the [electromagnetic failure](clocks.md). Use $c=1$.

## Static success and moving failure

With an isolated spherical weak source, the external static solution is $u=-G_N M/r$. Expanding the lapse and spatial metric gives the familiar static $\beta=\gamma=1$. This passes the leading light-bending check. But the metric has no stationary spin-odd term. For an axisymmetric source at rest in the preferred frame it predicts zero frame dragging. [Gravity Probe B](https://arxiv.org/abs/1105.3456) measured −37.2 ± 7.2 mas/year compared with −39.2 from GR. The simple zero versus GR Gaussian log ratio is −13.31. This is conditional on the frame and absence of other drifts. A translating source warrants a stronger check.

Take a weak spherical bound body of unperturbed rest energy $E_0$, with nongravitational binding described by Lorentz-invariant matter and negligible internal pressure at leading order. Write $B>0$ for Newtonian gravitational binding magnitude. At first order in G evaluate field exchange on the boosted unperturbed body. The action $-m\int dt\,\sqrt{e^{2u}-v^2e^{-2u}}$ gives a vertex $m\Gamma(1+v^2)$ with $\Gamma=(1-v^2)^{-1/2}$. The co-moving scalar Green function has denominator $\mathbf k^2-(\mathbf k\cdot\mathbf v)^2$. Its position-space factor is $\Gamma/\sqrt{r_\perp^2+\Gamma^2r_\parallel^2}=\Gamma/r_{\rm rest}$ for a Lorentz-contracted body. Hence

$$
L_{\rm bind}=B\Gamma^3(1+v^2)^2=B(1+7v^2/2)+O(v^4).
$$

A covariant mass deficit would contribute $B/\Gamma$. Thus inertia is $E_0+7B$ while rest energy is $E_0-B$. Uniform-background dilation of the continuum gives the latter as the static charge too. With signed $\Omega=-B/E_0$ this gives $m_g/m_i=1+8\Omega$. Internal-pressure and structural corrections are higher order for this cold weak source. A Lorentz-violating microscopic material need not have the assumed contraction. That would require a separate test of moving rods.

**Independent cross-check.** In the [standard PPN convention](https://arxiv.org/pdf/1403.7377), use positive Newtonian potential $U_+$, rest density $\rho$, specific internal energy $\Pi$ and pressure $p$. The material source is $T^{00}+e^{-4u}T^{ii}=\rho(1+\Pi+2v^2+2U_+)+3p$ to the required order. Nonlinear field time terms enter beyond this order. Expand the retarded solution with $X=\int\rho'|\mathbf x-\mathbf x'|\,d^3x'$:

$$
u=-U_+-2\Phi_1-2\Phi_2-\Phi_3-3\Phi_4-X_{,tt}/2.
$$

The standard scalar potentials have source densities $\rho v^2,\rho U_+,\rho\Pi,p$. Remove $X_{,tt}$ from $g_{00}$ by the lower-index gauge generator $\xi_0=X_{,t}/2$. This gives $g_{0i}=(V_i-W_i)/2$ by continuity. Comparing the coefficients of the usual two current potentials gives $\alpha_1=-8,\alpha_2=0$, other non-GR parameters zero, and $\eta_N=4\beta-\gamma-3-\alpha_1+2\alpha_2/3=8$. This also explains why changing only the scalar speed to $s_g$ cannot cure the model. The retardation coefficient acquires $1/s_g^2$, so $\alpha_2=s_g^{-2}-1$, while $\alpha_1$ stays −8 and $\eta_N=22/3+2/(3s_g^2)$.

The [2026 LAGEOS analysis](https://arxiv.org/abs/2602.00867) probes $\alpha_1$ at about $2\times10^{-5}$ for the CMB rest frame. The predicted Earth–Moon differential acceleration is about $8(-4.45\times10^{-10})=-3.56\times10^{-9}$ versus [INPOP17a](https://arxiv.org/pdf/1710.09167) at order $10^{-14}$. Both are serious failures. No large-deviation significance from an extrapolated ephemeris fit is required.

## A second check using radiation

For a weak circular binary at rest in the preferred frame the total source and leading dipole give no oscillatory radiation to the order considered. The retarded quadrupole is $u_{\rm rad}=-G_N n_i n_j \ddot I_{ij}/(2r)$. The factor 1/2 is from Taylor expansion. The flux $r^2\langle\dot u^2\rangle_\Omega/G_N$ gives

$$
P=G_N[(\mathrm{tr}\,\dddot I)^2+2\dddot I:\dddot I]/60.
$$

For constant trace this is **one sixth** the GR tensor power. This differs from the two-thirds result in the cited polarizable-vacuum paper. Its Eq. 41 has $G/(c^2r)$ while Eq. 43 has $2G/(c^2r)$ even for the unchanged monopole. We retain the Newton-normalized amplitude and flag this discrepancy for external review. At the masses used for [PSR J1738+0333](https://arxiv.org/abs/1205.1450), naive substitution gives −4.62 or −18.47 fs/s versus −25.9 ± 3.2. Compact-body charges, a new mass determination, orbital motion relative to the preferred frame and dipole emission remain unresolved. This is not a pulsar likelihood. A plane wave of the scalar metric has $R_{0i0j}=(\delta_{ij}+n_i n_j)\ddot u$ to first order and lacks two independent tensor polarizations.

## Constructive extension after failure

For static matter the scalar vertex for a stress tensor $T$ is $a+\mathrm{tr}S$, with $a=T^{00}$, $\mathbf j=T^{0i}$ and $S=T^{ij}$. Seek the smallest change in a rotationally invariant, derivative-free bilinear exchange numerator preserving this static response when one source is at rest:

$$
B=(a+\mathrm{tr}S)(a'+\mathrm{tr}S')+
b\,\mathbf j\cdot\mathbf j'+c\,S:S'+d\,\mathrm{tr}S\,\mathrm{tr}S'.
$$

Require motion of a bound pair to preserve its rest mass. For two dust lines moving together the polynomial must be $(1-v^2)^2$ instead of $(1+v^2)^2$. Therefore $b=-4$ and $c+d=0$. A pure current correction passes this test. It fails for a unit null stream and a unit rest source under a transverse boost. At speed .6 the current-corrected value goes from 2 to 3.125. The added stress combination is $-0.5625c$ in this case. Requiring the same reading fixes $c=2$ and $d=-2$. The result is precisely

$$
B=2T_{\mu\nu}T'^{\mu\nu}-T^\mu{}_\mu T'^\nu{}_\nu .
$$

This is the familiar massless spin-two conserved-source numerator with Newton normalization. The need for a common boost and the invariant scalar denominator are supplied. There is no proof that the six-port action produces the additional degrees of freedom. An unconstrained negative current-energy oscillator would be unsafe as a completion. One needs constraints and a healthy propagator, as in [LAW-0442](../LAW-0442/README.md).

For two equal-energy null beams with direction cosine $z$, divide by the product of energies. The predictions are $4$, $4(1-z)$ and $2(1-z)^2$ for scalar, current-corrected and full stress respectively. Co-propagation alone misses the current rival. Perpendicular beams give **4, 4 and 2**. [Exploratory test](direction.py) with seed 446 transforms unnormalized line momenta, including energy changes. The full expression passed 256/256 boosts within $10^{-9}$, the others 0/256. [Log](direction.log). These are exchange numerators. Finite beam geometries, supports and propagation kernels are essential for a measured force.
