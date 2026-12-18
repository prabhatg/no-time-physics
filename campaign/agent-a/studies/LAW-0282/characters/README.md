# What symmetry can decide about the quadratic kernel

For a symmetric strain h on V=ℝ⁴ with invariant inner product, write U=Sym² V and W=Sym² U. At zero momentum the quadratic form belongs to W. At order q² it belongs to W⊗U since qᵢqⱼ is symmetric. This assumes a local expansion at q=0 and a single strain field. For a basis of several sites per cell, apply it to a covariant acoustic combination after resolving internal modes. A finite-group average projects onto invariants by reindexing the sum. Its trace is the invariant dimension.

| point action | order | uniform | two derivatives | harmonic dimensions at degrees 2, 4, 6 |
|---|---:|---:|---:|---:|
| signed permutations B₄ |384|3|9|0,1,1|
| 24-cell W(F₄) |1152|2|5|0,0,1|
| projected Freudenthal W(A₄) × C₂ |240|3|11|0,1,1|
| orthogonal coordinate Freudenthal S₄ × C₂ |48|7|38|1,3,4|
| O(4), pair contractions |continuous|2|4|0,0,0|

**Proof boundary.** Point.lean proves the rational character identity given the Newton expressions and all four finite double character sums from compressed cycle data by kernel reduction. No native evaluation axiom enters. The identification of those lists with the matrix groups and the trace projection argument are mathematical steps below, independently checked by full enumeration in scan.py. The harmonic counts are exact integer computations using complete symmetric polynomials, subtracting the dimension two degrees lower for multiples of q². Restricting to proper transformations changes the last two finite rows' kinetic counts to 13 and 50. Both F₄ counts persist. These counts assume the stated point action really preserves the dynamics and the state.

## The lists used by Lean

Set t=tr g, s=tr(g²), d=det g. Then u=χ_U=(t²+s)/2 and w=χ_W=(u²+χ_U(g²))/2. Reciprocal orthogonal eigenvalues give e₃=d t. Newton's identities reduce w to su+d(t²−1). The summand in Lean stores (1,16w,128uw) using T=2t and S=2s.

* Signed permutations have cycle types 1⁴, 2 1², 2², 3 1, 4 with multiplicities 1,6,3,8,6. Trace counts signed fixed points. Squaring gives one for each fixed point and twice the sign product for each transposition. The determinant multiplies permutation parity by all signs.
* The F₄ long roots L are ±eᵢ±eⱼ for i<j. Short roots are the eight signed axes and sixteen half-sign vectors. Orthogonality forbids mixing the two short types among columns. Besides signed permutations there are half-Hadamards. Write these as diag(a,b,c,d')H with diagonal of H equal to +1/2. Diagonal sign conjugation fixes the first row to positive with eight preimages. Each further row splits the columns into two pairs, with sign fixed by its diagonal. Orthogonality demands the three distinct splits in one of six orders. For σᵢⱼ=4HᵢⱼHⱼᵢ off diagonal, one order gives all positive and det H=−1, three give positive only on one perfect matching and det H=+1, two give all negative and det H=+1. Thus T is the sum of row signs and S=2+Σᵢ<ⱼ σᵢⱼ aᵢaⱼ. Summing all signs makes the three matchings equivalent. The enumeration checks every matrix on both shells and regenerates the identical set by root reflections.
* A₄ here denotes a root system. W(A₄)=S₅ permutes the five projected axes vᵢ with sum zero. In the first four coordinates the Gram matrix is δᵢⱼ−1/5. Freudenthal simplices are partial sums around a cycle of the five increments, with the fifth closing the cycle. Cyclic rotation translates the simplex, so all permutations act. Edges are all nonempty proper subset sums. Their shortest shell in this metric is ±vᵢ, which forces a common sign by pairwise inner products. Subtract one from the number of fixed points for t and do the same after squaring for s. The seven cycle multiplicities are 1,10,15,20,20,30,24. Central inversion doubles the even-rank sums.
* In the equal orthogonal coordinate metric of the 36 versus 4 fourth-moment test, the shortest edges are only ±eᵢ. Signed permutations must preserve the sums eᵢ+eⱼ, forcing a common sign. This leaves S₄ × C₂. A metric-independent combinatorial action can still enjoy the larger abstract symmetry. One must identify the physical metric before comparing directional averages.

## An explicit test for the fifth coefficient

The long-root quartic is 12(q²)². The harmonic sextic H₆=Σᵣ∈L(r·q)⁶−15(q²)³ is nonzero. Its Laplacian vanishes by the quartic identity. For the short shell the corresponding harmonic part is −H₆/8. Normalizing long roots to unit length gives +H₆/8, so equal weights on the two unit shells cancel. Actual kinetic weights require dynamics.

Use coefficients A,B,C,D,E in order on the following five polynomials

    q² tr(h²),  q²(tr h)²,  qᵀh²q,  (qᵀhq)tr h,  H₆(q,q,h,h).

The last symbol contracts the fully symmetric sextic tensor with two vectors and two matrices. Explicitly it is

    Σᵣ∈L(r·q)²(rᵀhr)² − q²[(tr h)²+2 tr(h²)] −4(qᵀhq)tr h −8qᵀh²q.

Divide responses by q² tr(h²). Nine probes in scan.py give rank five over ℚ, so these invariants span the entire F₄ answer. With q=e₄, shear h₁₂=h₂₁=1 gives A−2E while h₁₁=−h₂₂=1 gives A+2E. Thus **E=(plus−cross)/4** in this normalization. The same zero-momentum shear test must agree under F₄. A nonzero measured kinetic difference rules out exact linearized gauge invariance in this basis. Positive values of both probes can accommodate splitting.

Indeed for p=q aᵀ+a qᵀ require K(q,2h+p)−K(q,2h−p)=0. The four momenta, four basis a and ten basis h give 160 necessary homogeneous linear equations of rank four. Z3 certifies that every solution has (A,B,C,D,E)=A(1,−1,−2,2,0). Direct substitution cancels the mixed terms for arbitrary q,a,h. E=0 by itself is insufficient. These are constraints on coefficients, with no measurement of the interacting action in this calculation. A degree-six harmonic in four Euclidean dimensions need not project to a pure sky multipole six on a spatial slice. For example H₆ restricted to three coordinates has nonzero spherical average since its long-root sixth moment averages to (12·8+12)/7, differing from 15. Propagation, polarization and the physical slice must be specified.

Run `bash replay.sh` with Lean and Mathlib as in the parent directory, Python, NumPy, SymPy and z3-solver. `--skip-lean` omits only the Lean check.

## Post hoc comparison with the coned calculation

After freezing the symmetry test, apply its nine rows to the exact vectors in ../d4.log. match.py checks the two-dimensional uniform subspace and all nine kinetic components, including overdetermining rows. match.log prints the unique coordinates. At zero coupling, the endpoint source gives (−40,1004,−160,1968,20), the midpoint (0,512,0,1024,0). In all six tabulated contributions C=4A and E=−A/2. Within this truncation a nonzero vector of this form cannot itself be the Fierz–Pauli quadratic form. The fit uses connected covariance slopes. Testing an inverse propagator requires an additional inversion. For an invertible isotropic constant covariance M the inverse slope is −M⁻¹ K M⁻¹. The trace-free axis splitting then rescales by −1 divided by the square of the shear eigenvalue. If that eigenvalue vanishes, this inference fails. The comparison checks decomposition independently. It reuses the original slope data.
