# Two routes through the scalar pole

[Protocol](plan.md) · [Parent action and conventions](../LAW-0233/scalar.md) · [Hamiltonian](flow.py) · [Field equations](direct.py) · [Transfer](score.py) · [Results](score.log) · [High precision](taylor.py)

## Inputs

Use the [three Einstein terms and two square-root links](../LAW-0230/gravity.md), shares (p,1−2p,p), p=.0086543123993, c=p/(1−2p). Each outer metric carries a separate shift-symmetric scalar with P proportional to X². Units of mass m=√s, densities M²m², signature −+++, 3+1 dimensions, flat homogeneous slices, expanding branch and Fourier mode along z. Consider a linear initial value problem. There is no external current after the preparation. The mode already extends over the slice. No causal laboratory preparation of a whole superhorizon crest is assumed.

Write N=ln B with B normalized to one at the midpoint, dot for hub proper time, prime for d/dN, q=k/B. Each leaf has ratio y, lapse n=y+y′, w=n/y, scale a=By, F=H/y, H=Ḃ/B. R here means ρ/p, not the scalar curvature. Set Yᵢ=yᵢ² and

    x=3H²=c Σ(y³−1)=R y²+3y−3y²,    R=e/(p y⁴),    e′=−4e
    Jᵢ=6yᵢ−3+2yᵢRᵢ,    K=diag(y²J)+3c YYᵀ.

The shared background solver applies Newton steps with a rank-one Jacobian update and checks the residual. A scale tag of 50 selects the 5/27 ratio at central E/p=50. Other tags are the parent reference's radiation multiplier at N=0. All histories run from −ln(2)/4 to +ln(2)/4, a fourfold decrease in E. The reference crossing therefore goes from E/p≈1848.14 to 462.04. The second crossing goes from 100 to 25.

## Route 1 · Canonical evolution from the action

Use the full quadratic variation printed in the [parent](../LAW-0233/scalar.md). In hub spatially flat gauge the two longitudinal strains are d, the transverse log perturbations Fξ, the scalar fields perturb by (U+ξ)/a, and b is the shift divergence. Write Q=(d,U) in leaf pairs and A=α−ξ̇/n where α is the fractional lapse. Substitute this change into the action before any elimination. In the symmetric raw form M with ordering (Q̇,ξ̇,Q,ξ,A,b,α₀,b₀) the ξ̇ rows contain only Q,ξ. Their ξ block is symmetric. Integrate them by parts, including derivatives of the background at fixed k. In particular subtract

    M[ξ̇,Q]ᵀ from M[Q̇,ξ],
    d M[ξ̇,Q]/dt from M[ξ,Q],
    d M[ξ̇,ξ]/dt from M[ξ,ξ].

The implementation uses complex-step differentiation with imaginary increment 10⁻²⁰ in N, no conjugation. Divide by p. Write the remaining form as zᵀCz+2zᵀWQ+QᵀVQ where z=(Q̇,ξ,A,b,α₀,b₀). Let E₄ select the first four rows. With half-momenta P conjugate to Q the stationary equations are

    Cz=E₄ᵀP−WQ,      Q̇=E₄z,      Ṗ=VQ+Wᵀz.
    ℋ=[(E₄ᵀP−WQ)ᵀ C⁻¹(E₄ᵀP−WQ)−QᵀVQ]/2.

This restores every position term omitted by the [inertia analysis](../LAW-0233/certificate.md). The velocity-only Lagrangian fails where the auxiliary submatrix loses invertibility. The complete matrix still has the nonzero pivots identified in the parent. In particular the upper block of C⁻¹ can have a zero eigenvalue without any divergent Hamiltonian coefficient. Both signs of the time step are tested. The externally parameterized evolution has no conserved positive energy inferred from this construction.

## Route 2 · Initial value equations in local variables

Independently of the action matrix, use the following variables and geometric identities. Define

    Δ=δρ_comoving/ρ=4(Ů/n−A),    s=(ḋ−b)/n+(k/a)²ξ,
    E=Ḟξ/n−F A,    λ=E+2R(ξ+U)/3,    V=3Fξ+d.

Here s is a shear variable, E is the transverse extrinsic perturbation and V the log volume perturbation. The relative d survives the common spatial coordinate change, evaluated with vanishing hub perturbation. Changing the proper-time slice by T sends ξ to ξ−T and (ḋ−b)/n to (ḋ−b)/n+(k/a)²T. The radiation perturbation in an arbitrary slice includes −4F(ξ+U). Removing it gives Δ. The directly observed pressure perturbation on that slice is ρΔ/3. [Lean](Flow.lean) checks the cancellation algebra.

The leaf energy constraint reads 2Fs+6Fλ=RΔ−V/y. The momentum and hub constraints give

    b=b₀−2(1+w)q²λ,     α₀=(c/H) Σ y³λ,
    b₀=−3Hα₀−c/(2H) Σ y³V.

One more equation comes from the temporal component of div S_link=d tr S_link. In the leaf-normal frame the spatial divergence of the perturbed time column of the square root contributes w(b₀−b)/[y(1+w)]. Including expansion and shift terms gives

    3E+(ḋ−b)/n+F V+3Fα₀+(b+w b₀)/[y(1+w)]=0.

This is the key constraint. Put l=(RΔ−d/y)/(6F)−s/3. Substitution cancels the q²ξ pieces. The system for ξ uses exactly the gravitational kinetic matrix K of the parent.

    K ξ = 2 y³ [3l+s+F d−2R U−(2q²l+c Σ(y³d)/(2H))/y]
    λ=l−ξ/(2y),    A=[(1/n−1/y)ξ/2+2R U/3−λ]/F.

All vector products here are by component except the explicit matrix and sums. The remaining evolution needs no numerical background differentiation. Use Ḟ/n=−2R/3+(1/n−1/y)/2 and v=Δ/4+A. The spatial Einstein difference and conserved shift current give

    ḋ=n[s−(k/a)²ξ]+b,       Ů=n v,
    ṡ/n=−3Fs−(k/a)²A−d/y,
    Δ̇/n=4[(Ḟ/n)U+Fv]−4[s+(k/a)²U]/3.

For example, the charge perturbation in a coordinate cell is d+3Δ/4−3FU. Its time derivative equals b−n(k/a)²(ξ+U). This fixes the sign of the last term. To compare canonical transfer matrices recover

    P_d=−a³[E+F V+(−3F²+R/3−2/y+3)ξ/2],
    P_U=2a³R[Δ/4−F U+d/3].

A nonzero k and timelike matter are assumed throughout. These are independent reductions of the same classical equations with shared parameter values, not separate observational confirmations.

## Reading curvature

For a local unit observer and spatial axis j average Ric(u±j,u±j) over opposite light rays. Subtract the x average from the z average. Time-space flux and the common temporal component cancel. The resulting directional Ricci difference and electric Weyl difference are

    ℛ=R_zz−R_xx=−d/y,       ℰ=C_z0z0−C_x0x0=F s−ℛ/2.

The link spatial eigenvalue difference is −d/y in the chosen gauge. At first order velocities of the isotropic radiation produce no spatial stress difference. The spatial Gauss equation gives R_yzyz−R_yxyx=Fs. Subtracting the Ricci part yields the electric Weyl difference. These local frame observables vanish in the homogeneous background. A linear boost leaves the differences unchanged. The [curvature check](curvature.py) reconstructs ℛ directly from the ADM geometry as ġ/n+3Fg+(k/a)²(Fξ+α), where g=(ḋ−b)/n, by differentiating the canonical output maps along their flow. Optical shear, initial bundle size, observer normalization and detector orientation must be calibrated. This is local curvature, not a projected astronomical lensing map.

## A wavelength that cancels hidden initial density

Set d=U=s=0 initially and let either fractional comoving density be the seed. The hub shift simplifies to −3c Σ y³l. Let u=y_L, v=y_R, z=q² and D=det K. For the pure R seed,

    ḋ_L=−3c v³ l_R (D+6uv²z−4uvz²)/D.

For D>0 there is one positive zero z=(6uv²+√[(6uv²)²+16uvD])/(8uv). [Lean](Flow.lean) checks factorization and uniqueness. This cancellation is independent of the initial amplitude of that hidden density, conditional on vanishing other initial fields. It is one way to control a nuisance without postulating an empty hidden sector.

In the healthy comparison with central multiplier 1000, k/m=2.14248 at the chosen B normalization cancels the hidden contribution to the **initial** focusing slope. A unit visible seed gives dℛ_L/dN≈81.22. The hidden seed alone later gives ℛ_L≈−.19193 at the end. At k=1 and 3 the hidden initial derivatives are +4.921 and −19.541. This is an exploratory scale and time prediction. A free source of anisotropic stress, unknown initial shear, band averaging or an uncalibrated spatial scale can spoil it. A single L device cannot impose all the joint initial data.
