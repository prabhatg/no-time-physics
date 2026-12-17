# Physical scalar action at a moving center

[Question](plan.md) · [Component tests](jacobi.py) · [Results](jacobi.log) · [Lean](Central.lean) · [Dense rival](../LAW-0235/escape/README.md)

## Model and limit

Use the [original action](../LAW-0230/gravity.md), signature −+++, m=1 in derivatives, M² an overall factor. A leaf sees a metric g with Einstein weight p, its own conserved matter and the potential tr S−3−det S with S²=g⁻¹f. The dynamical hub f has weight r=1−2p. Put c=p/r. Take a smooth, parity-even, spherical center with positive, invertible aligned roots. In hub orthonormal coordinates at that event the leaf coframe is diag(n,y,y,y), S=diag(1/n,1/y,1/y,1/y), w=n/y. These values and the curvatures may vary in time. No spatial homogeneity is imposed away from this event.

Use a short-wave expansion at fixed smooth background and finite nonzero matter kinetic coefficients. This is a principal action, not the full finite-wavelength spectrum. Terms with one derivative on canonically normalized fluctuations are lower order than two-derivative terms unless a principal kinetic coefficient vanishes. The curvature contribution below must be retained because the longitudinal displacement already contains a derivative. Compare [covariant Stückelberg expansion](https://arxiv.org/abs/1409.3074) and the [independent homogeneous ADM calculation](../LAW-0233/scalar.md).

## Why a moving shift does not introduce a new kinetic term here

Restore a separate pullback of the hub **inside each interaction only**. In the leaf equation div S=d tr S follows from separate conservation. In symmetric frames, taking one trace of the torsion equation for the pulled hub frame in the leaf connection contracts the difference of spin connections with the invertible hub coframe. The other possible contraction, against the symmetric root, vanishes by antisymmetry. The traced difference is thus zero. At a rotation-invariant point the only parity-even difference is a boost proportional to δᵢⱼ along spatial directions. Its trace fixes that coefficient to zero. Equivalently, in the [moving Fermi expansion](../LAW-0235/escape/README.md) the mixed derivative j cancels the spatial rate by j=−ḃ. Derivatives of the connection difference need not vanish.

Move the image point by the hub exponential map with tangent ξᵃ=Aᵃ+∂ᵃ_g π in aligned frame indices. Parallel transport the image coframe back along that geodesic. The first variation is D_f ξ, equal here to D_g ξ. The scalar part is a symmetric Hessian. The second variation is the geodesic deviation term Rᵃ_bcd ξᵇξᶜ Fᵈ_μ for hub coframe F. This follows by commuting the variation and base derivatives on the geodesic family. The determinant is a pulled volume and integrates to a boundary. The trace is linear in the transported coframe before solving the auxiliary Lorentz rotation. Restoring frame symmetry at quadratic order therefore adds a square of the **antisymmetric** first variation. Its scalar part is zero at this point. Away from the center this argument can fail.

With a=1/n, b=1/y, the auxiliary boost square has coefficient a+b, and the rotation square has coefficient −2b before the action sign. Elimination gives the vector principal term

    p n y³/2 [Σ F₀ᵢ²/(a+b) − Σ_{i<j} Fᵢⱼ²/(2b)],    F_ab=∂_a A_b−∂_b A_a

in leaf derivatives. Use the redundant split of ξ to take A spatially transverse. A₀ then has an invertible elliptic block for nonzero spatial momentum. The two transverse modes have speed squared w(1+w)/2 in hub units. Metric–vector terms carry at most one derivative. In the decomposition where the hub perturbation multiplies its pulled frame, the leading scalar–metric term comes from varying that frame and evaluating the metric at the moved point.

## Removing metric constraints without a division by frequency

Let E be the linearized Einstein tensor in orthonormal coordinates, so E(ηπ)=(η□−∂∂)π. Write h_i for leaf perturbations and h for the hub. Indices in contractions use the corresponding orthonormal frame. Suppress the positive common M². The Einstein terms are −p n y³ h_i:E_g(h_i)/4 per leaf and −r h:E_f(h)/4 at the hub. The principal mixing on each edge is

    −p n y³ h_i:E_g(ηπ_i)/2 + p h:E_f(B_i π_i)/2,
    B_i=y_i²[η+2(1−w_i)u⊗u],

where u is the unit time covector. For the first term vary the inverse leaf frame times its volume. For the second, the derivative of the pullback and evaluation of the hub field at the displaced point give, with a commuting derivative covector k,

    J=n y³ [ηS(kᵀηSk)−(Sk)(Sk)ᵀ]=E_f(Bπ)/π.

The [symbolic calculation](jacobi.py) checks all components and kᵀηJ=0. This source includes the mixed time-space components. Omitting the shift would change the answer.

Complete the squares by using h_i+ηπ_i and h−cΣB_i π_i as the new metric variables. The shifts are algebraic and invertible. The residual quadratic terms are p n y³ ηπ_i:E_g(ηπ_i)/4 and pc Σ B_iπ_i:E_f(B_jπ_j)/4. The remaining metric actions are free Einstein principal blocks. In a spatial scalar gauge the lapse enforces the spatial scalar curvature constraint (proportional to q² times the transverse spatial trace), and the scalar shift enforces its time derivative. The vector shifts constrain the spatial vectors. Equivalently quotient the gauge kernel and solve the Einstein constraints on nonzero spatial modes. Only two transverse tensor polarizations per site remain. The completion used no inverse light-cone polynomial, and no propagating tensor was removed at a resonance.

## Curvature, matter and the final pencil

Put X=G_f(u,u), D=Ric_f(u,u) in units m². Isotropy gives R₀ᵢ₀ᵢ=D/3 and Rᵢⱼᵢⱼ=X/3 for distinct spatial indices. The Jacobi term contributes p n y³ Σ_a ηᵃᵃ S_a R_abac ξᵇξᶜ/2, namely

    p/2 [(y²D/n) π̇²+(2nX−yD)|∇π|²/3].

Combining with the metric squares gives the physical two-scalar term in hub proper coordinates

    p/4 [π̇ᵀKπ̇−Σ_j ∂_jπᵀG∂_jπ],
    K_ij=δij y_i²(3+2D/y_i)/w_i + 3c Y_iY_j,
    G_ij=δij y_i²w_i[3−(4X−2D/w_i)/(3y_i)]+cY_iY_j(2w_i+2w_j−1),
    Y_i=y_i²,   X=c Σ(y_i³−1),   2D=X+6c−3c Σ n_i y_i².

These are exactly the matrices previously inferred from central trace partials. The positive normalization now follows from the action. The component check rebuilds all eight partials independently and reproduces the negative determinant of G in two high-strain central examples. The [algebraic bound](../LAW-0235/moving.md) and [replayed exclusions](scale.log) imply (ρ_i−3P_i)/(pM²m²)<15.375 if K and G are positive definite. It is a sufficient exclusion, with no sharpness claim.

For minimally coupled scalar fluid P(X_m), X_m=−(∂φ)²/2, use its own leaf variables. Its principal action for fluctuation σ is

    n y³/2 [(P_X+2X_m P_XX) σ̇²/n² − P_X |∇σ|²/y²].

There is no pullback in that matter action. Its metric mixing has at most one derivative, including after the algebraic shift. Sound therefore contributes speed squared w² P_X/(P_X+2X_m P_XX). The direct sum holds even at coincident roots. The script checks a coincident principal-block normalization as an algebraic control, without asserting a dense Minkowski solution. Lower derivative terms can split a degeneracy at finite frequency. A cold source requires wavelengths shorter than the local Jeans length as well as the variation length. The vanishing-enthalpy surface, nonminimal derivatives, multi-metric matter, singular roots and degenerate principal blocks require separate calculations.

This gives 6 tensor, 4 vector and 2 longitudinal gravity polarizations at a regular point, plus one sound mode for each regular scalar fluid. Positive principal energy alone cannot prove global stability. The reduction is analytical, supported by component algebra and scalar Lean identities. Its geometric premises and separation of physical scales are outside the kernel.
