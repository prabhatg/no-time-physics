# Can the interaction that moves matter also carry light?

[Main results](README.md) · [Initial proposal](gate.md) · [Microscopic protocol](lattice-gate.md) · [Calculation](lattice.py) · [Convergence](lattice.log) · [Independent derivation](lattice-audit.md)

## A single bond exchange

Start with sites, incidence and N even flavors of auxiliary fermions. Impose $n_x=N/2$ and take

$$
 B_{xy}=\sum_a f^\dagger_{xa}f_{ya},\qquad
 H=-\frac{J}{N}\sum_{\langle xy\rangle}B^\dagger_{xy}B_{xy},\quad J>0 .
$$

Reversing an edge adds only an occupation difference, zero here. Each term swaps flavors with no net particle flow through the bond. It conserves every total site occupation and every global flavor count. Overlapping exchanges need not commute. One interaction thus permits the propagation of a change in flavor while the number constraint remains exact. Its time evolution already uses a Hamiltonian parameter. There is no independently specified Maxwell energy.

Decouple each bond in the imaginary-time path integral with $N|\chi|^2/J-\chi B^\dagger-\chi^*B$. Enforce the constraint with a temporal multiplier. A site rephasing changes the complex link phase by an endpoint difference. The measurable quantities include products around loops and gauge-invariant source-to-sink responses. The fixed-gauge hopping of an auxiliary fermion gives the candidate charged branch. A physical isolated charge would require a dressing or a compensating partner. Small transverse oscillations of the link phases are the candidate light. The photon would be **a mode of the exchanges throughout the medium**, with no fixed count of constituent particles per quantum. This is the reason it can evade [the brightness test](beam.md).

The mechanism must yield a stable background, a deconfined charge, two positive transverse modes and a nonzero physical pole residue. For a local quadratic response $N(K_E E^2-K_B B^2)/2$ with positive coefficients, Gauss' constraint removes the longitudinal oscillator and quantization gives two Bose modes. There is a pole in the transverse potential, and a corresponding pole with momentum factors in the flux response. Compact defects, Higgs order, strict projection or amplitude instabilities can invalidate this description. Gauge symmetry alone enforces neither deconfinement nor $K_E=K_B$.

## Calculate the two stiffnesses in the same units

Specialize to a cubic graph, lattice step one and hopping magnitude 1/2. Use oriented imaginary hoppings with signs $(-1)^{\sum_{j<i}x_j}$ on direction i. Each square has flux π. The sine terms anticommute in a folded cell because each later translation changes sign under each earlier translation. Thus the matter dispersion is $E^2=m^2+\sum_i\sin^2 k_i$ with low-momentum slope parameter one. This choice imposes the dimension and the π-flux pattern. There are extra low-energy modes. In the normalized determinant there are two four-component Dirac copies per site flavor. The band group speed has squared norm $\sum_i\sin^2 k_i\cos^2 k_i/E^2\le1$. A finite-range continuous Hamiltonian has locality bounds with tails. No strict universal causal front follows.

Here m is first an infrared regulator. A common staggered potential is constant after imposing the constraint. A physical gap of this form needs a modification, for example equal numbers of opposite staggered flavor masses. Their occupation shifts cancel and their squared spectra agree. This adds a mass source. The bare model has no such electron mass prediction.

Write $x,y,z$ for the squared sines and $R=m^2+x+y+z$. Brackets denote the uniform zone average per site and flavor. Probe a y link at wave number q along x. The current vertex is $\Gamma_y\cos k_y$. Subtract the static zero-momentum bubble, canceled by the diamagnetic term by periodic differentiation. With $G=-(i\omega+d\cdot\Gamma)/(\omega^2+R)$, $d=(\sin k_x,\sin k_y,\sin k_z,m)$ and normalized trace, the interband gap is $2\sqrt R$. Expansion in imaginary frequency gives

$$K_E=\left\langle\frac{(1-y)(R-y)}{8R^{5/2}}\right\rangle.$$

For the static probe, integrate the second momentum derivative by parts. The coefficient is $-1/2$ times the frequency integral and zone mean of $(1-x)(1-y)\mathrm{tr}[(G\Gamma_xG\Gamma_y)^2]$. The trace equals $8xy/(\omega^2+R)^4-1/(\omega^2+R)^2$. Integration with measure $d\omega/(2\pi)$ yields

$$K_B=\left\langle\frac{(1-x)(1-y)}{8R^{3/2}}(1-5xy/R^2)\right\rangle.$$

Charge conjugation exchanging opposite-mass partners suppresses mixing with the common radial mode to quadratic order. Reflection separates the transverse current from the temporal constraint. See [the independent finite-q test](audit.log) for a different derivation that avoids taking the integrand trace.

The integral of $\partial_{k_x}(\sin k_x\cos k_x\,y(1-y)R^{-5/2})$ vanishes for $m>0$. It replaces $5x(1-x)y/R$ by $(1-2x)y$ under weight $(1-y)R^{-5/2}$. Subtract and average over exchange of y and z. This gives the key sign,

$$
 D=K_E-K_B=\left\langle\frac{x[(2-y-z)(x+m^2)+(y-z)^2]}{16 R^{5/2}}\right\rangle>0 .
$$

The numerator is positive almost everywhere. If the transverse pole exists with $K_B>0$, its speed is strictly below the matter slope. A Lorentz-symmetric regulator would have erased this finite difference. The leading logarithms alone miss it. The differences near the eight sine nodes are integrable, while each coefficient individually grows as $\log(1/m)/(3\pi^2)$. Take the zero-probe limit before shrinking the gap. At zero gap the leading determinant instead has logarithmic momentum dependence, and the residue in the unit-charge normalization goes to zero. A common limiting slope obtained this way loses finite interaction strength.

## Adding charged species cannot dilute the difference arbitrarily

This extension was developed after the microscopic calculation. It makes the test independent of the particular Planck calibration. In the uniform zone, $\langle x\rangle=1/2$, $\langle x^2\rangle=3/8$, and the axes are independent. The mean numerator is $(1+m^2)/2$. Bounding the denominator from above gives

$$
 D \ge \frac{1+m^2}{32(3+m^2)^{5/2}}\ge \frac1{1024}\qquad (0<m\le1).
$$

Assume one complete unit-charge site flavor in this range and only additional contributions with nonnegative electric excess in the same matter units. More identical-stencil flavors of any mass and any real charges contribute $q_i^2 D_i\ge0$. A speed-matched positive kinetic term also preserves the floor. Write $E_*,B_*$ for the two total coefficients, $v=\sqrt{B_*/E_*}$ and $Z=\sqrt{E_* B_*}$. Rescaling time to photon units makes the Maxwell coefficient Z, so for minimal unit electric charge $\alpha^{-1}=4\pi Z$. Then

$$v(E_*-B_*)=Z(1-v^2).$$

Using the [low-energy charge calibration](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv), $Z\simeq10.905<11$. Hence $v<0.99996$ even with arbitrarily many positive spectators. The exact floor with this conservative bound is $1-v\ge4.47749\times10^{-5}$. At the electron/Planck ratio, a single flavor gives $1-v\gtrsim7.79\times10^{-4}$ after allowing such dilution. These are necessary conditions, independent of how the spectators are selected. They do not apply to arbitrary lattice actions, new magnetic contributions, fractionalized units with no unit-charge site flavor, a strongly renormalized matter cone or unrelated probes. Calibration to α uses the observed Coulomb sector under the stated identification. It is not a prediction of α.

## The state itself fails

Allow alternating bond magnitudes on each axis proportional to $(1\pm r)/\sqrt{1+r^2}$. Every pair has the same sum of squared magnitudes. The alternating term is proportional to $r\cos k_i$ in a matrix anticommuting with the original sine. With $S=x+y+z$ the gapless squared energy becomes $[S+r^2(3-S)]/(1+r^2)$. The mean is fixed. For $0<r\le1$ this contracts S toward its mean 3/2 and increases the mean square root by concavity. The occupied sea energy is minus half that mean, so **arbitrarily weak alternation lowers the total energy at unchanged auxiliary cost**. At $r=1$ disconnected cubes attain the flat-spectrum bound. For $r=0,.2,1$ the means are 1.193801, 1.199532 and 1.224745. A balanced gap does not reverse the ordering. Half filling is maintained. This is a variational failure even before any experimental identification.

The [independent one-axis attack](lattice-audit.md) keeps every link nonzero and also verifies the effect on 216 sites. Earlier large-N [dimer results](https://arxiv.org/pdf/1108.3862#page=9) anticipate this outcome. The speed calculation is a diagnostic for a constrained background or a stabilization that leaves its quadratic phase action unchanged. It is not the speed of a stable solution of the bare exchange.

## A constructive change with an extra prediction

A hard fixed modulus removes this amplitude direction, yet leaves the calculated speed gap. A different hypothesis is to sum over compact phases on **all four** directions of a symmetric Euclidean event lattice, with the same fixed hopping and staggered signs, no plaquette action. Integrating one phase on each link enforces balanced forward and backward factors in the fermion expansion. This is a single local interaction rule, related to strong-coupling lattice gauge theory. Signed axis permutations would force the six flux stiffnesses to be equal in an unbroken symmetric state, if a local two-derivative action and a Coulomb phase exist. The symmetry also equates the linear fermion slopes. It is a supplied symmetry.

In the free uniform background, continuation gives $\sinh^2 E=m^2+\sum_i\sin^2 k_i$. For massless matter in direction n the radial group speed is $1-(1+\sum_i n_i^4)|k|^2/2+O(|k|^4)$. The continuous-time background instead gives $1-\sum_i n_i^4 |k|^2/2+O(|k|^4)$. The extra isotropic curvature is a discriminator at the same calibrated pitch. At squared wave number .01 on an axis the leading difference is .005. A digital simulator could measure that curvature and measure the flux pole independently. It would test the implementation. Dynamical masses, doubling, reflection positivity, emergence of a temporal direction and deconfinement remain to be tested. Treat this as a proposed falsifiable repair, with no discovery claim.
