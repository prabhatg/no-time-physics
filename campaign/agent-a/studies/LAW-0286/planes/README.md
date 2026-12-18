# Which volume terms actually cross the plane?

[Protocol](plan.md) · [Incidence and mass checks](incidence.py) · [Log](incidence.log) · [Review #610](https://github.com/prabhatg/no-time-physics/pull/610)

**Independent physical audit.** At the site mirror used in the separated tests, the bare action has no terms joining both open halves. The shared fermions on the plane matter. The full algebra allowing fixed-site insertions has a negative direction even for an isolated mass. This contact test and the strictly separated tests address different algebras.

## The actual cut

Use the [oriented action](../../LAW-0281/simplex/README.md) with weight exp(mΣ B + LV + KR), B=ψ̄ψ, real couplings and no external phases. The old sites are integer points of odd sum. Centers have integer coordinates of even sum or all half-integer coordinates. The eight old neighbors of a center at distance one form four opposite pairs. A facet chooses one from each. For each simplex there are five volume roots and thirty curvature choices. The enumeration uses the 24 centers modulo translations by twice each axis, their 384 facets and normal periods near each plane. The counts refer to one tangential repeat on the cover.

| Plane | Pure mirror preserves incidence | Simplices with strictly opposite tips or vertices | Center on plane with 1+3, 2+2, 3+1 strict tips |
|---|---|---:|---|
| x₄=0 | Yes | 0 | 0, 0, 0 |
| x₄=1/2 | No | 176 | 32, 48, 32 |
| x₄=1/4 | No | 184 | 0, 0, 0 |
| x₁+x₄=0 | Yes | 96 | 0, 0, 0 |

An integer center has only one chosen axial ray changing height. A half-integer center joins old sites on two adjacent integer layers. Thus at x₄=0 assign every simplex to its side including its fixed vertices. No full-dimensional simplex lies in the plane. The action is S₊+θS₊+mΣ_fixed B, with open-site masses in their corresponding halves. The direct strict cross coefficient is zero, with no positive or negative eigenvalues. In particular this applies to all volume and curvature terms including old roots. There is no independent bilinear hopping coupling in this action. Adding hopping on existing edges cannot create a strict crossing at this plane.

Pure axial reflection at height h preserves old sites only if 2h is an even integer. At 1/2 it interchanges integer types. A compensating spatial translation by one restores parity but squares to translation by two. On a torus of side N congruent to 2 modulo 4 a spatial shift by N/2 gives an involution, moving the plane sites. It changes the reflected observables. At 1/4 a reflected old site does not even have integral height. These cuts give no ordinary axial reflected coefficient inertia. The half-plane count was initially attached to the quarter plane through a doubled-coordinate conversion error. The script now uses heights 0, 1 and 1/2 in doubled units.

The reflection (x₁,x₄)↦(−x₄,−x₁) is a true long-link mirror. Every straddler has its center and two old tips on the plane and one reflected pair of old tips. For a volume rooted at a fixed vertex the Grassmann degrees in negative, fixed and positive regions are (1,6,1). Roots off the plane give (4,3,1) or (1,3,4). For a fixed curvature root either, both or neither strict vertex can belong to the two f factors. The remaining triangle still contains the other sites. The log gives all degree counts. A crossing long link has its own transport, so a tensor product of disjoint strict bivectors would omit both boundary factors and transport. A global two-half test additionally requires compatible seams.

## Reflection and anticommutation

For unit normal n put Γ=γ(n), R=I−2nnᵀ. Reverse the order of Grassmann products, conjugate scalars, exchange ψ and ψ̄ with Γ, and evaluate link functions on the reflected transports conjugated by Γ. More explicitly the generator images are (ψ̄'Γ)ᵀ and (Γψ')ᵀ, with primes denoting reflected sites. A link entry maps to the complex conjugate entry of ΓU'Γ. The forward bilinear becomes ψ̄'ⱼ U'† ΓγₐΓ ψ'ᵢ. Since ΓγₐΓ=−Σ R_ab γ_b, exchanging forward and reverse in the difference yields f↦Rf'. The real triangle components transform by R on both indices. The internal epsilon sign cancels the spatial orientation sign in both interactions. B is invariant up to site reflection.

Even f factors commute. To group the individual odd generators in negative, fixed, positive order multiply by (−1) raised to the inversion count of their side labels. A reversal of a distinct-side pair changes this sign as well as the explicit minus in f. The script checks this interchange on the first spoke of each applicable representative. Reordering signs depend on the chosen monomial order. They are not an inertia calculation for a hypothetical boundary transfer. The real antisymmetric wedge test alone therefore does not prove a failure for every observable algebra.

## Fixed-site test with all other fermions saturated

Take an actual involution splitting the sites into exchanged pairs and fixed sites, with at least one fixed site z. For an even periodic axial box include both fixed planes. Assume distinct endpoints on each f edge. In the **closed** half algebra take

    D = ∏_{x strictly positive} B_x⁴/24 × ∏_{x fixed, x≠z} B_x²,
    O_j = D B_z^j,    0 ≤ j ≤ 4.

The product θD D contains the top monomial at every site except z, with a positive factor 24 per other fixed site in the convention ∫ B⁴/24=1. All open-site interactions vanish. Even boundary-rooted curvature terms using a triangle across the cut vanish because each f uses two distinct sites. Ordinary distinct-site bilinear hopping would also vanish. Haar integration of the remaining constant gives one. This calculation assumes the specified action without an extra determinant or pure gauge term.

The resulting unnormalized Gram is a positive multiple of G_ij = (d/dm)^(i+j) m⁴. The anti-diagonal entries are 24 and entries beyond them vanish. Its determinant is 24⁵ at every real m. At zero it equals 24 times the reversal matrix, so continuity gives inertia **(3,2,0)** at every m. For m≠0 already the first two rows and columns have determinant −4m⁶. Dividing by a nonzero real partition leaves an indefinite matrix, interchanging the counts if negative. This obstruction uses fixed-plane contacts, high-degree operators and a specified reflection. Strictly interior tests cannot insert D. Their negative results require independent proofs.

Run **bash replay.sh** here with Python, SymPy and Z3. The exact script checks local incidence, signs and mass determinants, with five UNSAT and one SAT parity checks. The reflection and saturation arguments are analytical. No general diagonal transfer inertia or physical continuum exclusion is asserted.
