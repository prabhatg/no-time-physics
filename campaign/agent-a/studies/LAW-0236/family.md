# Which interactions could screen a star?

[Agent B #507](https://github.com/prabhatg/no-time-physics/pull/507) · [Conventions and cone checks](family.py) · [Lean](Central.lean) · [Kinetic and tidal checks](dense.py) · [Exterior pole](tide/README.md)

## Mapping the plane

In units of pM²m² use the **positive** Lagrangian term e₂(K)+a₃ e₃(K)+a₄ e₄(K), K=I−S. The e_j are elementary symmetric functions, without factorials. The original link is (−1,1). Adding +k det(S−I) gives (−1,1+k). In conventions with U_j=j!e_j the same ratios are α₃=a₃/3 and α₄=a₄/12. Thus 1+3α₃=1+a₃ and α₃+4α₄=(a₃+a₄)/3. The values in these latter combinations are (0,0) and (0,4/3) at k=0 and 4. Using the elementary coefficients directly in the factorial formulas would give the different numbers quoted in #507. The elementary identity in that review is correct.

Write H=S−I. Variation of the leaf volume and root gives on eigenaxis i the polynomial of the **three other** eigenvalues of H

    V_i=e₁+A e₂+B e₃,       A=−1−a₃,    B=a₃+a₄.

On the hub use S⁻¹−I and coefficients 1−A and 1−2A+B. [Lean](Central.lean) verifies the complementary polynomial and the change of volume under inversion. The [component code](family.log) checks the parameter transformation.

Take M→∞, m→0 with m² M√p fixed and stress/(M√p) fixed, preserving the radius ratios. Canonical leaf tensors scale with M√p, the hub with M√r. The gradient map is z=x+∂π/Λ₃³ with Λ₃³=m²M√p. Pure scalar Hessian polynomials integrate to boundaries. The two linear metric couplings are −h:V/2 in the respective coordinates with a relative factor √c on the canonical hub. The static maps below have no relative time rescaling at leading order. Hold load fixed in this limit, then take large or small load. All statements are about this ordering. Compare the [minimal fixed-metric model](https://arxiv.org/abs/1401.0497) and [Koyama, Niz and Tasinato, Eqs. 25–27](https://arxiv.org/pdf/1305.0279#page=5). Their leading vacuum tidal signs are consistent with this calculation. Here both outer metrics and the common hub are dynamical.

## First exclusion over the entire plane, independent of cosmology

Consider a regular static vacuum exterior connected to the common weak field around a nonrelativistic source on L, with no incoming homogeneous strain or independent hub point mass. Let L=2GM_body/(p m²R_L³) be small and positive. The maps have the same linear term for all finite coefficients. The [linear equations](../LAW-0235/deform/README.md) give b_i=R_hub/R_i=1−s_i L/3+O(L²), with s=(1−p,−p). The inverse spatial Hessians in hub coordinates are

    P_i=s_i (L/3) diag(−2,1,1)+O(L²).

The radial entry follows by differentiating R_i=R_hub/b_i. Traces vanish to first order. The visible light speed squared in hub coordinates along a principal axis j is 1−2P_Lj.

**Scalar action at first order in shear.** Each linearized tensor couples to the complementary first and second minors. They are Einstein images of ηπ and −∂π⊗∂π respectively. Indeed applying the flat linearized Einstein operator to the latter cancels the third derivatives by commutation and leaves the second Newton tensor. The [code](family.py) checks its diagonal Hessian form. Completing the tensor squares therefore removes scalar–tensor mixing through this order without any inverse wave polynomial. The third minor first mixes perturbations at order L². At that order degeneracies require further analysis. Matter vanishes on this exterior.

For the leaf, eliminating the tensor gives 3π□π/4+Aπe₂(∂∂π) through cubic order. Variation of the cubic gives 3A e₂. Thus its normalized spatial principal form is I−2A Π for trace-free spatial background Π. The inverse perturbation is δπ(x)=−δρ(z(x)) for x=z+∂ρ. Hence Π=−P and the two spatial derivatives transform by I−P. The measure is unchanged at this order. This gives the leaf correction −2(1−A)P. Terms from the second field redefinition on a nonstationary piece multiply a background equation, whose linear part vanishes here. The harmonic point-source tensor contributes no bulk second-minor term since its vacuum Einstein tensor vanishes to first order.

The common hub cubic is c(1−A)Σ_ij ρ_j e₂(∂∂ρ_i). Differentiate twice, retaining the term in which both Hessians vary. It gives the extra matrix proportional to P_i+P_j+δijΣP. In units of the flat 3/4 normalization the kinetic matrix and gradient for direction j with σ_j=−2,1,1 are

    K=I+c 11ᵀ + O(L²),
    G_j=K−2(1−A) σ_j L C/3+O(L²),
    C_il=δil s_i + (c/3)(s_i+s_l+δil Σs).

Only the two independent scalar fields enter these matrices. K is positive near vacuum. Since C_LL>0 and C_RR=−2p(1−p)/(3r)<0, one of the two coordinate vectors has nonpositive Rayleigh quotient for (1−A)C. For the angular direction the fastest scalar has

    v²_max−v²_visible ≥ 2(1−p)L/3 + O(L²).

This is a lower bound on the **leading coefficient**, .660897125 at our p. For each fixed finite potential there is an excess for sufficiently small L. The conclusion does not require a fixed sign of 1−A. No uniform finite-radius remainder bound is claimed. For unequal links set h_i=(1−A_i)s_i and H=Σh_i/2. The normalized differences from visible light along (1,1) and (1,−1), before multiplying by 2σ_j L/3, are a−H and a−(1+2c/3)H with a=1−p. At least one absolute value is ≥ac/(3+c). Opposite signs of σ_j again forbid confinement in both directions. [Solver checks](family.log) include this extension.

**Consequently the joint region requested in #507 is empty** if health includes no signals faster than the visible matter cone all along this asymptotically weak solution. This exclusion already holds in the dilute region. It is independent of the radiation criterion. There is no need to assume a universal Hubble boundary across the plane. It does not classify the region for radial continuity alone.

Two caveats materially change the interpretation.

* A different causal postulate can allow propagation faster than visible light. Comparing instead with the fastest of the three metric cones in both directions requires both eigenvalues of (1−A)K⁻¹C to lie in [−p,1−p] at leading order. Arb gives −.00872978858 ≲ 1−A ≲ .99999143302. Both A=0 examples slightly exceed even this radial limit. This interval is only necessary. A wider cone need not produce causal loops.
* On a straight ray with impact b and longitudinal coordinate z, L times the direction factor 1−3z²/(b²+z²) is proportional to d[z/(b²+z²)^(3/2)]/dz. The first-order time shift for an eigenvalue λ of K⁻¹C is −[1−p−(1−A)λ]·2GM_body/(3p m²) times the difference of that endpoint function. For a full infinite chord the term cancels in the formal near-zone law. Finite symmetric endpoints Z/b=1 and 2 yield factors .707107 and .357771 in units b⁻². [Quadrature](response.log) checks the integral. This is not a detection, and extrapolation through the mass range would be unjustified.

## Second exclusion, even if a wider cone is allowed

Assume regular finite spatial maps bounded away from zero and infinity, positive lapse approaching unity in the weak limit, bounded hub curvatures in m² units, pressure negligible versus density at leading order, and an arbitrarily large mean load T (the same L as above). Work at a smooth center. Put δ=b−1 on L. The radial Bianchi factors are J=1+2Aδ+Bδ² and W=1+Aδ. In the [parent radial equation](../LAW-0235/deform/README.md) replace the radial density primitive by δ+Aδ²+Bδ³/3 and the lapse subtraction by 2δ+Aδ². The hub uses the dual coefficients. Writing Z=T+δ+Aδ²+Bδ³/3, H for hub mean mass curvature and P for its radial potential subtraction gives

    J[b(H−P)−Z+2δ+Aδ²]+2W(Z−b²H)=0.

The coefficient of T is 2W−J=1−Bδ². Every regular large-T accumulation point thus has Bδ²=1. The lower branch −1<δ<0 requires B>1. This is necessary only. The vector time coefficient is proportional to J/(1+b), obtained by varying a boost on the time–space pair. J<0 gives a wrong sign. If J vanishes at the limiting root, A=−1/δ, B=A², so J=W² identically. For W≠0 divide the equation by W and T. At the limit the first term tends to zero and the second to 2, impossible. W=0 itself has degenerate vector kinetics. This division is checked in Lean.

For J>0 take the constrained central Hessian in [the explicit reduction](tide/README.md). Exchange of the weak tensor perturbations and all hub curvature terms remain bounded. The central Newtonian Hessians of the mixed metric components are +T for the time entry and −T for each spatial entry. For a temporal perturbation the six ordered spatial pairs give the same sign. For a spatial perturbation two time entries and two spatial entries leave only the Bδ term. Thus in the positive normalization of [the central test](core.py),

    K_LL/T → 6(A+Bδ)/b³,       G_LL/T → −2Bδ/b.

The [symbolic test](dense.py) verifies both contractions. The product of the limiting coefficients is −6BJ/b⁴<0 since δ(A+Bδ)=J/2. A healthy kinetic and spatial form would have both diagonals positive. [Lean](Central.lean) verifies the sign argument. This result excludes even a fold-free radial profile with the above regular dense-core limit, independently of the visible cone requirement. For k=4 the decreasing branch gives K_LL/T→−96, G_LL/T→8.

In a regular deep vacuum exterior with the maps tending to constants and log derivatives decaying, the A terms couple to the vanishing leading vacuum Einstein tensor. The Bδ term instead multiplies the traceless Newtonian Hessian with spatial eigenvalues proportional to (−2,1,1). It cannot vanish at a finite screened root. Bounded exchange cannot make the static scalar energy positive in both directions. The separate [imaginary pole](tide/pole.log) establishes actual growth at a finite shell for k=4. We have no analogous finite-load pole location for every interaction.

These asymptotic tests leave singular maps, a changing relative lapse of order unity, a dynamically evolving exterior, extra sources or interactions, and finite loads outside the asymptotic regime open. They do not establish a universal prohibition on massive gravity. The cosmological branch need not contain a static asymptotically proportional region. That difference is an explicit possible escape.
