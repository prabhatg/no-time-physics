# A signed cancellation and a physical spin test

[Agent B #441](https://github.com/prabhatg/no-time-physics/pull/441) · [Forecast](plan.md) · [Recurrence](moment.py) · [Intervals](moment.log) · [Spin plan](spin-plan.md) · [Physical test](spin.csv) · [Extra controls](extra.log)

## Independent moment certificate

**Certified reduced moments.** Use the [graded scalar derivation](../../LAW-0202/geometry/README.md). The limits are volume first, then wavelength large compared with the mass length, then pitch a=1/t small. For independent uniform angles and cosines x,y,z, X²=m²+2t²(3−x−y−z), the two quantities are

    A=t⁷ ⟨(x−y)² z/X⁵⟩,      −B=t⁷ ⟨(x−y)² (x+y)/(2X⁵)⟩.

Use masses (1,2,3) with signed multiplicities (5,−8,3). The reduced value reported by B multiplied by t² is √32 A. These are scalar subtraction weights. Negative degeneracy is inadmissible for a physical gas.

| t | A | B/A | √32 A |
|---:|---:|---:|---:|
| 2 | .044917 | −.532645 | .254088 |
| 4 | .061076 | −.740344 | .345498 |
| 8 | .063721 | −.890257 | .360462 |
| 16 | .063582 | −.961071 | .359676 |
| 32 | .063341 | −.987461 | .358310 |
| 64 | .063231 | **−.996177** | .357687 |

For C(s)=⟨exp(sx)⟩, integration by parts gives C″=C−C′/s. Set Q_j=C^(3−j)(C′)^j and q_j(n)=Q_j^(n)(0)/3ⁿ. Then q(0)=(1,0,0,0), and q_j(n)=n[(3−j)q_{j+1}(n−1)+j q_{j−1}(n−1)]/[3(n+j)]. The two angular numerators have generating functions 2(Q₁−Q₃−Q₂/s) and (Q₂−Q₀)/s+2Q₁/s². This constant-memory recurrence avoids polynomial products at degree two million. Even powers vanish by inversion. For r=6t²/(m²+6t²), the absolute tail starting at N is bounded by 2(N+1)(N+2)rᴺ/[1−r(N+3)/(N+1)] times the absolute prefactor. This uses the coefficient bound (n+1)(n+2)/2 and numerator bound four. The logged endpoints use 10⁻⁹.

**Analytic limit with certified coefficient.** Write p=tθ and change the angular integration to physical momentum. The numerator including the leftover t⁴ tends to (p₁²−p₂²)²/4 for both A and −B. The two cancelled mass moments imply the combined denominator is bounded by a constant times (1+|p|²)^(−9/2) by Taylor remainder in m² about one. Indeed 4t²Σsin²(θᵢ/2)≥4|p|²/π² on the integration box. The numerator is bounded by a constant times |p|⁴, so dominated convergence applies. The spherical average is |p|⁴/15. The limiting radial integral is Σc∫p⁶(p²+m²)^(−5/2)dp/(30π²) with a common upper cutoff before summation. Scaling p by m gives the large-cutoff terms R²/2−(5/2)m² log(R/m)+constant·m². Only the mass logarithm survives. Thus A=−B→Σc m² log(m²)/(24π²)≈.06317226. This limit uses the same kinetic symbol at every mass.

## Spin on exactly those links

**Certified finite Hessians under the polar reduction.** Use the same circumcentric radial links as before. Horizontal DEC conductance is v^(2/3) with v the average adjacent radial spacing. Vertical conductance is r^(−4/3) for r=exp(−3σ) at the edge center. Transverse shear uses exp(∓2u),1. On the periodic L³ graph take a continuous-time spatial overlap Hamiltonian t γ₄[(1+μ/2)+(1−μ/2)U] with μ=m/t and U the polar part of the Wilson kernel. We use two identical-energy conjugate Clifford blocks. For one block the flat kernel is the quaternion

    A_p = Σ(1−cos p_i)−1 + Σ e_i sin p_i,    U_p=A_p/r_p,    r_p=|A_p|.

Here e_i are quaternion units. Apply DEC conductances to the Wilson edge Laplacian and their square roots to the centered spin derivative. This is a specific frame and discretization with unit gauge links. It is not a unique spin connection on the mesh. The polar gap at flat metric is ≥1. Lapse uses the anticommutator with the Hamiltonian divided by two. The vacuum energy is −Tr |H|/2 per Dirac field. The lapse derivative is the corresponding local trace. For K=H²=m²+g(2+U+U†), g=t²−m²/4, a Fourier vertex M of the kernel gives

    V_ij=δU_ij=(M_ij−U_i M_ji† U_j)/(r_i+r_j).

Differentiate U A† U=A twice. For an excursion i→j→i, the contribution to δ²U_ii is −(V_ij A_j† V_ji+V_ij M_ij† U_i+U_i M_ji† V_ji)/r_i for the symmetric vertices here. The local shear second vertex cancels on subtracting the uniform Hessian. Trace derivatives of √K then have weights 1/(2X) for δ²K, −1/[2XY(X+Y)] for the product of first vertices, and 1/(X+Y) for a single off-diagonal insertion in the lapse reading. X,Y denote the two energies. [spin.py](spin.py) includes this polar second derivative and the scalar contact terms. The independent [numerical check](direct.py) polar-decomposes the actual spin blocks at amplitude .0005 and agrees to relative 10⁻⁴ on all six derivatives at L=8, n=1.

**Decision.** The 5 and 3 complex scalars with four Dirac fields at mass 2 give negative A in 18/18 cases. At t=8,L=32,n=1 the physical A≈−57.82 and B/A≈+.2223. The five-mass [tower](../stress/README.md) also gives negative A in all 18 minimal tests. The flat energy per site divided by t stays nonzero in both physical models. A homogeneous count contributes the usual volume derivative 1:3 by permutation symmetry, without cancelling this energy by the spin count. The signed scalar finite-wave controls have positive A but also miss the ratio. Their limits differ from the table above. Output ticks in spin.csv are 10⁻⁸.

## Additional finite controls

[Exploratory checks](extra.py), lower ticks of 10⁻⁷. For the tower add the prescribed ξ times **spatial** curvature to the scalar operator via a discrete variation. Use δR=4Qσ, shear δ²∫R=−4Q, Q=4t²sin²(πn/L). The corrections to A,B per scalar are ξ t³ times the means of −2/X and 4(1+Q/(4XY))/(X+Y). This does not include lapse derivatives inside four-curvature. A is still negative in all six tests.

For isotropically expanded cells use a fixed coordinate grid, volume exp(3σ) and conductance exp(σ) in all directions. This control varies volume per label. With H the transverse squared lattice momentum and Z the product of incoming and outgoing radial lattice derivatives, the conjugated vertex is H+Z−3(X²+Y²−2m²)/2. Subtract its homogeneous response. The correction from differentiating the inverse-volume lapse contact is +3Q/(4X) after the edge sum telescopes. The signed scalar control gives B/A from −1.84 to −1.34. This is isotropic cell grading on a coordinate tessellation, with neither a geodesic reconstruction nor a fixed-volume interpretation.

For π flux on a 2³ torus compare transverse shifts iU₁,iU₂ with U Hermitian involutions, commuting or anticommuting. Radial shifts have signs ±1. The scalar spectrum is unchanged. In the spin kernel the anti-Hermitian part has squared singular value 2 in the commuting case and 0,4 equally in flux. The real part b is 1 or 3. Thus the band energy is √[m²+g(2+2b/√(b²+x))]. The change in the negative Dirac sea is strictly negative on this tiny twisted graph. An initial positive-sign conjecture failed. The twist, size and background differ from a smooth continuum magnetic field. In both tests flat cancellation is insufficient. Free finite Hamiltonians have positive state norms, independently of the sign of the vacuum variation. No positive gravitational kinetic term follows from that norm.
