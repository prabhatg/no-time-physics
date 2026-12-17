# Two color connections with the same curvature

[Forecast](plan.md) · [Exploratory extension](extension.md) · [Lean](Color.lean) · [Checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Conditional prediction.** Two external color connections have identical pointwise curvature, equal classical gauge energy and different coherent scalar transmissions. A finite interior aperture gives [.654,.679] for the noncommuting connection and [2.16,2.23] for the Cartan connection. Closed paths distinguish the two as well. Under one common scalar determinant normalization, the first background lowers the energy relative to the second. The preparations require different external currents.

## Action and sources

**Analytical and certified algebra.** Keep the [minimal scalar action](../../LAW-0220/field.md) in 3+1 flat dimensions with signature +−−− and replace the Abelian connection by Hermitian color matrices including their coupling. Write Dᵢ=∂ᵢ−iAᵢ, F₁₂=∂₁A₂−∂₂A₁−i[A₁,A₂]. Embed the Pauli matrices X,Y,Z as a 2×2 block with a zero spectator in the fundamental of SU(3). In tower units let a>0 have dimensions of momentum. Compare

    N     A₁=aX,        A₂=aY,
    C     A₁=−a² y Z,   A₂=a² x Z.

Time and longitudinal components vanish. Both give F₁₂=2a² Z. Reversing a changes N by a constant color conjugation. Complex conjugation of the transport also leaves the real traces used here invariant. At a=0 all field differences vanish before normalization.

With action −tr(FᵤᵥFᵘᵛ)/(2g²), both classical magnetic energy densities are 8a⁴/g². Define the required classical source in units of DᵢFᵢⱼ. In C it vanishes locally. In N the components are −4a³X,−4a³Y with zero covariant divergence and summed trace of squares 64a⁶. [Exact matrix checks](check.py) verify this. The two connections cannot be gauge equivalent. They require different supporting apparatus. The fields are stationary with zero electric work density once held. Switch-on, stresses of the supports and their quantum backreaction are outside the calculation. A total gravitational source cannot be inferred from the following scalar contribution alone.

## Characteristic value and finite interior aperture

**Analytical with Lean steps.** For squared mass t∈[0,1] use the wave operator K=∂ᵤ²−ΣDᵢ²+t. Let U denote parallel transport from the origin along the chord, r the transverse radius, z=ar, σ the Minkowski square and L the forward sheet δ₊(σ)/(2π). The first regular term in the retarded kernel is −θ H/(8π) just inside the future cone. Applying K to U L−θ H/(8π) gives the required condition H+2ξ·D H=K U on that cone at displacement ξ. Straight transport cancels the radial connection. The regular solution is

    H(ξ) = U(ξ) ∫₀¹ U(vξ)† (K U)(vξ) dv.

Define the observable using the fundamental trace divided by three, taking the real part after multiplication by U† at the endpoint. Subtract the zero-field interior value in the same −1/(8π) units and divide by a². A common positive spectral mixture dν=t²dμ over the [parent rows](../../LAW-0218/spectrum/README.md) gives the same normalized cone value after division also by M₂=∫dν. The reference requires a coherent return along the original chord.

On the charged block in N, U=cos z I+i sin z (X cos φ+Y sin φ). Put S(z)=sin(z)/z, S(0)=1. At φ=0 the radial and angular derivatives give

    (K U−tU)/a² = [cos z−S(z)] I + i [sin z+(S(z)−cos z)/z] X.

At zero use continuity. Other azimuths follow by conjugation. [Symbolic differentiation](check.py) verifies the reduction. The half trace after U† equals g(z)=1−2 cos z S(z)+S(z)². [Color.gauge, positive and cone](Color.lean) prove the algebra, nonnegativity and full ray average ∫₀ᶻ g(w) dw/z = 1−S(z)² by differentiating z−sin z S(z), including continuity at zero. For C the charged components experience magnitude b=2a², giving b²r²/12 before normalization by the [Abelian calculation](../../LAW-0220/field.md). The spectator contributes zero after subtraction. Thus

    N     (2/3) [1−S(z)²] = 2z²/9 − 4z⁴/135 + O(z⁶),
    C     2z²/9.

A local curvature-only calibration passes to leading order. The larger aperture distinguishes the fields.

**A/C, finite-depth extension.** Use a=1, |r−π|≤.01, lab time u≤4 and 0<σ≤h=10⁻⁸. In the bare retarded series write W=UL and E=(K U)L, so K W=I+E. The inverse begins W−W*E. On each subchord in N, all directional derivatives of U along unit directions have norm ≤1, including mixed derivatives. Indeed differentiation of the matrix exponential inserts generators with norms ≤1 between unitary factors. At order k the sum of k! ordered integrals has total integration volume one. Hence K U and its first derivatives have norm ≤9 by bounding t+2, the two second derivatives and the two first derivatives with coefficient two. In C a segment starting at its own gauge center has K U=(t+r_segment²)U, of norm ≤17.

The regular term W*E in 8π units averages over the two null legs split at η. The rest-frame direction is uniform on a sphere. Boost to the lab along the total spatial axis. For direction cosine c, α=(1+c)/2 is uniform on [0,1] and the spatial deviation from αξ has parallel component (u−|ξ_space|)c/2 and perpendicular magnitude √σ√(1−c²)/2. Its norm is ≤√σ. Thus replacing η by αξ in N costs ≤18√σ by the product rule. In C the squared radius costs ≤8√σ and the triangle phase costs ≤4√σ since the field magnitude is 2 and the area at most 2√σ. Including its multiplier 17 gives total ≤76√σ.

For bound M on K U, the later terms are bounded absolutely by the [massless convolution powers](../../LAW-0218/response.md). The sum starting with two residuals in the interior units is at most M²h/[8(1−Mh/24)]. Include this with M=9 or 17, a second remainder with M=1 for the zero-field subtraction and ±.01 per normalized differential reading. [Arb](check.log) certifies the separated intervals above for any common positive aperture in the stated window. Z3 verifies the relaxed nonoverlap. These are predictions for prescribed continuum readouts. Resolving that narrow window with finite noise needs an additional sampling budget.

**Use on the order.** Extend H off the sheet by the same integral. In N the connection is constant and the formula uses only the displacement. In C restore the straight phase for each displaced origin. For P=U L−θ H/(8π) the entire residual K P−I is −θ K H/(8π), bounded on compact windows. For example in N at a=1 the first three norm bounds for H and its first and second directional derivatives are 9,27,81 by Leibniz and the unitary derivative estimates. Thus K H is bounded by 297. The retarded solution is P times the residual inverse on the right, so regular steps occur before the possible final sheet. To transmit the sheet **first**, use the adjoint of the advanced construction, with reversed chord ordering and conjugate-transposed matrices. This gives a left correction series for the retarded inverse. The parent independent-layer integration applies to the regular factors with ordered matrix products and operator-norm majorants. No sequence needs two consecutive sheets. This argument requires the supplied matrix connection and transverse geometry even when duration and length are read separately from counts.

## A finite path control

**A/C.** Rectangles with dimensionless side lengths u=aL₁,v=aL₂ yield normalized Wilson traces

    N     1−(4/3) sin²u sin²v,
    C     [1+2 cos(2uv)]/3.

Multiplication of the four ordered exponentials gives the first expression. The second is the diagonal flux phase. At (π/2,π/2) and (π,π/4), N changes from −1/3 to 1 and C stays at .48038936. The common dimensionless area is π²/4. This is a spatial holonomy test on the external connection. A device using only causal paths would need a phase comparison protocol, for example alternative equal-duration timelike routes along the two pairs of sides in a static field.

## A sign at all heat scales

**A/P/C.** In N the transverse covariant Laplacian at momentum magnitude p has eigenvalues (p±a)²+a². Omitting the quadratic term instead gives a negative eigenvalue at p=a, checked by Z3. Write x=a²s>0, with s the Euclidean proper-time parameter. Divide the charged block heat trace by two and by the free transverse heat density 1/(4πs). Integrating momentum radially, completing squares in the two shifted Gaussians and adding gives

    H_N = 2s ∫₀^∞ p exp[−s(p²+2a²)] cosh(2sap) dp
        = exp(−2x) [1+2x ∫₀¹ exp(x(1−v²)) dv],
    H_C = 2x/sinh(2x).

The Cartan result follows from the [Landau sum](../../LAW-0220/stress/README.md). Both start with 1−2x²/3. At x=1 the heat factors are .68481777 and .55144113. The N bracket is at least 1+2x+4x²/3+8x³/15 by integrating the lower quadratic Taylor bound on the exponential. Meanwhile exp(2x)H_C=2x[1+coth(2x)]≤1+2x+4x²/3. [Color.hc, exp2, glower and spectral](Color.lean) prove the hyperbolic comparison by differentiation, the integral bound and their difference for every x>0. Therefore H_N−H_C≥(8/15)x³ exp(−2x).

**A/C, scalar determinant hypothesis.** With the same complex scalar replica weights dν, identical vacuum and field-squared subtractions and no additional higher-derivative gauge terms, write ΔH=H_N−H_C. Per triplet the spectator cancels. The scalar energy difference and global dilation trace difference are

    ΔE = −2/(16π²) ∫ dν ∫₀^∞ exp(−ts) ΔH(a²s) ds/s³,
    ΔΘ = (4−a ∂a) ΔE
       = −4/(16π²) ∫ t dν ∫₀^∞ exp(−ts) ΔH(a²s) ds/s².

The dilation keeps the connection one-form fixed when scaling physical lengths, with a of inverse-length dimension. Equivalently substitute s=y/a² before differentiation. ΔH starts at cubic order and decays exponentially at infinity for fixed a>0, allowing this operation. At a=1 the heat bound and 0≤t≤1 imply ΔE≤−M₂/(45π²)<−.000146 and ΔΘ≤−2M₃/(135π²)<−.000068 in tower units, using the [inherited moment enclosures](../../LAW-0220/magnet.log). A free coefficient on a covariant derivative of curvature could change the stress difference. No claim about a full interacting color vacuum follows.

**Audit.** Nine Lean theorems use Mathlib 4.19.0. The first compilation required an explicit integration measure and corrected denominator clearing. Direct Arb exponentiation of a sign-changing interval returned an indeterminate square, replaced by interval multiplication. The continuum action, geometric reduction, finite-depth norm argument, heat kernel and dilation interpretation are analytical outside Lean. All fields and apertures use a background metric. A fundamental metric with these record statistics remains allowed. No observation, color confinement or nuclear scale was obtained.
