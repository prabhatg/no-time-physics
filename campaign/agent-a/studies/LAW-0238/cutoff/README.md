# The angular zero has a nonvanishing scalar cubic

[Protocol](plan.md) · [Static extension](extra.md) · [Angular action](angular.py) · [Intervals](angular.log) · [Controls](checks.py) · [Scales](checks.log)

**The angular quadratic term can vanish while the time-normalized scalar cubic remains finite.** The time and vector normalizations alone therefore cannot guarantee a perturbative expansion relative to the angular stiffness throughout the surface layer. At h=.70 the tested vertices allow substantial scale separation. They do not establish the full physical cutoff.

## Scope

Use the positive-root compact profile of [LAW-0237](../../LAW-0237/matching.md), h=100(R_L/R_star−.99), with fixed interaction (A,B)=(1,−1), fixed temporal eigenvalues (.50490099,1.03966985) and surface load 1000. Repeat for the density multiplied by 1−.001(R_L/R_star)² before renormalization. [Background routines](compact.py) share the [fluid evaluator](../fluid/kernel.py), adapted from LAW-0237. The nonlinear calculation below is separate. Take the weak decoupling limit and a local tangent plane with background derivatives retained through curvature, then the leading short-wave terms at fixed h. The matter source is fixed. Perturbations are static in two tangent directions, with no free tensor or vector wave. The calculation includes the static Einstein exchange. It excludes frequency-dependent nonlinear response, mobile matter vertices, curvature gradients beyond principal order and ultraviolet matching. Only the vector test additionally varies a transverse time derivative.

## Deriving the tangent action

Use hub proper coordinates, indices 0,1 for time and radius and 2,3 for tangents. Write the map on leaf i as z=x+∂π_i/Λ₃³, Λ₃³=m²M√p. In this derivation set Λ₃=1. For a displacement χ_i evaluated using the background inverse map, set χ_i=s_i φ, s=(1,r). The quartic calculation also permits a correction to χ_R. Define

    P(φ)=det Hess_tangent φ,    J=∫ |∇φ|²,    I=∫ φ P(φ),
    N=∫ P(φ)(−Δ)⁻¹P(φ),       Q=∫ |∇(|∇φ|²)|².

Take periodic averages with the constant mode projected out of the inverse. The scalar action through fourth order on this ray is

    A₂ J + A₃ I/Λ₃³ + (P₄ N + Q₄ Q)/Λ₃⁶.

Here is the local reduction used in the code. Let g=(a,ζ,b,b) be the map eigenvalues, l=g−1, D=aζb². Use g⁻¹ and dual polynomial coefficients (1−A,1−2A+B) on the hub. Let C_ij be the derivative of the complementary stress V_i with respect to l_j, zero at i=j and otherwise 1+A(l_k+l_n)+B l_k l_n on the two remaining indices. Put

    F_i=C_i2,    W=(A+B l₁,A+B l₀,0,0),
    [F,W]=F·W−(ΣF)(ΣW)/2.

At static momentum along 2 the linear stress increment is −q² F φ. The quadratic increment is W P(φ). Under rotations in the tangent plane the tensor F rotates with the momentum, and W is unchanged. No cubic stress depends solely on two tangent Hessian axes. Solving the linear Einstein kernel contributes the bilinear [source,source]/(2q²). Thus one metric in its own coordinates adds [F,F]J/2−[F,W]I+[W,W]N/2. On the hub use the weighted sum of sources before squaring.

Let H_ij denote the second derivative along j of the background mixed metric component i in the [parent units](../../LAW-0237/exterior/README.md). The direct scalar coefficients for a single metric in its own coordinates before inverse-map substitution are

    L=−Σ H_ij C_ij/2,    d=Σ H_ij (A+B l_k)/4,    e=−B H₀₁/6.

The first sum gives L∫φ. The second gives dJ and uses i,j,2,k all distinct. The last gives eI. To see the last factor, vary the cubic Hessian determinant against the background metric and integrate twice. The cofactor divergence vanishes. For two tangential gradients only the radial curvature of the omitted time-axis metric contributes, giving −B H₀₁ P/2 to the equation of motion. Homogeneity divides it by three in the action. Setting radial derivatives to zero before the integration by parts would lose this term.

Leaf contributions to A₂, A₃ and P₄ are respectively

    s_i² b_i² (d+[F,F]/2)/D,   s_i³ b_i⁴ (e−[F,W])/D,   s_i⁴ b_i⁶ [W,W]/(2D).

The inverse perturbation ρ_i obeys z=u+b_i∇χ_i(u) and ρ_i(z)=−χ_i(u)−b_i |∇χ_i(u)|²/2, where u is the unperturbed hub coordinate. At fixed z this starts with −χ_i+b_i|∇χ_i|²/2−b_i² ∇χ_i·∇(|∇χ_i|²)/4. In two dimensions ∫|∇φ|²P(φ)=0 by the Jacobian divergence identity and ∫|∇φ|²Δφ=−4I/3. Substituting the Legendre transform, the direct hub terms add s_i²(d+b_i L/2) to A₂ and s_i³(−e−4b_i d/3−b_i²L/3) to A₃. They add no quartic. This follows also by changing variables back to u with Jacobian 1+b_i Δχ_i+b_i²P(χ_i).

With x_i=b_i s_i, c=p/(1−2p) and E_ij=c[F_i,F_j]/2, now using subscripts for the two hub sources, sum over ordered pairs

    ΔA₂ = Σ s_i s_j E_ij
    ΔA₃ = Σ s_i s_j (c s_j[F_i,W_j]−2 E_ij(x_i+x_j)/3)
    ΔP₄ = Σ s_i² s_j² c[W_i,W_j]/2
    ΔQ₄ = −Σ s_i s_j E_ij(x_i−x_j)²/8.

The last line comes from the cross gradients ∫∇ρ_i·∇ρ_j. The cubic-to-quartic corrections from ρ_i P(ρ_j) vanish upon integration. [Exact Fourier arithmetic](checks.log) checks the inverse expansion on three patterns including a nonzero Q and a nonzero I. An initial Arb series evaluation of the diagonal zero raised to a square gave NaN. Omitting the identically zero i=j contribution to ΔQ₄ removes that interval artifact.

Finally let S be the parent static angular quadratic matrix. Choose r=−S_LR/S_RR. The script verifies A₂=det(S)/S_RR and A₂′(r)=0 by interval overlap. The remaining scalar ψ=χ_R−rφ has action S_RR ∫|∇ψ|²+A₃′(r)∫ψP(φ)/Λ₃³ at the needed order. The derivative follows from the symmetric polarized Hessian integral. Eliminating ψ changes P₄ by −A₃′²/(4S_RR). This step needs S_RR≠0. It does not divide by the disappearing angular eigenvalue.

## Signs and scales

Normalize φ_c=√Z φ with Z=−2 sᵀS_time s from the pure Wick time matrix. The slow angular frequency expansion instead uses Z_w=−2 ∂_w[det(S(w))/S_RR(w)] at w=(Im ω/q_hub)²=0. They agree within .01 on the tested events. The dimensionless cubic is g₃=A₃/Z^(3/2). For φ proportional to cos y+cos z one has N=1/8 and Q=1 for unit amplitudes and unit wave numbers. Quote g₄=(P₄+8Q₄)/Z² for this shape only.

| Profile and position | A₂ | Z | g₃ | g₄ |
|---|---:|---:|---:|---:|
| Original, angular zero h≈.61462885335 | 0 | 528.472 | −.02708129 | 4.37329×10⁻⁷ |
| Modified, angular zero h≈.6145354163 | 0 | 528.473 | −.02708126 | 4.37326×10⁻⁷ |
| Original, h=.70 | 84.4195 | 344.709 | −.06908704 | 1.02845×10⁻⁶ |
| Modified, h=.70 | 84.4833 | 344.571 | −.06914202 | 1.02928×10⁻⁶ |

Arb brackets a determinant sign change in each case and encloses the reported leading coefficients on that bracket. Continuity implies at least one zero. No uniqueness claim is needed. For the original profile the naive time-normalized scales Λ₃/|g₃|^(1/3) and Λ₃/|g₄|^(1/6) are 3.33 and 11.48 times Λ₃ at the zero, 2.44 and 9.95 times Λ₃ at h=.70. These estimates are basis and shape dependent.

**Obstruction.** A single plane wave has P=0. Instead take φ_c=F[cos(qy)+cos(qz)+cos(qy+qz)]. Its mean J is 2F²q² and I is 3F³q⁴/4. For any fixed nonzero F and q, however small, the cubic exceeds the absolute quadratic term when

    8 |A₂|/Z < 3 |g₃| |F| q² / Λ₃³.

This holds arbitrarily close to the angular zero by continuity. Reversing the field changes the cubic sign. There is no uniform relative perturbative bound of this form across the transition. On the stable side a slow angular speed v²≈−2A₂/Z_w tends to zero. In a local anisotropic power count, rescale both angular coordinates by y=v y′, z=v z′ and set φ′=v φ_c. Then the purely angular cubic carries v⁻⁵ and the quartic v⁻⁸. The corresponding nominal angular wave number scales shrink as v^(2/3) and v^(1/3) respectively. These are scaling diagnostics assuming regular radial kinetics and slow radial variation. Locality breaks down near a turning point. A finite packet can avoid the zero, and even a packet spanning it need not lose control in an integrated norm. No zero physical scattering cutoff has been proved.

## Vector probe and higher derivatives

Vary a transverse displacement in direction j=1 or 3 traveling along 2. For the eigenvalue pair i,j a single shear changes the sum of singular values to √((g_i+g_j)²±shear²) at fixed product, with minus for i=0. Differentiating the interaction at fixed product gives −C_ij. The positive inertia factor is J_v=C_0j and the restoring factor W_v=C_2j. For the L leaf the speed squared in hub units is

    v_j²=b²(a+g_j)W_v/[a²(b+g_j)J_v].

A frozen scalar strain along axis 2 adds δ=b² ∂₂²φ_c/(√Z Λ₃³) to g₂ alone. After normalizing the vector at zero strain, its time coefficient is multiplied by 1+(A+B l_k)δ/J_v, with k the remaining spatial axis. Its gradient coefficient v_j² is multiplied by 1/(1+δ/(b+g_j)). The [log](angular.log) gives the cubic time factor and absolute cubic and quartic spatial coefficients in powers of ∂₂²φ_c/Λ₃³. At h=.70 the larger L coefficients are .05438 and .001037 in the original profile, nominal scales 2.64 and 3.14 times Λ₃. Neither polarization degenerates at the angular crossing. A vanishing vector background leaves no bilinear scalar-vector mixing in this limit. These directional coefficients do not exhaust tensor, vector or scalar interactions.

Take mR_star=10⁻⁵, m=10⁻²⁰ eV and M√p=2.435×10²⁷ eV. Then Λ₃=(m²M√p)^(1/3)=6.245×10⁻⁵ eV. For q_hub R_star=10⁶, q/Λ₃=1.60×10⁻⁵ and q times the nominal .01 R_star taper width is 10⁴. The growth rate .700q is below these nominal scales. As a sensitivity test add −α(Δ_tangent φ_c)²/(2Λ₃²) to the static action. This shift-invariant term is a possible correction in the local material frame with an independent coefficient. Reversing the static sign at h=.70 in the original profile needs α≈1.91×10⁹ at this q. At the angular zero any nonzero α dominates the vanishing leading stiffness. A positive coefficient can therefore shift the boundary while leaving the bulk of the unstable layer intact. The model supplies no upper bound on all such corrections.

[Z3](checks.py) gives five algebraic exclusions and a collinear control. Run bash replay.sh with the parent dependencies. The radii, spatial gradients and growth frequencies use metric lengths and proper times. A fundamental metric matching all recorded statistics remains allowed.
