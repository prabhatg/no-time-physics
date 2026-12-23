# What gravity does to a circulation's shape

This is the prediction of the [area action](area.md) coupled to the loops from [0451](../LAW-0451/model.md). It is also a prediction of externally supplied general relativity with the same matter action. We use $c=1$. Retain the static leading exchange at weak gravity with $G\lambda_E\ll1$ and $G\lambda_E|\log d|\ll1$, where $\lambda_E=M/L=2\mu_{\rm string}$ and $d$ is a dimensionless core regulator. Omit radiation and nonlinear metric feedback at this order.

## Which part of the stress attracts?

Consider any smooth embedded stationary curve of length $L=2\pi R$ with unit tangent $t$. At equilibrium its spatial tension cancels the phase pressure. The line densities are $T^{00}=\lambda_E$, $T^{0i}=\lambda_E b t_i/2$, $T^{ij}=0$, where $b=2QN/(Q^2+N^2)$ up to the orientation convention. Their distributional divergence vanishes by periodicity and constant line current. In the static spin-two exchange formula the two mixed index contractions have negative sign. Including the factor 1/2 for pairs counted twice gives

$$
E_g=-\frac{G\lambda_E^2}{2} I_b,\qquad
I_b=\oint\!\!\oint \frac{1-b^2 t(s)\cdot t(s')}{\sqrt{|x(s')-x(s)|^2+(dR)^2}}\,ds\,ds'.
$$

The common positive softening is a stated model for a core. It does not determine transverse structure or covariant short-distance dynamics. First-order energy on a degenerate family is evaluated on unperturbed equilibria. The length changes at order $G$ after relaxation and costs order $G^2$ in the stationary energy. Additional intrinsic bending terms at the same order can change this answer.

## Global inequality at balanced circulation

For $b^2=1$ the diagonal divergence cancels. Take $d=0$, fix $s$, set $D=|x(s')-x(s)|$, $u=(x(s')-x(s))/D$, $T=t(s)$, $V=t(s')$, $q=T\cdot u$, $r=V\cdot u$. Then $\partial_{s'}q=(T\cdot V-qr)/D$ and

$$
\frac{1-T\cdot V}{D}+2\partial_{s'}q
=\frac{|T+V-2ru|^2}{2D}\ge0.
$$

Starting just after $s$ and stopping just before returning gives endpoint values $+1,-1$ for $q$. Integrate over both points. **$I_1\ge4L$**, saturated on the circle where the reflected tangent matches. Therefore a circle has the weakest magnitude of static binding in this class. It still has negative binding energy. Six direct shape checks give $I_1/L$ from 4.01329 to 4.20573 at amplitudes .05 to .2.

For $b=0$ at fixed positive core, the mean squared chord at arclength separation $v$ is at most $4R^2\sin^2(v/2R)$. Expand $x(s)$ in Fourier modes, use $\langle|x'|^2\rangle=1$ and $|\sin(mx)|\le |m\sin x|$. Convexity and monotone decrease of $(z+d^2R^2)^{-1/2}$ then give the same direction of inequality against the circle. At intermediate $b$, split into weights $1-b^2,b^2$. Compare shapes **after subtracting the same-length circle** before taking the thin limit. The individual scalar self energies diverge. This argument does not establish the finite-core balanced inequality globally.

## Local spectrum of the static energy

Take $x/R=(1-m^2\epsilon^2/4)e_r+\epsilon\cos(m\theta)n$ with $n=e_z$ or $e_r$. The common shrinkage fixes length to second order. Write $\Delta E_g=-\pi G\lambda_E^2 R\,C_m\epsilon^2+o(\epsilon^2)$ and $H_m=\sum_{j=1}^m(2j-1)^{-1}$. At fixed integer $m$ as $d\to0$ the result is

$$
C_z=(1-b^2)[(m^2-1/4)H_m-3m^2/4]+b^2[(2m^2-1)H_m-m^2],
\quad C_r=C_z-(1-b^2)(H_m-1)/2.
$$

For a derivation expand the distance and both tangent factors to second order, averaging first over the common rotation angle. [The finite-core integrand](rings.py) is in the function **second**. To evaluate the limit let $h=\sin(t/2)$, $F=\cos(mt)$ for angular separation $0<t<2\pi$. In the vertical case the two endpoint integrands are $(F-1+2m^2 h^2)/(16h^3)$ at zero current and $[(2m^2-1)(1-F)-2m^2 h^2]/(8h)$ at balance. Integrate using $\int(1-F)/h=8H_m$ by differencing consecutive $m$, $\int h=4$ and $h^{-3}=2(1/h)''+1/(2h)$. With $f=F-1$ integration by parts gives the boundary contribution $2[f(1/h)'-f'/h]_0^{2\pi}=-12m^2$ before division by 16.

For the in-plane difference the zero-current outer integrand is $(F-1)/(16h)$. There is also a boundary layer near coincidence. With $D_0=t^2+d^2$ the extra integral over the line is $\int [-d^2/(4D_0)+3d^4/(4D_0^2)]dt/\sqrt{D_0}=1/2$. Dropping it would give a false nonzero translation cost. At balance the difference integrates to zero using $m\cos(t/2)\sin(mt)/2+h[(4m^2+1)F-1]/8$. These limits need small $md$.

|Mode|Vertical, b=0|In plane, b=0|Both, balanced|
|---|---:|---:|---:|
|1|0|0|0|
|2|2|11/6|16/3|
|3|20/3|6.4|256/15|
|4|14.4|14.06190|35.96190|

At $m=2,b=.8,d=.05$ the two coefficients are 4.112509 and 4.054823. Against the reduced quadrature, [direct two-angle integration](rings.log) rescales each whole curve to exact sampled length and takes Richardson differences at .002 and .004 with 32 phases and 512 or 1024 separations. All 24 comparisons per resolution pass absolute error .00002. The first-mode null and the convergence down to $d=.0001$ are separate checks. This is numerical evaluation of a static functional.

## Does a loop actually buckle?

For $b=0$ the leading slow vertical kinetic energy is $\pi\lambda_E R^3\dot\epsilon^2/2$. Without extra rigidity $\omega^2R^2=-2G\lambda_E C_z$. The $m=2$ growth rate in this quasistatic truncation is $2\sqrt{G\lambda_E}/R$. For nonzero circulation the unperturbed momentum flow gives a gyroscopic term. The indicative slow-mode equation $(\omega R)^2+bm\omega R+2G\lambda_E C_z=0$ permits real roots when $b^2m^2>8G\lambda_E C_z$. Fast branches require retardation and perturbed stresses. At fixed labels the static angular momentum is proportional to signed projected area. For $m\ge2$ its fractional change is $-m^2\epsilon^2/2$ vertically and $-(m^2-1)\epsilon^2/2$ in plane. At nonzero current this requires a compensating angular momentum reservoir or additional motion. The bound alone proves no dynamical instability there.

**Counterexample to universal shape selection.** With $s$ arclength, curvature $\kappa$ and fixed scale $R_0$, add a positive energy

$$
\xi G\lambda_E^2 R_0^4\oint |x'''+\kappa^2 x'|^2 ds.
$$

It vanishes on every circle, even after changing its radius. At $R=R_0$ the linear normal variation contains $f'''+f'$ in angle variables for either polarization, $f=\cos m\theta$. The added coefficient in the energy is $+\xi m^2(m^2-1)^2$ in the same units. At $\xi=1/6$ this adds 6 at $m=2$, reversing both thin-limit signs. A finite-core theory must determine this independent coefficient. [Lab comparisons](lab.md) isolate the current kernel from such wavelength dependence.
