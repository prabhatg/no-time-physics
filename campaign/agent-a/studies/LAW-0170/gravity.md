# Gravity in a cosmological rest frame

**CONDITIONAL construction.** The [stationary spacetime theorem](spectrum.md) motivates breaking boost invariance of the state. Here is one explicit Einstein–Langevin response driven by the **same unit count variance** used in LAW-0169. It is a homogeneous stochastic closure on a prescribed background. The noise kernel is classical. A renormalized quantum influence functional, its dissipation term, and a spatially complete perturbation theory have not been derived. See [Hu and Verdaguer](https://arxiv.org/abs/0802.0658).

## Generate the drive before solving for the metric

**CONDITIONAL inputs.** Fix $M=2.435\times10^{27}$ eV, $3M^2H^2=2.5\times10^{-11}/.69991$ eV⁴ and use c=ℏ=1 unless converted to SI. This gives H=2.15290×10⁻¹⁸ s⁻¹. Take the past of one comoving geodesic in a reference flat de Sitter slicing, truncated at sliding depth U/H in proper time. The physical past-ball radius at dimensionless lag y is $(1-e^{-y})/H$. Put
$$
F(u)=\int_0^u(1-e^{-y})^3dy,\qquad x=H^4 V=4\pi F(U)/3=.12911 .
$$
This fixes U=.72622604 by matching the previous reference present volume, not its full history. No rescaling of the fluctuations is made. The externally supplied volume is needed to center the count. Extend the same scalar signal across the patch. This spatial homogeneity is an extra common drive. It cannot be identified with independent local cones at all positions.

**VERIFIED covariance in this model.** Use $\xi=(N-M^4 V)/V$ and $\chi=\xi/(3M^2H^2)$. The intersection of two sliding cones is the older cone shortened at its early cap by the time separation. In $u=Ht$ the unit-normalized correlation is $C(v)=F((U-|v|)_+)/F(U)$ with $\sigma_\chi=s=1/(3\sqrt x)=.9276813$. The mean population is $1.126\times10^{240}$. Replacing these windows by nested full pasts or changing their spatial extent changes this prediction.

## Force conservation

**VERIFIED response equations.** Use signature −+++. Write the additional stress as $-\xi g_{ab}+U_{ab}$ with $U^a{}_a=0$. For an isotropic stationary perturbation on this background let the total extra energy be r and pressure p. Then
$$
3p=r-4\xi,\qquad \dot r+4Hr=4H\xi,\qquad
U_{00}=r-\xi,\qquad p_U=(r-\xi)/3 .
$$
The traceless part is fixed here by conservation and the retarded solution with no independent homogeneous mode. Free radiation initial conditions would add $a^{-4}$, and traceless anisotropic or tensor perturbations in a spatial model remain independent. The residual $r-\xi$ is of both signs, rms .70418 times the reference density. **REFUTED** Interpreting it everywhere as positive newly generated radiation from an empty bath. It is a stress perturbation. A physical carrier remains missing.

**VERIFIED linear metric.** Write $a_{\rm loc}=e^{Ht}(1+\psi)$ to first order in cosmic proper-time gauge, fixing the integration constant by a spatial calibration at one epoch. Let $b=r/(3M^2H^2)$ and primes denote derivatives in u. The Friedmann constraint and geodesic deviation give
$$
b'+4b=4\chi,\quad \psi'=b/2,\quad
A=\delta(\ddot a/a)=H^2(2\chi-b),\quad
\delta R_{\hat 0 i\hat 0 j}=-A\delta_{ij}
$$
in natural units. In SI use $\delta a_{\rm rel}=A L$ along a fixed short separation L. For angular frequency ratio $w=2\pi f/H$, the normalized transfers to b and $A/H^2$ are $4/(4+iw)$ and $(4+2iw)/(4+iw)$. A static change gives $A/H^2=\chi$ and zero radiation residual. No drive gives zero response. A fluctuating pure vacuum would require $\dot\xi=0$.

**VERIFIED failure of smallness.** Set $B=4\int_0^U C(v)e^{-4v}dv=.4238010$. The stationary filter obeys $E[b^2]=E[b\chi]=s^2B$. Thus the rms of δH/H is $s\sqrt B/2=.30196$, failing the predeclared .1 check. Linear density perturbations below minus the entire reference have Gaussian probability .04888. The following numbers are transfer diagnostics, with **no** controlled full-amplitude cosmological inference.

## A nonlinear necessary condition independent of the initial expansion

**VERIFIED for an external trace, exploratory.** Retain the fixed trace realization as a function of proper time while allowing the local scale factor to respond nonlinearly. Keep the background vacuum and neglect other matter. The Einstein trace equation gives $z''=4(1+\chi)z$ for $z=a_{\rm loc}^2$. Any strictly positive solution on an interval of dimensionless length D implies for real endpoint-zero g
$$
\int[g'^2+4(1+\chi)g^2]du=\int[g'-(z'/z)g]^2du\ge0 .
$$
This follows by integrating the cross term. For $g=\sin(\pi u/D)$ it excludes any realization with $X=\int_0^D W(u)\chi(u)du<-1-\pi^2/(4D^2)$, where $W=2g^2/D$. Neither a different initial expansion nor initial traceless radiation repairs such a trace.

**VERIFIED arithmetic.** The variance of X is $2s^2\int_0^{\min(D,U)} C(v)\int_0^{D-v}W(u)W(u+v)\,du\,dv$. [Closed integrals](sky.py) use complex exponential moments. [Independent quadrature](boost.py) uses the defining integrals.

| Duration in H⁻¹ | SD of X | Threshold | Lower bound on failure probability |
|---:|---:|---:|---:|
| 1 | .603875 | −3.46740 | 4.68×10⁻⁹ |
| 2 | .452686 | −1.61685 | .0001773 |

**VERIFIED probability scope.** The per-point weight in X is bounded by $1/(3M^2H^2V)$ because W is nonnegative with integral one. Split the Poisson measure into n independent thinnings. In the limit their summed absolute third centered moments tend to the integral of the absolute cubed point weight, bounded by the maximum weight times the variance. The classical Berry–Esseen inequality with conservative constant one thus bounds the normal CDF error by that maximum divided by SD, below $10^{-118}$. Intervals with disjoint driving supports separated by more than U use independent points. Infinitely many trials therefore almost surely preclude an everywhere positive solution for this eternally prescribed process. **UNRESOLVED** Backreaction changing the point measure or cap, ordinary matter and inhomogeneities. The test is neither a collapse probability for our Universe nor a bound on all count dynamics.

## Instrument comparisons

**VERIFIED conditional spectra.** With $I(w)=\int_0^U C(v)\cos(wv)dv$ the one-sided tidal power per Hz is
$$
S_A(f)=4H^3s^2 I(w)\frac{4(w^2+4)}{w^2+16}.
$$
The formal zero-frequency long-time rate of velocity variance at fixed separation is $L^2 S_A(0)/2$. It is $2.8560\times10^{-54}$ m²/s³ for one metre and $6.3917\times10^{-32}$ at one AU. These are response coefficients with baseline held fixed, not predictions that laboratory velocities diffuse over seconds. At short times relative velocities are correlated and the increment variance starts quadratically. No experiment here observes for many Hubble times. The high-frequency tail of the sharp moving cap has $I(w)\sim F'(U)/(F(U)w^2)$. Smooth time averaging or non-Poisson microscopic structure can lower this tiny signal.

| Observable | Transfer from A | Formal RMS at long wavelengths | ASD at 1 mHz per √Hz |
|---|---|---:|---:|
| LPF differential acceleration, .376 m | L | 2.67×10⁻³⁶ m/s² | 3.19×10⁻⁴² m/s² |
| 10 m differential atom phase, pulse interval T=1 s | $(4\pi/780\,{\rm nm})LT^2\,{\rm sinc}^2(\pi fT)$ | 1.14×10⁻²⁷ rad | 1.37×10⁻³³ rad |
| Supported origin and 1 m optical clocks | $-L^2/(2c^2)$ | 3.95×10⁻⁵³ fractional | 4.72×10⁻⁵⁹ fractional |
| Modified cyclotron frequency | $-1/[\omega_+(\omega_+-\omega_-)]$ | 5.65×10⁻⁵² fractional | 6.75×10⁻⁵⁸ fractional |
| Axial frequency | $-1/(2\omega_z^2)$ | 1.97×10⁻⁴⁹ fractional | 2.36×10⁻⁵⁵ fractional |

**CONDITIONAL readout.** [Arithmetic](sky.log). The clock transfer follows from the local tidal potential $-A r^2/2$ with stationary supported clocks. The atom transfer assumes short pulses, neglects propagation delay and integrates the triangular sensitivity function. For the ideal trap, $\omega_z^2\to\omega_z^2-A$ and $\omega_+\omega_-\to\omega_z^2/2+A$ at fixed magnetic field. Thus the perturbation of the sum of three squared frequencies is exactly −3A in the quasistatic limit. Frequencies from [BASE](https://arxiv.org/abs/1901.09860) are rounded separately. At 3 mHz the LPF estimate is $1.064\times10^{-42}$ m/s²/√Hz, about $6.1\times10^{-28}$ of its [published 1.74±.05 fm/s²/√Hz level above 2 mHz](https://doi.org/10.1103/PhysRevLett.120.061101). Noise, environmental gravity, instrument transfer and systematic errors are not fitted. The predicted tidal channel is beyond this comparison.
