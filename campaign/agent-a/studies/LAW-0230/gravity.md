# A universal charge with different local forces

[Initial plan](plan.md) · [Comparison added after review](review-plan.md) · [Lean](Tree.lean) · [Null metric check](metric.py) · [Algebraic calibration](fit.py) · [Force calculations](field.py)

## A specific covariant rival

The earlier [linear source](../LAW-0229/action.md) could be an improvement with zero integrated energy. Here two independent matter systems carry actual translation charges. Test whether that extra information forces one gravitational readout. Use a known class of tree-linked metrics as a counterexample. See [multi-spin-two theories and their cubic interactions](https://arxiv.org/abs/1709.05128) and [mass eigenstates and matter coupling](https://arxiv.org/abs/1409.3146). The action family is established. The paired calibration, independent site assignment, pulse and source tests below are our proposals. No observation establishes extra metrics.

In 3+1 dimensions, signature −+++, c=ℏ=1, use external mass unit μ. Write metric sites L,C,R with positive Einstein kinetic shares π=(p,r,p), r=1−2p. Let M²=1/(8πG_N) where π in this denominator is the circular constant. For each outer site i define Sᵢ=√(gᵢ⁻¹g_C) on the branch through the identity. Use

    I = (M²/2) Σ πᵢ ∫√−gᵢ Rᵢ
        − M² ps Σ_outer ∫√−gᵢ [tr Sᵢ−3−det Sᵢ]
        + I_A[g_L,ψ_A] + I_B[g_j,ψ_B].

The second sum is over two links, with squared mass s>0. Take j=L or R. Each matter system sees just one metric. No direct interaction couples the two matter systems. They can be equal copies of a minimally coupled massive scalar and Maxwell field with actions −∫√−g[(∇ψ)²/2+m²ψ²/2+F²/4]. Each stress is obtained by metric variation. Lumped beam sources below are the null-dust limit. Vacuum terms are chosen for a common flat solution. Detectors and pumps must be counted with the sector in which they are installed. Exchange of labels, clocks or work between sectors is an additional physical interaction. No generally valid coupling of the same apparatus to several metrics is assumed.

**Two readings of energy.** In the common asymptotic frame, measure the incoming four-vector by closing the matter momentum balance on an enclosing surface, including outbound flux. For a finite null pulse with Tᵤᵤ=ρ(u,X) independent of v the conserved null momentum in the chosen normalization is ∫ρ du d²X on a v cut. A direction-resolving absorber may read the same charge in a matched preparation. Recoil must include the absorber. A nondestructive measurement of the whole wave and an independent perfect coherence measurement on the same trial are not presumed. A second reading uses the coefficient of the massless gravitational pole or the distant transverse flux below. Equality of these two charges holds in the model for both placements of B. The derivative pulse readout is a third observable.

## Exact nonlinear sector with finite sources

Set gᵢ=−2du dv+dX²+Hᵢ(u,X)du². Profiles may have arbitrary smooth finite transverse and u support in the *source*. Logarithmic fields need not be compact. Co-directed beams only. Vary the unrestricted action before substituting. For a link i to C the two mixed-index potential variations entering the metric equations are

    Vᵢ=(tr Sᵢ−3)1−Sᵢ,         V_C=Sᵢ/det Sᵢ−1.

These follow from δ tr √A=tr(S⁻¹δA)/2 and √−gᵢ det Sᵢ=√−g_C. Here N=gᵢ⁻¹g_C−1 has N²=0, so Sᵢ=1+N/2 exactly. After lowering indices the only contributions are ±(Hᵢ−H_C)/2 in uu. The full Einstein tensor is −Δ⊥Hᵢ/2 in uu. Each null source separately has zero covariant divergence. [SymPy](metric.log) checks all components for arbitrary smooth functions. The reduced field equation is therefore exact for this ansatz,

    [−Π Δ⊥ + L] H = 2 ρ/M²,
    Π=diag(p,r,p),   L=ps [[1,−1,0],[−1,2,−1],[0,−1,1]].

In particular −Δ⊥ΣπᵢHᵢ=2Σρᵢ/M². Integrating the outward gradient on any enclosing circle counts the total flux, independent of routing. A finite observer normally sees one Hᵢ. Recovering the weighted sum at finite radius would require access to other sites. At large clearance the decaying massive terms drop out of each. There is no metric-independent way to assume this clearance without calibration.

The equations solve a self-gravitating beam, including co-propagating supports described by the same dust. The deflection is a first-order reading of a counterpropagating test ray on this exact background. A collision of two finite opposing beams would leave the ansatz. The matter pulses and dynamic work experiment below are perturbations around the flat solution, distinct from the exact co-directed solution.

## Modes and residue sum rules

Set h_L=H+r e+o, h_C=H−(1−r)e, h_R=H+r e−o. In each transverse traceless polarization the kinetic weights are 1, 1−r and r(1−r). The potential is proportional to s(1−r)(o²+e²). Thus the massive squared eigenvalues are s and t=s/r. [Lean](Tree.lean) verifies these identities, the projected common equation and residue relations. With q>0 a squared Euclidean or transverse momentum, put A=t/(t−s), B=s/(t−s). The propagators in units of the massless residue are

    D_LL=D_RR=1/q+A/(q+s)+B/(q+t),
    D_LR=1/q−A/(q+s)+B/(q+t)=st/[q(q+s)(q+t)].

Both individual spectral matrices are positive semidefinite. The negative cross residue comes from odd parity. **All species see the same zero-momentum charge**, lim qDᵢⱼ=1. The raw cross transfer at q=1 is .864966 times the massless amplitude, versus 9.01491 on the same leaf. The cross falls as q⁻³.

Two sum rules explain why this particular mixed signal is so constrained. For any finite connected positive tree, expand (qΠ+L)⁻¹ in inverse q. Off diagonal the first coefficient vanishes by locality of the site kinetic terms. Between nonadjacent sites the second vanishes because there is no direct edge. With only two contributing massive poles their cross residues u,v therefore obey 1+u+v=0 and su+tv=0. They **must** be −A,B. Adjacent sites generally have a nonzero second coefficient. Extra unresolved poles free the two residues. For a path length ℓ the first nonzero term is of order q^(−ℓ−1), as at least ℓ off-diagonal steps are needed. All leading shortest-path contributions have the same sign.

For positive source on one site the inverse has positive entries. At a negative minimum of the solution the diagonal q term is negative and the Laplacian term nonpositive, impossible. A zero minimum propagates to every neighbor, also impossible. The maximum occurs at the source. This proves a Euclidean ordering. It alone does not order all forces in real space.

## A null test and a traceful test

For a positive point source write k(z)=z K₁(z). The normalized transverse kick at separation b is 1±A k(b√s)+B k(b√t), using plus on the same leaf. The mixed value is strictly between zero and one for all b>0. Indeed k(b√s)=∫₀^∞exp(−v−b²s/(4v))dv. Hence 1−k is increasing and strictly concave in s from zero. Its ratio to s decreases, which proves the lower bound. Monotonicity of k gives the upper bound. The [Lean comparison](Tree.lean) takes these kernel facts as premises. A uniform disk of radius b/4 multiplies each massive term by 2I₁(mb/4)/(mb/4) outside the disk, by angular integration. Each row uses a fresh geometry.

| μb | Light, same | Light, opposite | Light, opposite disk | Slow bodies, opposite |
|---:|---:|---:|---:|---:|
| .1 | 102.876 | .03113 | .03105 | −.32512 |
| .5 | 37.970 | .44165 | .43555 | .03406 |
| 1 | 8.839 | .82115 | .80954 | .60708 |
| 2 | 1.277 | .98931 | .98553 | .96833 |
| 4 | 1.00026 | .999982 | .999939 | .999925 |

All values divide by the corresponding massless prediction, with common Newton normalization. For conserved static nonrelativistic sources, the massless tensor contracts T·T′−TT′/2 while each linear massive tensor contracts T·T′−TT′/3. The ratio is 4/3 for rest densities and 1 if either source is traceless. The ordinary three-space static force thus replaces k by (4/3)(1+z)exp(−z). In the opposite case it tends to −1/3 at short distance. Its derivative is positive since As=Bt and √s<√t. Arb brackets the only linear zero at μb≈.47375313. This is a formal prediction of **unscreened linear exchange**. Nonlinear screening can change it. See [Vainshtein review](https://arxiv.org/abs/1304.7240). No physical repulsion claim follows.

**Scale failure.** At the inherited G_N μ²=3.39927, M√p/μ=.010065 and √s/(M√p)≈361. Even a nominal massive-gravity scale (sM√p)^(1/3) is only .510 μ. These masses are above the small kinetic scale itself. There is no justified weak quantum expansion for the fitted pulses at that normalization. The nominal estimate is a warning, not a derived cutoff for this multimetric theory. At G_N μ²=10⁻¹² the same dimensionless ratios can be studied with M√p/μ≈18557 and the nominal scale ≈62.5 μ, at the cost of changing the normalization and weakening absolute signals. No observed G, μ, detector sensitivity or cosmological viability has been fitted.

## A finite-band rival

Split L into two sites of weight p/2 linked by a spring κ and leave its original link on the first. The graph stays a tree. Let z=qp/2 and D be the old D_LL. Eliminating the new site gives

    D₁₁=D/(1−Dz²/(κ+z)),  D₁₂=D₁₁ κ/(κ+z),
    D₂₂=1/(κ+z)+D₁₂ κ/(κ+z).

Since 1/q≤D≤1/(pq), the **relative error of D₂₂** can include q/κ, not just z/κ. For this particular leaf, D≥(q+s)⁻¹/p by the one-site Schur complement. Therefore 1/[(κ+z)D]≤p(q+s)/κ. Also Dz²/(κ+z)≤z/(2κ). For κ≥100 and 0<q≤100, the upward deviation of D₂₂ is ≤p(100+s)/κ+1.01·50p/(2κ), and its downward deviation ≤100p/κ. All three errors are bounded by 5·100p/(2κ). At κ=10⁴ the uniform bound is .000217, and the [181-point check](field.log) finds .00003051. Distinct sites can therefore masquerade as one on this Euclidean band. This control does not match unrestricted energy, thermal, time-domain or ultraviolet observations.
