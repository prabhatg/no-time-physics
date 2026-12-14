# A replacement for the attractor swap

**VERIFIED algebra, conditional physics.** The earlier scalar signatures remain discriminators. With a canonical scalar χ, $\dot\chi/H=v$, $K=v^2=3\Omega_\chi(1+w_\chi)/2$, $A=d\ln\alpha/d\tau$, logarithmic frequency slopes Y of E3/E2 and C of E3/Cs, and $u_i=v\partial_\chi\ln m_i$:

| Hypothesis | Signature at leading order |
|---|---|
| [LAW-0163](../LAW-0163/transfer.md) compensated, fixed masses | **CONDITIONAL** $d\ln\mu/d\ln\alpha=9/13400$, $C/Y=117643/93130\simeq1.26321$. The unprotected slow field failed LAW-0164. |
| [LAW-0164](../LAW-0164/force/README.md) universal benchmark | **CONDITIONAL** For r=36 the two ratios are 34.33387 and −3.68718. The exact one-loop universal r=137π/12 gives 34.20657 and −3.66882. |
| One unscreened scalar, specified material response | **VERIFIED** $\eta_s^{ij}[K+u_s(u_i+u_j)/2]=u_s(u_i-u_j)$. For electromagnetic response alone and weak forces, $\eta_s^{ij}(1+w_\chi)\simeq 2(A/H)^2Q^s_e\Delta Q_e^{ij}/(3\Omega_\chi)$. |
| [Two matched sources](../LAW-0164/joint.md), arbitrary mass slopes | **VERIFIED** With $R_s=(2+\eta_s)/(2-\eta_s)$ and $t=u_i-u_j$, $K(R_i-2+1/R_j)^2=t^2(R_i/R_j-1)$. Two different source compositions are required. The signal is beyond present small-attractor sensitivity in the earlier example. |
| Pure pseudoscalar with no scalar mass or gauge response | **CONDITIONAL** $A=\dot{\ln\mu}=Y=C=0$ and scalar $\eta_s=0$. Then $R_i=R_j=1$, t=0 and the swap test reduces to 0=0 for every w. C/Y is undefined. |

**UNRESOLVED exact nulls.** These leading zeros concern spin-averaged clocks and unpolarized monopole exchange, away from CP violation and with the other moduli held fixed. A QCD angle away from its minimum can affect nuclear masses. Explicit breaking, coupled rolling saxions, higher-order exchange, electromagnetic backgrounds or varying phases of fermion masses can change them. Vanishing drift does not force $w=-1$.

## From polarization to expansion without an absolute angle

**CONDITIONAL test.** In a flat Einstein or HT background let $n=\ln(1+z)$, $E=H/H_0$, $B_{\rm obs}(n)=\beta(n)+b$ with a constant instrument angle b, and
$$
D(n)=E^2-\Omega_m e^{3n}-\Omega_r e^{4n}.
$$
Use dust, radiation, one canonical homogeneous pseudoscalar and an arbitrary constant. No other time-dependent component, spatial curvature, energy exchange, propagation rotation or source-angle trend is included. With $\phi=f\theta$, $g=g_{\phi\gamma}$ constant and primes denoting n derivatives,
$$
D'=\frac{\dot\phi^2}{\bar M_P^2H_0^2}=3D(1+w_{\rm DE}),\qquad
E B_{\rm obs}'=\frac{g\dot\phi}{2H_0}.
$$
The effective equation of state here includes the constant in D. Therefore
$$
\boxed{(E_i B'_i)^2D'_j-(E_j B'_j)^2D'_i=0.}
$$
This removes g, the initial angle, the potential, any constant energy offset, and the constant instrumental offset. It still requires the matter and radiation densities and the relative calibration of the redshift bins. A second moving neutral field can violate the relation because its kinetic energy enters D′ without entering B′. A fixed kinetic ratio can imitate the relation. If all derivatives vanish it loses power. A common multiplicative polarization calibration also cancels from this test.

**VERIFIED alternative for finite intervals.** For constant roll sign,
$$
B_{\rm obs}(n_2)-B_{\rm obs}(n_1)=
\frac{g\bar M_P}{2}\operatorname{sgn}(\dot\phi)
\int_{n_1}^{n_2}\frac{\sqrt{D'(n)}}{E(n)}\,dn .
$$
Two disjoint intervals eliminate the prefactor by cross multiplication. Turning points require the signed integral. The triangle inequality gives an upper bound with the absolute prefactor. A coarser Cauchy bound is $|\Delta B|^2\le(g\bar M_P/2)^2\,\Delta D\,\int dn/E^2$ for increasing n. This version needs no local derivative of a measured polarization angle.

**CONDITIONAL numerical discriminator.** With the [frozen rolling history](cosmos.md), after subtracting a common offset the ratio
$$
\frac{B_{\rm obs}(1099)-B_{\rm obs}(7)}
     {B_{\rm obs}(1099)-B_{\rm obs}(1)}
\in [0.01755,0.01763]
$$
uses redshift arguments here. The numerator is only about 0.0000335 degree. This is an exploratory follow-up to the preregistered individual screens. An early rotation completed before reionization or a calibration error confined to one band can give a different pattern at the same total angle. The thin-screen approximation must be replaced with actual emission kernels. Source-intrinsic polarization offsets, differing instruments, dust EB and plasma rotation are real confounders. Polarization is measured modulo π, so consistent unwrapping is required.

## The four-volume derivative tests the potential

**VERIFIED further reduction.** Write $U=H_0(T-T_*)/V_0$ increasing toward today, $\kappa=gf/2$, $m_*^2=B/f^2$ for the cosine amplitude B of the rival. Then $d/dU=-E a^{-3} d/dn$. Define
$$
J=\frac{d}{dU}\left(a^3 E B_{\rm obs}'\right)
=-\kappa\frac{m_*^2}{H_0^2}\sin\theta .
$$
Because $\theta=\theta_0-(B_{\rm obs}-b)/\kappa$, J as a function of the unwrapped observed angle satisfies $J_{,BB}+J/\kappa^2=0$ where the motion can be inverted. For a spacing s in observed radians,
$$
J(B_{\rm obs}+s)+J(B_{\rm obs}-s)=2\cos(s/\kappa)\,J(B_{\rm obs}).
$$
Equal-angle triplets at two centers must give the same multiplier, so one can eliminate κ without fitting a photon anomaly. A second harmonic replaces the multiplier in that component by $2\cos(2s/\kappa)$. [Exact algebra and failure control](tests.py). Avoid a center with zero torque or a spacing giving degenerate cosines. The tiny sampled arc and differentiating noisy data make this a demanding shape test. It is a derived relation in the cosine model, not a consequence of a new ontological time.

## A spin channel and a cheaper check

**CONDITIONAL spin predictions.** Allow $\mathcal L_{\rm der}=c_f(\partial_\mu\phi)\bar\psi_f\gamma^\mu\gamma^5\psi_f/(2f)$. The photon interaction does not fix $c_f$. For disjoint nonrelativistic spins $\mathbf S=\boldsymbol\sigma/2$ the long-distance potential in a convention with equal-sign pseudoscalar couplings is
$$
V_{12}=\frac{c_1 c_2}{f^2}
(\mathbf S_1\cdot\nabla)(\mathbf S_2\cdot\nabla)
\frac{e^{-m r}}{4\pi r}.
$$
Here m is the local fluctuation mass. See [Daido and Takahashi, Eq. 18](https://arxiv.org/pdf/1704.00155). At mr small the numerator is $3(\mathbf S_1\cdot\hat r)(\mathbf S_2\cdot\hat r)-\mathbf S_1\cdot\mathbf S_2$ over $4\pi r^3$. Unpolarized averaging removes the leading dipole contribution. A rotating spin sensor with velocity u relative to a homogeneous field experiences a projected splitting
$$
|\Delta E_f|=|c_f u_\parallel \dot\phi|/f,\qquad
\frac{|\Delta E_f|}{H_0}=\frac{|c_f u_\parallel|}{|\kappa|}E|B_{\rm obs}'|.
$$
At projected speed 0.001 and $H_0=7\times10^{-11}$ per year this is about $1.93\times10^{-22}|c_f|$ Hz today in the trial, converting angular frequency to cycles. Zero direct fermion coupling gives a tree-level null. Radiatively induced derivative terms require matching. Magnetic pickup or a spatially varying background would contaminate the test.

**CONDITIONAL first measurement.** Start with existing polarization maps. Within the same calibrated frequency channel estimate the differential rotation of reionization and recombination components with preregistered masks, common-angle nuisance, frequency-dependent plasma term, foreground alternatives and full covariance. Retain rejected observations and analyze signed differences. A robust difference above the predicted range after transfer-kernel corrections challenges the history, while a secure late rotation above the QCD bound challenges the aligned bicubic under its assumptions. Tomographic nulls alone do not identify the matter sector. A nonzero independently replicated spin-averaged Yb⁺ drift after oscillator-transfer corrections would already contradict the pure-shift closure as a sole explanation. No access to raw map or clock records is assumed here.
