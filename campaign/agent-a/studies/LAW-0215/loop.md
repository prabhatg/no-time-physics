# A nonforward two-photon test and the reduced stability bound

[Forecast](loop-plan.md) · [Numerical loop](loop.py) · [Scores](loop.log) · [Arb supremum](sharp.log)

## Transverse line

Use the [same positive charge law](../LAW-0213/late.md) dν of total 1−η, with η=.01 supplied by the fundamental local Maxwell term −ηF²/4. Retain minimally coupled distinguishable scalar probes. Replace the induced inverse factor by

    h_n(Q)⁻¹ = η + ∫ t/(Q+t F(Q/a)) dν(t).

This is a model extension of the flat transverse action. The charged determinant and the event intensity have not been jointly derived. Endpoint phase covariance is [tested separately](gauge/README.md). With Q>0, F positive, h_n is positive, bounded by 1/η, tends to 1/η at infinity, and approaches 1 at zero. Unlike the old line, monotonicity is unnecessary. In fact it need not hold.

**Analytical extension with Arb constants.** The [parent reduction](../LAW-0214/packet/README.md) needs bounded singular integrals. Split the radial factor into its constant soft and hard limits joined by a smooth step and a residual. For fixed gapped charge rows the residual is O(Q(1+|log Q|)) near zero by the expansion of F, and O(1/Q) at infinity by positivity. On comparable momentum annuli the singular generator is bounded in magnitude by a constant times |p−q|⁻³ before this residual. Both radial integrals of the residual against dr/r converge, giving a uniform Schur bound. The monotone step uses the parent's odd-kernel proof. The high-support product convergence uses boundedness, convergence at fixed scaled transfer and odd cancellation, so the homogeneous maximum is unchanged. With the independent irreducible interaction set to zero, τ=b+(a²−b²)/2 is .863606322516 at .01, 1.18513350309 at .008 (rescale the induced normalization in this control). The latter is a runaway. [Recomputed](sharp.py) with critical fraction .00900820161012. This is an instantaneous singlet result. It places no bound on the additional loop below.

## Subthreshold scalar loop

**Analytical reduction, numerical integration.** Keep the mixed coefficient e_A²e_B²/(16π²) in the [regulated action](../LAW-0213/amplitude/README.md). Use propagator d(z)=h_n(z+.25)/(z+.25)−h_n(z+16)/(z+16) and compare h=1 and the 91-group continuum F=1. The external scalar mass is one in tower units. This is an artificial heavy probe. The subtraction is an auxiliary regulator. Sum boxes, crossed boxes, both scalar triangles and the double seagull. Vertex and external leg corrections have other charge monomials. No free cross-quartic is added at this finite regulator. No reduction to an instantaneous potential is used.

Let D be the positive transfer squared, s=u=2+D/2, with Euclidean transfer d⃗ of norm √D. Average external momenta are iA,iB orthogonal to d⃗ with A²=B²=1+D/4, A·B=h=0. Crossing sends B to −B. In an orientation take photons k±d⃗/2 and matter denominators D_A=k²+2iA·k−D/4 and D_B likewise. Set U=2iA+k, V=2iB+k. The first tensor is

    (U−d⃗/2)⊗(U+d⃗/2)/D_A − I.

The contact is half the seagull. Contraction of a photon into its vertex gives the adjacent inverse-propagator difference, since both external legs are on shell. The reversed ordering cancels the remaining longitudinal terms with the two contacts. The second line has the corresponding V tensor. Two simultaneous reversals are equivalent by loop reversal and the identical-photon factor leaves two orientations. Contraction gives

    [(U·V+D/4)²−(k·d⃗)²]/(D_A D_B) − (U²−D/4)/D_A − (V²−D/4)/D_B + 4.

Take A=c e+b f, B=c e−b f with orthonormal e,f. Shift k=Rω−iλe for ω uniform on the unit three-sphere. Then c²=(1+D/4+h)/2, b²=(1+D/4−h)/2. Require λ<.5 and 2cλ−λ²>D/4, so that matter denominators and shifted regulator arguments have positive real part. This avoids the real-slice matter zeros at finite D. For the Maxwell control these shifts connect to the forward contour continuously by first shifting at D=0, then raising D. For the dressed calculation this defines the contour tested. There is no certified exclusion of all additional dressed singularities throughout a deformation.

Project ω on e and the transfer axis. Their law is uniform on the disk. Set X=R cos θ−iλ, Y=R sin θ v, K=k², Z=K+2icX−D/4. Averaging over the remaining circle replaces 1/(D_A D_B) by 1/[Z√(Z²+4b²R²sin²θ(1−v²))]. After cancellation the numerator is

    (K+4icX−4h+D/4)²−DY²+2Z(K+4+3D/4).

Multiply by the two photon lines at K+D/4±√D Y and integrate d⁴k/π². Use reflection to take θ in [0,π/2], v in [0,1], and the real part, then both orientations. The code uses Gauss quadrature, a projected positive quadrature for t dν and the Bessel integral for F. For large arguments rotate to real z=√(qU) only in |arg q|<π/4 and truncate z at 48. For small arguments truncate √U at 2.8. The controls vary quadrature order and λ, with common truncations.

| D | Maxwell | Continuum tower | Compensated tower |
|---:|---:|---:|---:|
| 0 | 33.71121 | 111506.7 | 111375.0 |
| .25 | 32.93616 | 113329.1 | 113195.1 |

The forward control agrees with the parent's independently integrated value. At D=.25 the change from the continuum tower is about −.118%. Two shifts .25 and .32 agree at displayed precision. The coefficients are large and dimensionless. There is no interval error bound, physical scattering continuation, unitary dressed amplitude or inferred bound pole. In particular the [wrong spectral sign](cut/README.md) precludes treating the link model as a verified positive-energy theory.
