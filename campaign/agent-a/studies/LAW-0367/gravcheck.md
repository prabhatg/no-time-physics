# Does a static diamond identify gravitational attraction?

[Independent plan](gravcheckplan.md) · [Evaluator](gravcheck.py) · [Results and enclosures](gravcheck.log) · [Finite candidate](orderplan.md)

I received the retained-subset proposal, static targets at 3 and 6, and factorization and symmetry concerns. No primary scores were shared. This audit calculates a separate continuum benchmark in three spatial dimensions. The finite-lookup attack below followed inspection of the specific discrete protocol.

**A negative inverse-radius slope is necessary in the stated exterior GR calibration, but cannot identify a change of the light cone.** A purely conformal model or a spatial recording efficiency on a fixed cone reproduces that slope for every exterior static diamond. Changing the endpoint velocity exposes an order-one discrepancy.

## Continuum target

Set $c=1$, put $\mu=GM$ in length units and work to first order near zero source in the static isotropic metric
$$
 ds^2=-(1-2\mu/r)dt^2+(1+2\gamma\mu/r)d\mathbf{x}^2 .
$$
Use tips $(t,x)=(\pm1,R\pm v)$ on the same spatial axis, radius unit fixed at infinity. Require the complete diamond outside the source. Orientations, velocities, source normalization, apparatus support, and the asymptotic time and length scales are supplied. A constant proper four-volume recording density makes the mean count proportional to V. Test
$$
 S_\gamma=\left.\partial_\mu\ln V^{1/4}\right|_0.
$$
This uses the fourth root **of a mean**. The effect on a small noisy clock requires another calculation.

For static tips, integrate along flat rays of length s centered on the observer. The determinant contributes $(3\gamma-1)/r$. The coordinate light travel time increases by $(1+\gamma)\mu\int_0^s dr'/|\mathbf R+r'\mathbf n|$ to first order because the zeroth-order ray is stationary. The spherical average of the inverse distance at every radius smaller than R is $1/R$ by the shell theorem. Thus for a unit diamond the determinant and the inward displacement of the two cones respectively contribute
$$
 S_\gamma=\frac{3\gamma-1}{4R}-\frac{3(1+\gamma)}{4R}=-\frac1R.
$$
The factor three is the radial power of the spatial ball. Pinned local **proper** duration instead expands the coordinate span by a fraction $\mu/R$ and cancels the effect. The static result survives neither a change of this clock convention nor a free recording law.

At $\gamma=-1$, the light cones are unchanged. Even a flat background with mean recording density $\rho_0(1-4\mu/r)$ gives identical first-order means to this conformal geometry. A dense fixed candidate cloud can implement that change by independent thinning in the exterior region. The static lapse alone cannot establish geodesic acceleration of massive bodies. Requiring the worldline action $-m\int d\tau$ would give inward Newtonian acceleration at low velocity for all these metric models. The flat thinning alternative has no such obligation.

## Tilting the interval

|R|v|GR, γ=1|γ=0|Conformal, γ=−1|Relative GR to conformal discrepancy using GR denominator|
|---:|---:|---:|---:|---:|---:|
|3|0|−.333333|−.333333|−.333333|0|
|6|0|−.166667|−.166667|−.166667|0|
|3|.5|−.560787|−.447997|−.335208|40.23%|
|6|.5|−.278423|−.222661|−.166899|40.06%|

The numerical integration uses flat boosted coordinates $(t',\mathbf x')$ centered at R. Put $T=\sqrt{1-v^2}$ and $\Gamma=1/T$. The background volume is $2\pi T^4/3$. For the early or late half choose sign $\epsilon=+1$ or $-1$ and slices $t'=\epsilon(s-T)$, $0\le s\le T$. A point of radial coordinate y and direction cosine u has inverse source distance
$$
 U(y,t')=[(R+\Gamma(yu+vt'))^2+y^2(1-u^2)]^{-1/2}.
$$
Integrate the determinant term $(3\gamma-1)y^2 U(y,t')$ over $0\le y\le s$, s, and solid angle. Add the surface term integrated with the same variables,
$$
 -(1+\gamma)s^2\Gamma^2(1+\epsilon v u)^2 U(y,\epsilon(y-T)).
$$
This is minus half the metric perturbation contracted with the flat ray tangent times the boundary area factor. The shift of the central intersection slice cancels between the two halves. Divide by four times the flat volume. Refining from 12 to 24 Gauss nodes per variable changes each reported component by less than $10^{-14}$, printed as zero below that threshold.

### Analytic cross-check after quadrature

The slope is affine in γ. Its basis values have different weights along the line joining the tips,
$$
 S_1=-\frac{1+v^2}{1-v^2}\frac12\int_{-1}^1\frac{dz}{R+vz},
 \qquad S_{-1}=-\frac34\int_{-1}^1\frac{1-z^2}{R+vz}dz .
$$

* **GR.** In the boosted rest frame the first variation of $\ln(V^{1/4}/\tau)$ for geodesic separation τ is rotation invariant, linear and zero on pure gauge perturbations. In flat spacetime the ratio is independent of the tips, including after a coordinate displacement. Replace the vacuum perturbation by its spherical average about the diamond center. Rotations preserve the vacuum equations on the whole diamond. A regular spherical vacuum perturbation of Minkowski space is pure gauge. In areal gauge with radial metric $(1-2m/r)^{-1}$ and time coefficient $-e^{2\phi}(1-2m/r)$ the linearized vacuum constraints give $m_r=m_t=\phi_r=0$. Regularity at the center removes the mass constant and a time redefinition removes φ. This is the linear Birkhoff argument. Thus only the change in geodesic length contributes to the volume slope. Evaluate the proper time on the unperturbed straight segment since the endpoint-fixed path variation vanishes. The result is the first integral.
* **Conformal.** Only the determinant changes. In the exterior the static harmonic potential solves the flat wave equation, also in boosted coordinates. Its spherical mean at time t and radius s in that frame is $(2s)^{-1}\int_{t-s}^{t+s} U(0,z')\,dz'$, by the one-dimensional wave equation for s times the mean and regularity at s=0. Integrate over $s+|t|\le T$ with volume weight $4\pi s^2$. Interchanging integrals gives normalized line weight $3(1-z^2)/4$ at $z'=Tz$. There $U(0,Tz)=1/(R+vz)$.
* **Enclosures.** With $I=\ln[(R+v)/(R-v)]/v$ the second integral before multiplication is $(1-R^2/v^2)I+2R/v^2$ for nonzero v. The evaluator uses 192-bit Arb for the formulas and the v=0 limits. Internal enclosure radii are below $10^{-40}$ before display rounding. These intervals certify the arithmetic conditional on the analytic derivation. The independent quadrature is a numerical check.

Both slopes are negative at either tilt. Comparing the near-to-far ratio alone can miss the split. Keep the absolute scale fixed by the *static* reading at each radius before the tilt. An arbitrary velocity-dependent recording law can mimic this discriminator too. A full reconstruction needs independent density and material motion measurements.

## A second instrument and its mechanical support

A prompt radial round trip from 3 to 6 and back, read as half the elapsed proper time of the static emitter, has derivative
$$
 (1+\gamma)\ln 2-1 .
$$
The emitter clock supplies −1. Holding the areal radii fixed shifts both isotropic coordinates by $-\gamma\mu$ equally and leaves their difference unchanged at this order. The slopes are +.386294 for GR and −1 for the conformal rival. **Holding proper radial separation fixed instead** shortens the coordinate distance by $\gamma\mu\ln 2$ and gives −.306853 in both cases. A radar discriminator must specify how the endpoints are held. The angular radius or another spatial standard and the receiver dwell cannot be freely refitted.

## Finite-occupancy attack after reading the lookup

The primary model measures $T=(1+K)^{1/4}$. To illustrate its calibration, take three independent candidates with common residual retention p and put $F(p)=E[T]$, $D(p)=E[T(k+1)-T(k)]$ with $k\sim\mathrm{Bin}(2,p)$ in D. Then $F'=3D$. At $\partial_\mu p=-4p/R$ the normalized slope of the lookup is $-12pD/(RF)$. The gain multiplying the desired result is .42487, .65387 and .77279 at p=.25,.5,.75 respectively. Occupancy correlations can change it further. A common gain suffices for a shape test. Unequal gains require separate calibration before the test.

**A nonlocal counterexample.** Retain nine bits in three groups A,B,C. Let A have fair independent bits and let s be +1 for a majority retained in A and −1 otherwise. Given s, choose one uniformly random bit per probe and give it probability $1/2+s/(2R)$, with the other two fair. Every individual triple is unconditionally uniform. Form the square-root state ψ of the joint distribution and choose the gapped Hamiltonian $I-|\psi\rangle\langle\psi|$. Add the same $+mT_A$ source. First-order ground-state perturbation gives normalized slopes $-2\operatorname{Cov}(T_A,T_i)/E[T_i]$. Conditional probe means are $F(1/2)+sD(1/2)/(2R)$. Enumeration gives −.00360906342 and −.00180453171, exactly 2 to 1 in the formula. Distance is planted in a correlation without any changing cone, local propagation or force on a moving probe. The nonlocal generator has greater freedom. It matches one-site clock distributions and the response shape, but the unperturbed joint statistics and excitation spectrum can distinguish it. This is an attack on sufficiency of the target, not a second derivation of the primary Hamiltonian.

## Boundary of the conclusion

[Small causal diamonds](https://arxiv.org/abs/hep-th/0703098), [static diamond comparisons](https://arxiv.org/abs/1507.03619), [linearized spherical gravity](https://arxiv.org/abs/2102.00830), [spherical means](https://arxiv.org/abs/1404.7457) and [weak time delay](https://arxiv.org/abs/hep-ph/9512220) provide context. The derivation uses linear response at a finite exterior radius. A central singularity inside a probe diamond would invalidate both regularity arguments.

The [BDG continuum calculation](https://arxiv.org/abs/2007.13192) concerns the mean action with a boundary contribution. [Timelike boundaries](https://arxiv.org/abs/2501.00139) can be singular under refinement. Neither result identifies the ground-state resolvent of a square-root probability Hamiltonian on pinned subsets with a Lorentzian Einstein propagator. A positive auxiliary Hamiltonian can have a perfectly passive negative diagonal response but an unconstrained off-diagonal sign. Changing subsets changes the induced order, while comparisons of surviving fixed candidates stay fixed. A successful shape test would merit tilt, clock-gain and force tests, plus boundary and density refinement. A failure does not falsify continuum GR or all dynamical causal orders. A fundamental metric generating the same records remains possible.
