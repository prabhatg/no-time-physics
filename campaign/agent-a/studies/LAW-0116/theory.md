# From local stress to motion and radiation

## What is assumed

Use inertial time, Euclidean spatial labels on a Minkowski background, signature −+++, and the [LAW-0114 linear response](../LAW-0114/theory.md). In c=G=1 units the arm length fixes the unit of time and mass. The specified action scale has units of length squared. Numerical values are conditional examples. The static Newtonian interaction fixes G and the normalization of the propagator. No measured material or SI mapping is asserted. Work to linear order in displacement for stress and amplitude, quadratic order for energy and the influence action. Keep only the leading field kernel. Treat translational and rotational invariance of the vacuum, reciprocity, locality of contact terms, the retarded boundary condition and one massless pole as premises.

For a symmetric spatial polarization Q, use upper components

$$
T^{00}=\partial_i\partial_j Q_{ij},\quad
T^{0i}=-\partial_j\dot Q_{ij},\quad T^{ij}=\ddot Q_{ij}.
$$

Both divergences vanish by commuting derivatives, even during preparation. Integration by parts in $\int h_{\mu\nu}T^{\mu\nu}/2$ gives $-\int Q_{ij}R_{0i0j}$ with $R_{0i0j}=(h_{0j,0i}+h_{0i,0j}-h_{00,ij}-h_{ij,00})/2$. Pure gauge perturbations drop out. This is a proposed linear constitutive family. Many conserved stresses lie outside the two profiles below.

The material Lagrangian is a free hub plus two masses with spring energies $m_\pm\Omega^2(x_\pm-X)^2/2$ and internal generalized forces. The displacements along the positive axis are measured from ±1 and 0. Set $m_\pm=m(1\pm\epsilon)$ and $M=1.6m$. The two zero-center-of-mass vectors are

$$
E=(1-\epsilon,-1-\epsilon,0),\qquad H=(1,1,-2m/M).
$$

The mass and spring forms in these coordinates are diagonal. The masses are $2m(1-\epsilon^2),4.5m$, and the squared frequencies are .16 and .36. For each tip add $m_\pm x_\pm\int_0^{\pm 1}\delta^3(\mathbf r-s\hat x)\,ds$ to $Q_{xx}$. Two spatial derivatives give the displaced tip densities and the displaced hub because $\sum m_\pm x_\pm=-MX$. The spatial stress includes the signed link reactions needed for the total acceleration. This eliminates a nonconserved tip-only drive. Quadratic internal energy, static binding and a separate relativistic stress for the controller have yet to be derived. These constrained links need synchronized forcing for short pulses.

Smooth with six normalized spherical surfaces of radius $a=.06$, giving $S(k)=\operatorname{sinc}^6(ak)$ with $\operatorname{sinc}(x)=\sin(x)/x$. After division by m the two profiles before smoothing are, for $u=k_x$,

$$
U=2(1-\epsilon^2)\operatorname{sinc}u,\qquad
V=2\epsilon\operatorname{sinc}u-iu\operatorname{sinc}^2(u/2).
$$

The uniform line and the shells are physical inputs in this model. Changing them changes ultraviolet moments and the relation of bare parameters to measured ones.

## The proposed generating rule

Let $Q_-$ denote the difference and $Q_+$ the half sum of two histories. Integrating a Gaussian field with outgoing response produces the effective action

$$
S_m[1]-S_m[2]+\int Q_-\Sigma_R Q_+ +\frac{i}{2\hbar}\int Q_- N_F Q_- .
$$

The integrals denote bilinear convolutions. With modal coordinates in place of Q, $\Sigma_R$ includes both profile factors. Variation with respect to the difference at zero difference gives a force $+\Sigma_R Q$. The quantum noise assumption is stated [separately](quantum.md). For context see [Galley and Tiglio on causal effective actions](https://arxiv.org/abs/0903.1122). The specific profiles, subtractions and tests here are our model choices.

Use $e^{-i\omega t}$, $d=k^2$, $z=(\omega+i0)^2$. Integrate $4\pi G/(d-z)$ against the residue $2(1-q)T:U+(2q-1)\operatorname{tr}T\operatorname{tr}U$ over $d^3k/(2\pi)^3$. Here U in the contraction denotes a second stress. For parallel xx profiles the two contractions both give $(k_x^2-z)^2$ times the profile product. Even exact parallel data cannot select q. In the following divide $\Sigma_R$ by $Gm^2$ to obtain R. Define C as the angular mean of the profile Gram matrix times $S^2(1-\mu^2)^2$ with $\mu=k_x/k$, including the translation phase for separated devices. Then for positive frequency

$$
\operatorname{Im}R=\omega^5 C(\omega),\qquad
P=\frac{Gm^2\omega^6}{2}X^\dagger C X .
$$

Here X is the vector of modal phasors. Replacing C by its first angular moment gives the outward momentum per time. The material receives the opposite mean impulse at the next order. A phase reversal of H in quadrature with E reverses that impulse at unchanged power. Linear center-of-mass conservation in the release solver excludes the accumulated quadratic kick. A steady compensating support would have to absorb it.

## Two different inverse problems

For any numerator $P(z)=Az^2+Bz+C_0$,

$$
\frac{P(z)}{d-z}=\frac{P(d)}{d-z}-A(d+z)-B .
$$

For fixed compact profiles and a numerator local in spatial derivatives, the last two terms transform into overlap integrals of the profiles and their derivatives. They vanish for disjoint supports. At one device they are invisible to the on-shell residue. If the complete profiles and bare action are given they are calculable. With only radiation and local matter data absorb the constant and slope into the measured spring and mass matrices. The exact remainder within this class follows from $d^3=(d^2+zd)(d-z)+z^2d$,

$$
R(z)-R(0)-zR'(0)=\frac{2z^2}{\pi}\int_0^\infty\frac{k^2 C(k)}{k^2-z}\,dk .
$$

For example at ε=.2 the raw EE constant and slope are about 266.798 and −18.3291. The .6 remainder is .845458 + .149914 i. A fixed nominal stress velocity port replaces $\omega^5$ by $\Omega^4\omega$ in the imaginary part. After exact agreement at .4 it underestimates damping at .6 by a factor 5.0625. This tests extending a single calibrated port off resonance. LAW-0115 varied stiffness for different sources.

For separated balanced E devices with $D>2+12a$ the signed spectrum is

$$
C_D=S^2\left\langle 4(1-\mu^2)^2\operatorname{sinc}^2(k\mu)\cos(kD\mu)\right\rangle .
$$

Measuring normalized in-phase and opposite-phase powers and dividing their difference by four obtains this cross term under the imposed orientations and equal amplitudes. Separate intensities cannot distinguish a flipped second coordinate. With no direct nonlocal force and no other propagating pole,

$$
R_D(z)=\frac{2}{\pi}\int_0^\infty\frac{k^6 C_D(k)}{k^2-z}\,dk .
$$

The static and inertial moments use $k^4$ and $k^2$ respectively. They are signed. Equivalently, a polynomial in frequency would have support at zero delay, inconsistent with a strictly positive signal front. The result needs a broadband signed spectrum, known profiles or control of unmeasured tails. It does not reconstruct a general force from two monochromatic powers.

For an independent spatial calculation, the normalized surface average of an outgoing Helmholtz solution away from a source is its central value times $\operatorname{sinc}(\omega a)$. This follows by solving the regular radial equation for the average about that point. Each average remains exterior. Apply $(\partial_D^2+\omega^2)^2$ to $e^{i\omega r}/r$ and convolve two uniform links. With $r=D+s$ this gives

$$
R_D=S(\omega)^2\int_{-2}^2(2-|s|)
  \frac{e^{i\omega r}(24-24i\omega r-8\omega^2r^2)}{r^5}\,ds .
$$

The slope integrates $4/r^3$ with the same weights, then subtracts $2a^2 R_D(0)$. In time the twelve factors of sinc are twelve normalized delays uniform on $[-a,a]$ about the geometric delay. The earliest response is bounded below by $D-2-12a$. This reasoning holds for the disjoint devices. Extending the exterior solution to coincident sources would drop contacts.

**Finite bandwidth.** For $k>K> .8$ the axial angular integral of $(1-\mu^2)^2$ with translation phase is $8j_2(kr)/(kr)^2$, by integrating the polynomial four times. Since $r\ge2$, the explicit sine and cosine formula for $j_2$ bounds $|C_D|$ by $4(1+3/(2K)+3/(2K)^2)a^{-12}k^{-15}$. The omitted cross response below .8 is at most

$$
\frac{8(1+3/(2K)+3/(2K)^2)}{10\pi a^{12}K^{10}(1-(.8/K)^2)} .
$$

This is $3.00\times10^{-11}$ at K=288. For each self remainder use the profile bound 2 per mode to get $8(.8)^4/(11\pi a^{12}K^{11}(1-(.8/K)^2))$, or $3.86\times10^{-14}$ rounded up. These are tail bounds alone. Angular and radial quadrature and cancellation also contribute.

## A bound on hidden mechanics

Realize the remainder by adding unit-mass oscillators with Lagrangian $(\dot y^2-k^2 y^2)/2+\dot X^T B_k\dot y$, where $B_k B_k^T=(2Gm^2/\pi)k^2 C(k)\,dk$. Eliminating y at rest gives $z^2 B_k B_k^T/(k^2-z)$. Add one nongravitational H oscillator at frequency Λ with squared mixing $Gm^2(.01)(\Lambda^2-.16)/.16^2$. For the same prescribed trajectories all outgoing gravitational powers stay fixed. The additional material resonances would appear in a full mechanical spectrum.

For a positive mixture normalized to .01 at .4, each constituent's ratio of responses at .6 and .4 is

$$
r(\Lambda)=\frac{81}{16}\frac{\Lambda^2-.16}{\Lambda^2-.36}.
$$

This strictly decreases above .6. For $\Lambda\ge1.2$ the mixture ratio lies in $(81/16,6]$ by positivity. The lower endpoint is approached at high frequency for the response class. With a fixed measured mass and the further requirement of a positive total kinetic matrix, arbitrarily high poles at fixed weight can violate the mass budget. The conservative interval remains valid but the limiting construction then requires refinement.

In fact let $u=\Lambda^2-.16$, and normalize weights by their share of .01. For the H kinetic Schur budget $B_H$ left after the continuum and E elimination, positivity requires $\langle u\rangle<B_H(.16)^2/(.01Gm^2)=U_*$, since the added squared velocities simply sum. For $U_*>1.28$, convexity of $u/(u-.20)$ strengthens the infimum to $(81/16)U_* /(U_*-.20)$, approached by one pole just below the budget. Equality at the upper endpoint uses a single 1.2 pole. This refinement is analytic and retrospective. The two released models are well within the budget. The solver witness $\Lambda^2=.4$ violates the gap and gives .30375 at .6. Positivity alone is inadequate.

Midpoint integration of the full mass matrix preserves the quadratic Hamiltonian algebraically. Solve the two-dimensional Schur complement after diagonal bath elimination. The energy contains mechanical, bath, hidden and mixed kinetic terms. The finite bath stores energy and can return it. Only the outgoing harmonic calculation and the final pulse energy at infinite propagation time measure radiation loss to infinity.

## Instrument transfer and correction

The pressure gauge has dynamic stiffness $10^{-4}(1-\omega^2/4)$. Its static interpretation overstates the force by 4.17% at .4 and 9.89% at .6. This is a separate ideal input monitor with stored energy charged in the table. Dynamical loading of a physical gauge is unresolved. For a tip and hub phasor x and X the reception-time round-trip delay perturbation is $2xe^{i\omega}-X(1+e^{2i\omega})$ in flat space. The clocks accumulate $\Delta E\int(\sqrt{1-v^2}-1)dt/\hbar$ relative to rest per cycle with the previous gaps and $\hbar=.0001$. Their ratio is enforced by this common law. Neither the radar leg nor these clocks include perturbed local geometry.

For shear, sum the xx and negative yy integrated stresses. Define $p=T_{bb}-T_{cc}$, $l=2T_{bc}$ and $s=T_{bb}+T_{cc}$ on the transverse plane. The power uses $(1-q)(|p|^2+|l|^2)+q|s|^2$. At range R the strain amplitudes are $2G((1-q)p,(1-q)l,qs)/R$ from the metric equation in LAW-0114. **Correction to LAW-0115** — its [optics table](../LAW-0115/optics.csv) and stress-to-strain formula omit a factor of two. Double the plus, cross, common and both arm columns when using those amplitudes. The underlying integrated stress is half the second derivative of the mass moment. The power expression uses that stress directly and needs no change. Here the z-axis shear gives $\delta(I_{xx}-I_{yy})=8mA$, hence $h_+=-8GmA\omega^2 S(\omega)(1-q)/R$. Integrating the plane wave over the two light legs multiplies the differential fraction by $e^{i\omega L}\operatorname{sinc}(\omega L)$ for L=.3. This is an ideal far-zone transfer, with no instrument noise or curved-background path calculation.
