# Independent scattering audit

I received the square Hamiltonian and one-channel lead assumptions. I reconstructed reflection without the main code. The exact finite-band construction below is exploratory.

## Why the port cannot determine an event order

Use $x=E/J$ relative to the port center. The bare return Green function at cursor 00 is scalar on the shared carrier. In commuting sectors the four simultaneous hopping signs have energies $2,0,0,-2$ with equal port weights. In the anticommuting sector the squared Hamiltonian is $2I$ in units of $J^2$, and the port diagonal vanishes for odd powers. The reciprocal Green functions are therefore

$$a=x(x^2-4)/(x^2-2),\qquad b=(x^2-2)/x.$$

For a load $S=u-iv$, $v>0$, the reflection relative to the bare lead is $r(D)=(D-S^*)/(D-S)$ for either $D=a,b$. This follows by dressing the port resolvent to $1/(D-S)$ and multiplying it by $-2iv$ before adding 1. The common port phase does not matter. No outgoing channel flips the carrier. Dark bound states require a scattering input free of initial internal excitation. Use limits at isolated singularities. The $x=0$ limit gives $-1,+1$ for the wide-band lead. The probes acquire a controlled sign up to global phase.

A rival matches this **entire** one-port spectrum. Use a scalar three-site tail with the first hopping $\sqrt2$, and the second $\sqrt2$ unless both controls are one, in which case it is zero. Eliminating the two extra sites gives $a$ or $b$ directly. This rival pays for a joint access to the probe bits and has no two independent visits. It would be disallowed by verified locality. Independently vary the two original edges or monitor an interior branch to test the static fitted rival. Reflection alone cannot verify the order.

## Beyond the broad-band approximation

The error amplitude is

$$\epsilon=|r(a)+r(b)|/2=\frac{|ab-u(a+b)+|S|^2|}{|a-S||b-S|}.$$

With $S=-2i$ this scales as $|x|^3/4$. A semi-infinite chain with hopping $t$ and contact $w$, in units of $J$, has load $S=w^2(x-i\sqrt{4t^2-x^2})/(2t^2)$ inside its band. Choosing $t^2=15/2$ and $w^2=5$ makes the signed numerator $x^4/[3(x^2-2)]$. The error becomes fifth order. A finite bandwidth need not impose even this error.

**An exact passive match.** Set $u=x/2$. Then $(a-u)(b-u)=(x^2-6)(x^2-4)/[4(x^2-2)]$. Choose the analytic load

$$S(z)=\tfrac12\left[z-\frac{f_6(z)f_4(z)}{f_2(z)}\right],\qquad f_c(z)=\sqrt{z-\sqrt c}\sqrt{z+\sqrt c}$$

using principal factors in the upper half plane. On $0<x^2<2$ and $4<x^2<6$ the quotient is positive imaginary on both energy signs. Hence $(a-u)(b-u)+v^2=0$ and $r(a)=-r(b)$ everywhere inside these bands by continuity. Elsewhere the boundary value is real except at band edges. The function decays as $2/z$, with integrable inverse square root singularities at $\pm\sqrt2$. Closing a contour around the cuts therefore gives

$$S(z)=\int \frac{\rho(x)}{z-x}\,dx,\qquad
\rho(x)=\frac1{2\pi}\sqrt{\left|\frac{(x^2-6)(x^2-4)}{x^2-2}\right|}$$

on the stated bands, zero elsewhere. This constructs a passive single continuum of modes with coupling amplitude $\sqrt\rho$ and total squared coupling 2. Orthogonalizing the energy polynomials in this measure would give an equivalent one-ended chain. A frequency offset may lift the full band to positive physical frequencies. This construction assumes an engineered infinite reservoir. It does not establish robustness to loss or finite truncation.

Consequently any incident scattering packet supported inside the bands disentangles from the probes on exit. The waveform acquires a common spectral phase, so literal return of the travelling packet is a stronger requirement. Exact band limitation also precludes exact finite launch duration. A detector can herald eventual exit, but no finite deadline is proved. The lead supplies a channel and the incident state supplies a direction. The stationary solution sums histories and does not identify a unique four-event sequence.

[Independent check](mathcheck.py) solves the full eight-dimensional open system at 512 frequencies, tests all eight logical and carrier basis preparations and verifies the positive measure by direct quadrature. All energies are dimensionless. No experimental data enter this audit.
