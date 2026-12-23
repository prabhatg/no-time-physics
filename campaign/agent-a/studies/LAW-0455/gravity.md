# Does the reference follow gravity after paying for the source?

Use the [canonical model](model.md), positive potential $U$ for a positive mass, $N=1-U$, $u=\delta\ln f$ and $\theta=-u$ up to a constant in the bare branch. Weak equal Einstein potentials, universal clocks and slow orbits give the matter metric $\tilde g=(f/f_0)^2g_E$. Its time and space potentials are $U-u$ and $U+u$. Clocks therefore compare $N f$. The spin Hamiltonian for a Dirac particle after a chiral rotation is $-\hbar c\,\boldsymbol\sigma\cdot\nabla\theta/2$. For proportional gradients in the same channel,

$$
k_{\rm obs}=\frac{u}{2(U-u)},\qquad
\gamma_{\rm obs}=\frac{U+u}{U-u},\qquad \gamma_{\rm obs}-1=4k_{\rm obs}.
$$

For a varied profile use gradients for accelerations and the appropriate light-path integral for delay. These ratios apply to a common mode without extra anisotropic stress or axial counterterms. [Cassini](https://doi.org/10.1038/nature01997) found $\gamma-1=(2.1\pm2.3)10^{-5}$. In a scale-independent linear model the upper Gaussian endpoint gives $k<1.652\times10^{-5}$, or a positive gap below 0.172 pHz. Solar and terrestrial gradients need not transfer for finite range. Assigning that bound to every lab model would be incorrect.

## Three levels of backreaction

**1. Prescribed lapse.** In a fixed background $\mu=\omega/N$. An equilibrated quartic with no direct matter loading gives $u=U$, hence $\theta=\ln N$ to first order. It gives the old $+1/2$ relative to the bare acceleration. However $N f$ is constant. Universal massive probes have *no* leading orbital attraction on this branch. A measured half-slope has not been derived.

**2. Locally weak background.** Let $M$ be the reduced Planck scale. Including the scalar charge of matter gives the static Fourier equation

$$
(q^2+K) u=\alpha\left[\frac{h}{M^2}U-\frac{\delta\rho_m}{2M^2}\right].
$$

The first term is the clock response $\chi K U$ and the second is the same material's scalar source. With $q^2 U\simeq\delta\rho_m/(2M^2)$ the second dominates for $q^2\gg h/M^2$. The sign reverses. Equality would occur precisely where the weak-medium approximation needs checking. For example $\chi=\alpha=1$ and $K R_\oplus^2=1$ require $h/c^2\simeq1.32\times10^{12}$ kg/m³. A passive dilute medium cannot do this on Earth. For a point source in the weak-background approximation the value ratio is $\chi-(\chi+\alpha)e^{-\sqrt K r}$ and the gradient ratio replaces the exponential by $(1+\sqrt K r)e^{-\sqrt K r}$. The direct charge cannot be ignored simply because one clock calibration worked.

**3. A closed self-gravitating check.** To remove the infinite homogeneous-background ambiguity, consider a positively curved Einstein static universe of radius $a$, supported by this rotating fluid and a chosen constant vacuum term. Use the Einstein constraints $h=2M^2/a^2$ and $\rho_{\rm total}=3M^2/a^2$. This is a mathematical control. The homogeneous scale mode has no stability guarantee. No cosmological fit is claimed.

For scalar harmonics $x=n(n+2)$, $n\ge2$, put $d=Ka^2$, $z=\Omega^2a^2$ and $r=a^2\delta\rho_m/(2M^2)$. At rest a small conserved dust perturbation on the empty matter background has zero first-order pressure. Use Newtonian gauge, lapse $1-U$, spatial factor $1+2U$. The intrinsic scalar curvature perturbation on the slice is $4(x-3)U/a^2$. The Hamiltonian constraint thus reads $(x-3)U=\delta\rho_{\rm total}a^2/(2M^2)$. The linear fluid has $\delta p=h t$, $\delta\rho=h(t+2u)$ with $t=U+\delta\dot\phi/\mu$. The spatial trace equation gives $t=U-a^2\ddot U$. The scalar equation gives $(x+d-z)u=2\alpha t-\alpha r$. For static nonconstant modes,

$$
r=(x-4)U-2u,\qquad (x+d)u=\alpha(2U-r).
$$

Eliminating $r$ without dividing by $U$ gives the measured result

$$
\boxed{\frac{u}{U-u}=\frac{\alpha(6-x)}{x+d+\alpha(x-8)}<0}
\quad (x\ge8,\ \alpha>0,\ d\ge0).
$$

This describes the sourced response away from singular static modes. The lapse alone would predict the opposite sign. For $d=2$, $\alpha=1$ the first harmonic tested gives $k=-0.1$ and short waves approach $-1/4$. These are harmonic coefficients, not a prediction for every location relative to a compact source. The static force sign result uses only the constrained matter response, not the hydrostatic clock approximation.

For free linear perturbations put $r=0$, so $2u=(x-4-z)U$. The determinant is

$$
(x-4-z)(x+d-z)-4\alpha(1+z)=0.
$$

The sum of its roots is positive. The discriminant is $(d+4+4\alpha)^2+16\alpha(x-3)>0$. Both are positive for all $n\ge2$ exactly when $\alpha<8+d$, with equality marginal at $n=2$. The barotropic long-wavelength limit with $d=2\alpha/\chi\to\infty$ gives $z=c_s^2(x-3)-1$, recovering the [Einstein static inhomogeneous criterion](https://arxiv.org/abs/gr-qc/0302094). The homogeneous and dipole sectors are excluded. Constraint propagation can also be checked from phase conservation, $a^2(\delta\ddot\phi/\mu+4\dot U+2\dot u)+x\delta\phi/\mu=0$. It is consistent with the two equations above. [Numerical checks](rotor.py) solve both systems in 128 seeded cases. The [Lean](Work.lean) algebra checks the elimination and sign once these equations are given.

## Strong CP turns the infinite-range phase into a finite-range response

For six Dirac quarks with identical mass phases, $\bar\theta=\theta_{\rm bare}+\arg\det M_q=\theta_{\rm bare}+6\theta$ modulo $2\pi$. Rotating heavy quarks away transfers their phase into the low-energy angle. There is no extra factor of three for color in this normalization. Adding an opposite bare slope, opposite phase assignments or a relaxing axion changes the hypothesis. A constant offset cancels a constant value only.

Near the aligned vacuum the QCD energy contains $\mathcal X(\delta\bar\theta)^2/2$ with [$\mathcal X^{1/4}=75.44(34)$ MeV](https://arxiv.org/pdf/1812.01008). Corrections to $\mathcal X$ from changing masses enter beyond quadratic order at this aligned point. The CP-even vacuum energy and its derivatives need separate matching. For canonical $F=f$ the static stiffness obeys

$$
K=K_{\rm other}+36\mathcal X/F_0^2,\quad
\alpha=2M^2/F_0^2,\quad
\alpha\ell^2\le \frac{M^2(\hbar c)^2}{18\mathcal X},\qquad
\ell=\hbar c/\sqrt K.
$$

This requires $K_{\rm other}\ge0$ and no compensation. It is the static range, not the full oscillation gap $\Delta$. Numerically $\sqrt\alpha\,\ell\le19.90$ km. The benchmark $\alpha=1$ with negligible additional stiffness gives $\sqrt K=9.916\times10^{-12}$ eV. The angular mode persists. A cancellation can extend the range only by introducing a competing negative term. For pure induced gravity the phase derivative uses $M\sqrt{6+1/\xi}$ instead, and the scalar mass charge is zero.

**Finite source.** For a uniform ball, $x=R/\ell$. The direct Yukawa potential at the surface relative to $\alpha U$ has magnitude

$$
S(x)=\frac{3[(x-1)+(x+1)e^{-2x}]}{2x^3}.
$$

The direct contribution to $u$ is negative. Its force enhancement is $\alpha(1+x)S(x)$. In the Earth example these fractions are $1.459\times10^{-5}$ and 0.004685 respectively, so $k=-0.002332$ and $\bar\theta_{\rm surface}=6.09\times10^{-14}$ after assuming the far-field alignment. The gap has reversed sign and magnitude 0.0243 nHz. This is a uniform-density benchmark. The actual crust, mountains, boreholes and shielding matter over 20 km. The separate hydrostatic term satisfies $\chi\le h/(18\mathcal X)$ in this bare model. With cosmological-size enthalpy it is negligible. The limit does not apply to a medium with arbitrary large local enthalpy or gradients.

**Direct annual bound without choosing the coupling.** Put $L=19.90$ km, $x={\rm AU}/\ell$ and $b=1-R_\odot/{\rm AU}$. At the observer every positive source element lies at least $b\,{\rm AU}$ away. Since $(1+y)e^{-y}$ decreases, the direct Sun force divided by the Newton point force is at most

$$
\frac{(L/{\rm AU})^2}{b^4}[(bx)^2+(bx)^3]e^{-bx}
\le\frac{(L/{\rm AU})^2}{b^4}(4e^{-2}+27e^{-3}).
$$

The code uses a slightly looser $b^{-5}$. This gives $3.42\times10^{-14}$, consistent with the separate uniform-ball maximum $3.21\times10^{-14}$. The direct annual neutron amplitude is below $8.2\times10^{-39}$ e cm for the central conversion, at first order in orbital eccentricity. This bound concerns the Sun's static direct field. Environmental and cosmological changes, Earth response, the independent lapse term or a new light eigenmode require their own transfer. It is not a universal upper bound on oscillating EDMs.

[Force and scale code](gravity.py) · [Values](gravity.log) · [Experimental comparisons](experiment.md)
