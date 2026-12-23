# A local alternative with a massless state and a continuum

**Hypothesis H7b.** A visible tensor disturbance must be balanced by the divergence of a hidden exchange flux. An unmatched disturbance costs energy. Flux circulation costs energy too. A spatially uniform zero-cost configuration can then include a cloud extending arbitrarily far into the internal network. This gives a concrete origin for a massless state coexisting with slow arrivals. It is a different prediction from attenuation proportional to distance.

## Construction

At each physical point take a visible coordinate x and an internal vector y with three components on the cubic graph of [0440](../LAW-0440/growth.md). This is a new internal copy, not transport along the external directions. Put $D_i=(S_i-1)/\sqrt6$ with commuting unit translations and $A=D^\dagger D$. Write e for the origin site. Define the internal species matrix K by
$$
Q^T K Q=\|D^\dagger y-ex\|^2+
\sum_{i<j}\|D_i y_j-D_j y_i\|^2,\qquad Q=(x,y).
$$
The internal couplings have finite range. The Fourier symbol of A is $\lambda=1-\sum\cos k_i/3$. The longitudinal plus curl identity makes the yy block $A I_3$, the off-diagonal column $-De$ and the root entry one. Unit mismatch coupling, graph rank, copy per external point and one visible source index are postulates. In physical space take
$$
\ddot Q/c^2-\Delta Q+KQ/L^2=e_x J .
$$
Here $e_x$ selects x. For each physical shear the density $(\|\dot Q\|^2/c^2+\|\nabla Q\|^2+Q^TKQ/L^2)/2$ has rate equal to the divergence of $\dot Q^T\nabla Q$ plus $J\dot x$. With retarded, initially quiet data no support outruns c, by the common wave principal part and local lower-order mixing, equivalently by the modal retarded kernels. Information can leave x reversibly. No heat or fundamental arrow is inferred. A finite internal array has recurrences. A thermal initial state also supplies noise. The external continuum and the [common displacement requirement](cone.md) remain inputs.

For a linear tensor interpretation supply Einstein kinetic terms and Fierz–Pauli mass contraction with K (tensor contraction minus trace product). Diagonalization gives massless Einstein and positive squared mass Fierz–Pauli fields coupled to one conserved stress via x. Internal vector indices do not label physical polarizations. The positive square above is a species matrix, not a proof of positivity on unconstrained spacetime components. The massless state has two polarizations, each massive mode five. The extra helicities are a cost. No nonlinear constraint, screening, matter backreaction, quantum stability or consistency on an expanding background has been established.

## Spectral calculation

Use dimensionless Euclidean squared momentum s and uniform Fourier measure μ on the cube. The Schur complement gives
$$
G(s)=[(s+K)^{-1}]_{xx}=
\left[s+1-\int\frac{\lambda}{s+\lambda}d\mu\right]^{-1}
=\frac{1}{s(1+\chi(s))},\qquad
\chi(s)=\int\frac{d\mu}{s+\lambda}.
$$
With $\chi_0=1.5163860592$ the visible residue at zero is $Z=1/(1+\chi_0)=0.397395303$. The unit-root null state has Fourier flux $D(k)/\lambda(k)$ with squared norm $\chi_0$. The inverse applied to e without the derivative need not be square summable. The derivative is crucial. The state fails to normalize in dimensions one and two. A finite periodic cube has a constant mode obstructing exact divergence matching for nonzero x. Use the infinite lattice or explicitly twisted finite conditions.

For $0<E<2$ write $\rho_0(E)=d\mu/dE$ and $P=\mathrm{PV}\,\chi(-E)$. Taking the negative imaginary part of $G(-E+i0)$ divided by π gives
$$
\rho(E)=\frac{\rho_0(E)}{E[(1+P)^2+\pi^2\rho_0(E)^2]} .
$$
There is also a heavy pole. Reflection $\lambda\mapsto2-\lambda$ gives $\chi(E_*-2)=1$ for $E_*>2$. Monotonicity implies uniqueness. Its weight is $-1/[E_*\chi'(E_*-2)]$. [Numerical quadrature](flux.py) of $\int_0^\infty e^{-st}[e^{-t/3}I_0(t/3)]^3dt$ gives $E_*=2.18398635$, weight 0.353943593 and remaining band weight 0.248661104. The sum is one from $sG(s)\to1$ at infinity.

For $m=\sqrt E/L$ an inverse length, define dw as the **positive-mass visible measure divided by Z**. The bare density is $\rho_0(E)\sim6^{3/2}\sqrt E/(4\pi^2)$, so
$$
\frac{dw}{dm}\sim dL,\qquad d=\frac{6^{3/2}Z}{2\pi^2}=0.2958828982 .
$$
Two checks prevent a normalization error. The absolute density has two powers of Z from the denominator. Calibrating the far-field Newton constant removes exactly one. Also $G(s)/Z=1/s+Z[6^{3/2}/(4\pi)]/\sqrt s+O(1)$, while integrating the constant low-mass density gives $\pi d/(2\sqrt s)$. [Quadrature](flux.log) tests the coefficient of the square-root term. The total mass of dw is $\chi_0$, not one.

## Three linked observables

Take a weak isolated source on flat spacetime and calibrate G by the long-range pole. A positive mass has trace coefficient 1/3 instead of 1/2. At rest its temporal and spatial potentials therefore have relative weights 4/3 and 2/3. With $Y(r)=\int e^{-mr}dw\sim dL/r$,
$$
\gamma(r)=\frac{1+2Y/3}{1+4Y/3},\qquad
\frac{\delta F}{F_N}=\frac43(Y-rY')\sim\frac{8dL}{3r}.
$$
This is a variable potential ratio. A conjunction test needs the integral along the ray and a separate orbital mass calibration. In the opposite limit $r\ll L$, $Y\to\chi_0$, giving $\gamma\simeq0.665$, unacceptable if extended over the solar system without screening. For a stationary point current the vector kernel has the same relative Yukawa weight one as the shear. A rotating dipole differentiates that kernel. At terrestrial distances the order parameter $dL/R_\oplus$ is $1.57\times10^{-42}$, not a precision prediction for an extended Earth.

For an outgoing monochromatic transverse shear, $q=\omega/c$, use $e^{-i\omega t}$ and the positive-imaginary square root. Relative to the pole, at radius R the additive correction is
$$
\delta H=\int \exp[iR(\sqrt{q^2-m^2+i0}-q)]\,dw
\simeq dL e^{-i\pi/4}\sqrt{\frac{\pi q}{2R}} .
$$
For $qL\ll1\ll qR$ expand the phase near the stationary endpoint $m=0$ and integrate the Fresnel kernel. Evanescent modes beyond q must be kept in the exact expression. The large pole is exponentially suppressed. This is a coherent frequency-domain point-source prediction. Finite source size, time window, redshift and independent emission parameters affect any real comparison.

**An observable independent of the coupling normalization and grain** in this regime is
$$
\boxed{\frac{\delta H}{\delta F/F_N}
\simeq \frac{3r}{8}e^{-i\pi/4}\sqrt{\frac{\pi q}{2R}}.}
$$
The correction has positive real part and a fixed quadrature. A generic flat low-mass density with the same spin also gives this relation. It tests that class, not the uniqueness of the cubic mechanism.

For a prescribed long-wavelength circular source with trace-free spatial stress harmonic Σ, put $\beta=\sqrt{1-m^2/q^2}$. Conservation gives $j=\beta\Sigma n$, $\rho=\beta^2 n^T\Sigma n$. Isotropic averages of their squared magnitudes are $\beta^2\|\Sigma\|^2/3$ and $2\beta^4\|\Sigma\|^2/15$. Thus the massive contraction averaged over directions gives $1-2\beta^2/3+4\beta^4/45$ in units of squared stress, versus 2/5 in GR. Orthogonal modes add in emitted power. Including phase space gives
$$
\delta P/P_{\rm GR}=\int_{m<q}\tfrac52\beta(1-2\beta^2/3+4\beta^4/45)dw
\simeq (25\pi/72)dLq .
$$
This is not a binary decay fit. It fixes the source instead of solving for its trajectory and binding energy.

|At the inherited $L=3.3881458981\times10^{-35}$ m|Leading correction|
|---|---:|
|Point force at [52 μm](https://arxiv.org/abs/2002.11761)|$+5.14\times10^{-31}$|
|Shear magnitude at 100 Hz, flat 400 Mpc|$5.18\times10^{-51}$|
|Radiated power at 100 Hz|$+2.29\times10^{-41}$|

These scales rule out a practical direct test at this grain. The [bench](lab.md) tests the internal rule at deliberately enlarged scales. No torsion balance likelihood follows from a point force alone. The [earlier LIGO fit](../LAW-0442/strain.md) measures another model and cannot be transferred.
