# What the first zero means

[Scalar derivation](scalar.md) · [Transverse calculation](vector/README.md) · [Arb functions](cert.py) · [Cover](cover.py) · [Results](cover.log)

All bounds condition on the displayed quadratic forms, the radiation action and the expanding solution. They test two fixed ratios over continuous densities. They do not interpolate in composition. E=e_L+e_R, f=e_R/E. H is the hub rate and m=√s. The limits below use the rounded p in the protocol as an exact decimal.

| f | First det S₀ zero in E/p | H/m | First det G zero in E/p | H/m | Maximum positive C_L before first zero |
|---|---|---|---|---|---|
| exact witness ≈ .991396911 | [803.22160,803.22219] | [.4866670,.4866672] | [2644.8249,2644.8264] | [.7420386,.7420388] | [1.13771,1.139] |
| 27/32 | [42.17760,42.17768] | [.1866414,.1866416] | [2432.91844,2432.91983] | [.7614227,.7614229] | [.49734,.499] |

The lower bounds on the maxima are interior evaluations near E/p=10.36560 and 2.17588, respectively. These bound the positive peak, not the maximum magnitude. C_L has already become negative at both kinetic boundaries. In the first row at the witness H/m=.005148, C_L=.023486, C_R=−.00023124, and the gravity scalar squared speeds are .976424 and .999929 in hub units. At 1000 times the reference loading C_L≈1.137 while the slower gravitational scalar is already down to speed² .0748. A common light speed is absent. See [finite probes](scan.log).

## Reproducing the enclosures

1. Use d=y_R−1≥0, u=y_L=1+zd, v=1+d, λ=e_L/e_R and X=x/d=c[z(1+u+u²)+1+v+v²]. Divide the loading equation by d. Solve (u²−λv²)X+3(zu³−λv³)=0 on each closed box, including the regular d=0 limit. Twelve midpoint Newton steps propose a center. Arb at 128 bits checks strict inclusion of the interval Newton image, positive derivative and u>.8. All interval evaluations include the uncertainty in p and the ratio. Root uniqueness joins the boxes. Indeed for d>0 the derivative in z equals 2ux+u²[12u−9+3c(u²−λv²)]. Here v≤7, λ≤5/27, c<.009, u>.8 and x≥−c, so this is positive throughout that half-line. At d=0 the equation is linear.
2. With tᵢ=(x+3yᵢ(yᵢ−1))/d use Jᵢ=6yᵢ−3+2dtᵢ/yᵢ and bᵢ=3c yᵢ²/Jᵢ. Then g=−x′/x=4Σ bᵢtᵢ/[X(1+Σ bᵢ)], D=x(g/2−1), wᵢ=1+d(gX−4tᵢ)/(yᵢJᵢ), Lᵢ=3tᵢ/X and Cᵢ=2+(2−g)/wᵢ. Check J,w,L,X,g,κ positive and 4t_R>gX. Thus v decreases along expansion and E/p=d v² t_R(1+λ) and H increase with d. At d=0 use continuity for ratios only.
3. Check the first minor and determinant of symmetric G, S₀ and S₁. K and C are positive diagonal plus positive rank one. For C⁻¹ write diag(R)−hOOᵀ with Rᵢ=4wᵢ/[yᵢ²(κᵢ+2Lᵢ)], Oᵢ=Rᵢyᵢ² and h=3c/(4+3c YᵀO). Cancel the large terms in diag(b²R)−diag(w(2L−3)) before evaluating. Each becomes w[9+(2D/y)(3−2L)]/(κ+2L). This matters for narrow enclosures. Positivity of S₀,S₁,C⁻¹ implies positivity for every real q. The transverse sector needs only the positive kinetic shares, scales and lapses.
4. Bisection of d in [0,6] locates an opposite-sign bracket for each determinant. Subdivision covers the entire interval to the lower kinetic endpoint for both signs and through the upper kinetic endpoint for the other minors and peak bound. A second cover checks G to the lower gradient endpoint. Lines labeled edge 3 and edge 1 refer to det S₀ and det G. Endpoint signs prove existence by continuity. No assumption of a single crossing is needed. The counts 4270 and 5718 include subdivisions. The kinetic boundary is the infimum over q approaching zero. At exact semidefinite S₀ and positive S₁ every finite q>0 still passes. The gradient boundary later concerns only the principal symbol. No assertion about recovered finite-q positivity beyond the first boundary is required.

## A regular Hamiltonian test at the apparent pole

There is a stronger statement than a singular reduced Lagrangian suggests. Let v=(ḋ,Ů), a=(Z,ξ), and write the quadratic terms as vᵀP v+2vᵀR a+aᵀDₐ a. Terms linear in these variables with coefficients depending on positions shift the sources in the following equations. The half-momentum and auxiliary stationarity equations have symmetric bordered matrix

    [ P   R  ]
    [ Rᵀ  Dₐ ].

This is precisely the full matrix of inertia (6,2) in the [derivation](scalar.md). Even at det S=0 the first two momentum equations determine Z by diag(y), then the Ů equations can be solved by diag(Pᵤ). The ξ equations have remaining matrix K/4, and the Z equations determine ḋ. No division by det S occurs. The canonical system at fixed nonzero comoving k is locally regular so long as the background and these pivots are regular. The momentum Hessian is proportional to the upper block of the inverse bordered matrix. It is allowed to pass through zero. Energy in this expanding system depends on the time-dependent choice of canonical variables. This does not remove the sign change or prove bounded perturbations.

[phase.py](phase.py) follows a numerical example at B⁻⁴=100000. At q/m≈.08520904 (H/m≈.511295) the auxiliary determinant crosses zero, while the normalized bordered determinant stays near 1.8081×10⁹. The lowest momentum eigenvalue passes through zero continuously. Thus the first boundary is a failure of a positive-kinetic criterion in this chart. The later negative squared characteristic entails a formal high-frequency gradient instability of the equations. At B⁻⁴=10⁶ and q/m=100 the smallest finite restoring ratio is −.00238 versus principal −.00224. Even here one needs the evolving mode and a physical cutoff. The flat weak benchmark's conditional ceiling 425 μ is about 117 m, with no demonstrated lower guarantee on the cosmological branch. The negative low-q restoring ratios in the [grid](scan.log) deserve a retarded evolution test even inside the sign window.
