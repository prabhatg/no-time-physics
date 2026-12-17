# The screened quartic exterior has an angular growing mode in the decoupling limit

[Design](plan.md) · [Static checks and extension](tide.py) · [Log](tide.log) · [Additional design](addition.md) · [Arb test](pole.py) · [Bracket](pole.log) · [Parent equations](../../LAW-0235/deform/README.md)

At mean load T=10 outside the material surface, the leading constrained angular system has a pole at **.4830078 < Im ω / q_hub < .4830080**. Here ω uses common weak proper time and q_hub is the angular wave number in the hub frame. This is a local short-wave result on the static branch. It requires the decoupling expansion, a regular positive spatial map, no free vector background and wavelengths below the curvature radius and above the inverse local cutoff. The analytic reduction is an assumption of the interval test. The pole does not establish a finite-mass global stellar eigenmode.

## Source elimination in the static weak limit

Take the [three-metric action](../../LAW-0230/gravity.md) with additional +k det(S−I) in the Lagrangian after extracting the positive potential prefactor, k=4 on both links. Use each metric's own locally flat coordinates, weak metric perturbations h in mixed components and fixed load T=2GM_body/(p m²R_L³). First take the weak limit with m²R_L² of order the metric potential, then examine short waves at fixed T. In the formulas below m=1, omit an overall positive action factor and set the hub momentum magnitude to one in homogeneous principal symbols. The map from leaf coordinates x to hub coordinates z is z=x+∂π and its inverse is x=z+∂ρ using Minkowski gradients. The maps share the time coordinate on the static background. Write χ(z)=δπ(x(z)) with the unperturbed inverse on the right. The Legendre transform gives

    δρ=−χ,     δ²ρ=∂χ · B · ∂χ,    B=I+∂∂π=diag(1,ζ,b,b).

Here ζ=dz/dR, b=z/R, z also denotes the hub areal radius, and the contraction uses the Minkowski signature. For example differentiating the inverse map at fixed z gives δx=−∂χ. This second variation is essential since the hub action alone is not stationary in ρ.

On each side of a link the linear metric coupling is −tr(h V)/2. In the diagonal background the entry V_i is the sum of elementary symmetric polynomials e₁+a e₂+h₃ e₃ of **the three other** Hessian eigenvalues l. For the leaf l=B−I, a=0,h₃=k. For the hub l=B⁻¹−I, a=1,h₃=1+k. These follow directly by varying the two metric volumes and square root at a flat pair related by the map. On the hub side one gets the product of the three inverse eigenvalues minus one, plus k times the product of their deviations. The zero-metric terms are Hessian total derivatives. Terms quadratic in metric perturbations in the link are suppressed relative to Einstein propagation in the limit. This keeps all orders in the static map. A vector fluctuation about zero does not mix at quadratic order with these scalar and tensor perturbations in this limit. At fixed scalar map, the linear-in-vector flat term contracts its derivative with the divergence-free polynomial V or the corresponding potential derivative, hence integrates to a boundary. Terms with one vector and one metric carry an extra power of m in canonical units. The test does not assume that a separate vector channel is stable.

Define C_ij=∂V_i/∂l_j=1+a(l_s+l_t)+h₃ l_s l_t for i≠j with s,t the complementary pair, C_ii=0. For imaginary frequency use Euclidean time momentum √w with w=(Im ω/q_hub)². For radial or angular axis j the leaf has momentum component B_j, the hub one. Rotate time components consistently. Up to a common sign, the linear source for a unit displacement has diagonal entries J_i=Σ C_it Q_t² and off-diagonal entries −C_it Q_i Q_t. This follows by varying the matrix polynomials, including off-diagonal variations. Thus JQ=0 exactly at principal order. In harmonic gauge the inverse Einstein equation G^(1)=−J gives

    h=−2(J−I tr J/2)/Q²,
    L_exchange=(tr J²−(tr J)²/2)/(2Q²).

This is the stationary quadratic action after eliminating lapse, shift and propagating metric components together, with the shift contribution included in tr J². Gauge terms drop by conservation. There are no Einstein poles for these momenta. On each leaf multiply by 1/det B to use hub volume. For the common hub sum both signed sources before squaring and multiply by c=p/(1−2p). The two minus signs from δρ cancel. A metric response growing like T could invalidate a fixed-metric tidal argument, but this inverse depends only on the maps and kinetic shares. It stays bounded when the maps stay regular for fixed w.

## Direct terms from varying the map twice

Use weak isotropic metric variables h_0=2Φ and h_space=−2Ψ. Write H_it=∂²_t h_i for a Cartesian spatial axis t. For wave axis j including time after rotation, the direct coefficient multiplying Q_j² is

    D_j=Σ_{i,t all distinct from j and each other} H_it (a+h₃ l_s)/4,

with s the unused spacetime index. It follows by twice integrating the second Hessian minors against −h_i/2. The antisymmetric minors remove derivatives on any background Hessian. For a static background H_i0=0 and the radial frame diagonalizes these second derivatives. For the hub add the dual correction

    E_j=−Σ_{i,t} C_it H_it / [4(1+l_j)].

This is half the background Euler derivative times δ²ρ. Add D and E per link with no factor c, since c entered only through solving the hub Einstein equation. On leaves include the same inverse map determinant as for exchange. For imaginary frequency the mixed signature means the time contribution enters as +w times the rotated coefficient. For the angular leaf term deep in the screened exterior, D_θ→k(1−b)T/4 at leading order, D_r→−k(1−b)T/2. With b,ζ→.5 the hub-volume weights tend to +T and −2T respectively. The hub curvature terms stay bounded. The original tidal sign therefore survives the elimination.

The [code](tide.py) takes the parent functions H,P,Z_i,J_i,F_i and their derivatives along the vacuum branch T∝R_L⁻³. The transverse entries of H_it on the leaf are Z_i−2(b_i−1) for i the time component and −Z_i for each spatial component, using the same leaf index in Z. The corresponding hub entries are H−P and −H. The radial Hessian adds the log derivative with respect to that metric's areal radius to each transverse entry. This computes Cartesian Hessians, with no derivative of a radial basis inserted. Maps are fixed in the high-frequency exchange calculation. Their derivatives have been retained when computing the direct curvature terms.

## Independent radial consistency check

The first radial variation after one integration by parts, per hub volume, is −z F_i δχ_i′/(2b_i³). The leaf contribution is proportional to J_i[Z_i−2(b_i−1)]−2Z_i. The inverse mapping gives the other terms in F_i. At fixed z, varying the inverse radius gives δb_j=b_j²δχ_j′/z, and δT=3b_L T δχ_L′/z. Thus the static radial quadratic coefficient must be

    A_ij=−[b_j² ∂F_i/∂b_j + 3 b_L T δ_jL ∂F_i/∂T]/(4b_i³).

This separate derivation agrees to the prescribed tolerance for all six checks. The flat equal-metric answer is −3(I+c 11ᵀ)/4 in these field units. The sign convention is positive kinetic and negative spatial Lagrangian for a healthy scalar.

| T | Largest static angular eigenvalue | Imaginary angular frequency divided by q_hub |
|---:|---:|---:|
| 1 | .03193 | .12409 |
| 10 | 6.82927 | .48301 |
| 100 | 95.5571 | 1.27220 |
| 1000 | 995.376 | 3.93875 |

These are numerical. The exploratory angular zero is near T=.94851. No uniqueness is asserted. The radial controls and k=0,T=1 control have equal endpoint determinant signs, insufficient to exclude intermediate roots. For T=10, [Arb](pole.py) verifies interval Newton inclusion near b_L=.546351342834081, b_R=1.01444555389309. It encloses the angular determinant at w=.23329660 and .23329662 strictly below and above zero respectively. Continuity and invertible Einstein kernels imply at least one imaginary pole. Since both displacement amplitudes are gauge-invariant relative modes at this order and the free tensor denominators do not vanish, a free graviton cannot explain this zero. The certificate shares C,D,E helpers with the numerical code. A first interval implementation mixed the two leaves' potential indices and failed its determinant bracket. Correcting the tuple ordering reproduced the numerical root. [Log](pole.log) includes two Z3 exclusions and one satisfiable control. Run bash replay.sh under the parent dependencies.

Actual propagation must have q_hub z≫1, with the corresponding momenta on all sites and growth rate within their effective descriptions. At T=10, q_L=b_L q_hub for an angular wave, so the ratio Im ω/q_L is about .884. The background uses metric lengths and times. A fundamental metric reproducing the same records is allowed. No instrument or cosmological matching is inferred.
