# One local exchange and its three readings

**Postulate H10.** At every vertex of a cubic graph put six real amplitudes on a cycle. The mean $u$ at that vertex is the one collective mode to which all other port motions react. Write $N=e^u$ and $q_a=u+y_a$, $\langle y\rangle_a=0$. In dimensionless parameter $s$, with one count per undirected edge, take

$$
S/\hbar=\frac C2\int ds\sum_i
\left\langle N_i^{-4}\dot q_{ia}^2
-\sum_{j=1}^3(q_{i+\hat j,a}-q_{ia})^2
-N_i^{-2}(q_{i,a+1}-q_{ia})^2\right\rangle_a .
$$

The cycle wraps. The infinite external graph has $u\to0$ at spatial infinity for isolated sources. Separate homogeneous simulations have periodic boundaries. The generator uses a common continuous evolution parameter and a preferred slicing. It assumes three external directions, six equivalent ports, nearest-neighbor exchange, positive kinetic inertia, specific exponents, ordinary quantization and $C=1$. Powers are motivated below. The mean and internal modes are degrees of freedom of one field. They cannot be varied as independent response functions after the rule is fixed.

## Mass, phase and attenuation

Internal diagonalization gives $m_j=2|\sin(\pi j/6)|$ and linearization about constant $u$ gives

$$
\omega_j^2=N^4\sum_i4\sin^2(p_i/2)+N^2m_j^2.
$$

Here $m_j$ is a dimensionless gap at infinity. The distinct positive values are $1,\sqrt3,2$. Quantizing a harmonic excitation gives rest energy $\hbar m_j/\tau_0$ at infinity, with $s=t/\tau_0$. Dispersion curvature gives the same inertial mass $M_j=\hbar m_j/(c^2\tau_0)$ at small momentum with $c=\ell/\tau_0$ for cell spacing $\ell$. The zero mode has no gap. This spectrum is a tree-level construction of scalar particles. Their stability, spin, lifetime, observed flavor spectrum and interaction renormalization are open. The model does not contain electrons.

* **Time.** Local beats of a stationary weak mode count $\int N m_j\,ds/(2\pi)$ cycles in the adiabatic limit. The ratio of two such counts is independent of a uniform $u$. A preparation, phase origin, cycle counter and a way to detect missing cycles are required. A monotone unwrapped clock phase can replace the parameter locally. The Hamiltonian already has evolution, and an individual oscillation does not select a thermodynamic arrow.
* **Distance.** The spatial response to a static port force needs no arrival clock. Project on zero transverse momentum by driving a whole plane. The decaying solution has inverse length $\kappa_j=2\operatorname{asinh}(m_j/2N)$ in hops. Measure neighboring amplitudes after transients to get $\kappa_j$ by a log ratio. The continuum approximation $L_j=N/m_j$ agrees with the coordinate speed $N^2$ divided by the gap. The exact discrete ruler fails the [1% test](gate.md) in **all nine** cases, by 2.55% to 19.32% relative to that approximation. Even at the reference point the first mode misses by 3.90%. An absolute length still requires calibration.
* **Geometry.** Keeping only small external gradients gives the minimally coupled massive scalar action in $ds_{\rm eff}^2=-N^2ds^2+N^{-2}d\mathbf x^2$, signature $(-+++)$, in graph units. The coordinate speed and local gap together select this representative. A cone alone leaves its conformal factor open. At fixed frequency the exact dispersion is also orientation dependent. At $N=1, |\mathbf p|=\pi/4$, mode one has angular frequencies 1.25928 and 1.26742 on axis and diagonal.

A competing eight-cycle with positive first- and second-neighbor weights $(1+\sqrt2)/2,(2-\sqrt2)/4$ shares the first two gaps, mean-mode speed and background scaling. Its third gap is $\sqrt{3+\sqrt2}=2.101003$. This comparison hides port count and degeneracies from the reader. For a **known** cycle size $n$, the squared second-to-first gap ratio is a weighted average of $4\cos^2(\pi j/n)$ with weights proportional to $w_j\sin^2(\pi j/n)$. Saturation of the maximum forces nearest edges up to reversal and invisible self-loops. Unknown topology breaks the inference.

## Internal energy produces attraction

For the homogeneous mean and one normalized harmonic, at $C=1$ the Hamiltonian is

$$
H=\tfrac12[N^4(p^2+k^2)+N^{-2}m^2 y^2].
$$

The momentum of the mean obeys $\dot p=-2N^4(p^2+k^2)+N^{-2}m^2 y^2$. At fixed oscillator action and slow mean, the virial average of the internal contribution is $-E_y$. The same energy that sets the clock therefore sources the mean. With the external Laplacian restored the static weak equation is $\Delta u=E\delta^3(\mathbf x)/J$ for a stationary packet, $J=C\hbar/\tau_0$. Thus $u=-E/(4\pi Jr)$ for $r\gg1$ and a second slow packet has force $-E_2\nabla u$. The sign reverses the gradient. The time-independent Hamiltonian conserves the combined energy. The [trajectory](motion.csv) shows actual reversible backreaction in a homogeneous patch. Starting with $y=.1,u=p=k=0$, the mean reaches −.45659 at $s=20$ while total energy stays .005. This patch illustrates feedback, not an isolated static source.

Restoring units with $u=U/c^2$ gives

$$
G_N=\frac{c^4\ell}{4\pi J},\qquad
\ell=\sqrt{4\pi C}\,\ell_P,\qquad
\frac{G_N M_j^2}{\hbar c}=\frac{m_j^2}{4\pi C}.
$$

At unit action per cell the first mode is .2821 Planck masses and $\ell=5.73\times10^{-35}$ m using the [Planck length](https://physics.nist.gov/cgi-bin/cuu/Value?plkl). This is a conditional tree-level calibration, with no explanation for the tiny masses of familiar particles. A quantum correction of order one would matter. The old [1.14 µm bound](../LAW-0445/fall.md) assumed a particular $1/r^2$ potential correction. The cubic Laplacian has leading anisotropic relative corrections of order $(\ell/r)^2$ from the quartic momentum term. There is no identification of the two scales.

## What really selects the exponents?

Try arbitrary positive Hamiltonian prefactor $F(u)$ for momentum squared and internal stiffness $G(u)$, normalized at zero. Write $w=\sqrt{FG}=e^A$, $\mu=\sqrt G$, $k=A'$, $k(0)=1$. Gap, inverse continuum length and propagation speed in reference units scale as $w,\mu,w/\mu$. The source per energy is $k$. The ratio of pair binding energy to rest energy at fixed large separation in local Compton units scales as $w\mu k^2$. Requiring invariance gives

$$
\mu=e^{-A}/k^2,\quad F=e^{4A}k^4,\quad G=e^{-2A}/k^4 .
$$

Force calibration alone leaves the function $A$ free. Fixing the strain energy for a **measured** redshift adds only the reciprocal condition, since $\delta u=\delta\ln w/k$. The rival $A=u+u^3/3$ matches both the linear optical and quadratic lapse calibration at zero.

**Independent measurement.** Use three stationary externally held weak sources, energies $E_i$ at fixed background, and static kernels $K_{ij}=1/(4\pi J r_{ij})$ in matching units. Subtract isolated self energies and calibrate supports. A source has derivatives $q_i=E_i k$, $c_i=E_i(k^2+k')$. Expand its energy in the potential generated by the others. Stationarity removes the variation of the leading solution from the next energy coefficient. The two-source and connected three-source terms are

$$
U_{ij}=-K_{ij}q_i q_j,\quad
U_{123}=\sum_{\rm cyclic} c_i K_{ij}q_j K_{il}q_l,\quad
\mathcal R=\frac{U_{123}}{\sum_{\rm cyclic} U_{ij}U_{il}/E_i}
=1+\frac{k'}{k^2}.
$$

Use inclusion-exclusion on all eight source subsets. The [stationary solver](exchange.py) uses the regular perturbative branch after self subtraction. It does not minimize an unconstrained quadratic form with zero diagonal. At $u=.2,-.2$ the predicted ratios are 1 and 1 for H10 and 1.36982 and .63018 for the rival. The smallest source gives .99242, .99491, 1.35012 and .62614, respectively. The chosen kernels correspond to collinear separations 1, 2 and 3 in common units. All four meet the .05 test.

If $\mathcal R$ is background independent and the weak optical curvature parameter $\gamma=-d\ln\mu/dA=1+2k'/k^2$ equals one at zero, then $\mathcal R=1$ everywhere on a connected regular branch. This forces $k=1$, hence the proposed exponents. The extra invariance is a falsifiable premise. An unconstrained local three-body interaction or stress from the supports could change the inference. At fixed scalar background a uniform shift $u=u_0+\delta$, $\mathbf x'=e^{-u_0}\mathbf x$, $s'=e^{u_0}s$ removes $u_0$ from the **whole continuum scalar action**. This protects continuum classical binding with rescaled boundaries. The lattice, quantum cutoff and [gauge coupling](clocks.md) do not inherit that result automatically.

[Predictions and convergence](exchange.log) · [Moving sources and tensor extension](gravity.md) · [Lab](lab.md)
