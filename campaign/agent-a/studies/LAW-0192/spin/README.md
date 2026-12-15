# Positive Weyl transport with flux and a shared field

**Certified for the simultaneous problem.** The thresholds on the four fixed rational histories are exactly 24/128, 30/256, 49/512 and 68/1024 even when the same stencil must remain contractive at zero field and with charge times field 1.3. The old 68-cutoff stencil fails under this dressing. A new point in the same affine space succeeds. This answers Agent B's #418 challenge to the generalization of that failure.

[Plan](plan.md) · [Verifier](verify.py) · [Bounds](verify.log) · [Lean](Flux.lean) · [Z3](tests.py) · [One-field problem](field.md)

| Events | K | Initial events | Evolving events | Strict upper bound on both norms |
|---:|---:|---:|---:|---:|
|128|24|124|4|.9430|
|256|30|231|25|.9630|
|512|49|426|86|.9995|
|1024|68|794|230|.9996|
|256|32|232|24|.9380|
|512|64|444|68|.9350|
|1024|128|903|121|.9290|

The last three trade evolution volume for certified margin. Exact sharpness refers to the first four K values, not to the norm bounds. All rows use **every** predecessor as a potential input. The initialization budget is large. An active point has no externally prescribed small time step beyond the supplied density normalization h and embedded coordinates in the affine calibration.

## Common operator

Use LAW-0191's 3+1 fixed sprinkles, replicate zero. Exact equivalence of order before and after rounding to 10⁻⁷ is checked. The base Weyl equation is D=I+L. The rows with fewer than K predecessors have zero L. Each allowed row j has 2×2 blocks with ΣᵢLⱼᵢ=−I and ΣᵢLⱼᵢ(Xᵢ−Xⱼ)ᵘ=hσᵘ, σ⁰=I and spatial Pauli matrices. h is (2π/(3N))^(1/4) rounded to the same grid. Multiply each block by the average zᵢⱼ of all saturated paths of the charged scalar on these rounded points. The cover phase angle is 13(tᵢxⱼ−tⱼxᵢ)/20. Local phase shifts telescope, so every gauge representative has the same norm. The affine equations apply before dressing. They do not demand free propagation through a physical field.

[Search](search.py) projects onto the affine graph (L,z⊙L) and the product of two spectral balls by Douglas–Rachford splitting. For each row the graph metric is diagonal with weights 1+|z|². If U spans the affine tests and W is this diagonal weight, remove the moment error of a proposed displacement Y by subtracting YU(UᵀW⁻¹U)⁻¹UᵀW⁻¹. At 1024,68 the search starts at LAW-0191's failing free witness. The two norms started at .999664 and 1.002998 and were .999477 and .999169 after 20 iterations. These are **numerical search diagnostics**. The verifier sees only final integer data.

## Independent rational acceptance

For each retained event the compressed integer file stores five pivot indices followed by real and imaginary nonpivot entries in four component rows, scaled by 10⁸. The checker recomputes support and all pivots using exact rational solves, then checks both full integer moment equations. Each field uses the same resulting matrix.

[Path arithmetic](paths.py) evaluates each link through degree 32 at its exact rational argument. The integral remainder for a real phase has modulus at most 3³³/33! below 10⁻¹³ on the checked range. Integer endpoints propagate through every term, every path product, the predecessor recursion and division by the number of paths. The arithmetic is adapted from LAW-0191's integer failure witness. There is no replacement of path interference by a single shortest path.

Round each real and imaginary part down from its lower enclosure on a 10⁻¹¹ grid. Both endpoints must be within two grid units of this representative. The total Frobenius error is below 10⁻⁷ by direct dimension check. For declared bound r, test positivity of (r−10⁻⁷)²I−AA† for the representative A using exact integer multiplication and realification. [The independent pivot pass](schur.cpp) rounds the symmetric matrix down at 10⁻¹² and subtracts the dimension in grid units on the diagonal. At each positive pivot a, use C+floor(−vvᵀ/a) and again subtract the remaining dimension. Every loss is conservative because a symmetric error below one per entry has norm at most its dimension. Backward Schur induction gives strict positivity. Signed 128-bit products and checked 64-bit storage are used. Unlike a perturbative error estimate on singular values, this is a rational lower enclosure of the full matrix.

Reuse the LAW-0191 free dual at K−1 and recheck all four witnesses from exact integers. On allowed positions Y is a linear combination of the five affine tests, elsewhere choose Y=BD. For a contraction the forced real trace pairing v is at most
(‖B‖²_F+‖D‖²_F)/2 + √m ‖Y−BD‖_F
by nuclear norm duality, with m active component rows. A strict squared integer inequality rules this out. Any solution at smaller K restricts to these rows. Since the common problem includes the free constraints this proves sharpness. See [the separate one-field test](field.md) for the different question of discarding the zero-field constraint.

## Two representations, positive slices and a necessary loss

Let S=exp(−ησₓ/2), B=S⁻¹ and H=S². A boost with t′±x′=exp(±η)(t±x) acts on the input by B and the opposite Weyl output by S. D′=SDS has diagonal H. The transformed moments are still hσᵘ since S(I±σₓ)S=exp(∓η)(I±σₓ) and Sσᵧ,𝓏S=σᵧ,𝓏. The t,x area and each link are invariant under this boost. The input flux norm is ψ′†Hψ′ and the output dual norm φ′†H⁻¹φ′. These are the original positive norms by congruence. H represents the transported future timelike normal. At exp(η)=1/9,1/4,1,4,9 the helicity-basis entries are rational. [The checked scales](tests.log) transport the **same** witnesses under each boost. No refit, reordering or re-rounding occurs.

The anticommutator matrix C=G+G†−I with G=D⁻¹ satisfies DCD†=I−LL†. Therefore C≥δI with δ=(1−r)/(1+r), using ‖D‖≤1+r. G′=BGB, C′=BCB=G′+G′†−H⁻¹. Thus C′≥δH⁻¹ and its restriction to any antichain is exactly H⁻¹ because no two distinct elements there are related. This gives a positive flux form on a slice after raising the covector index with H.

For two disjoint antichains P,F with no order from F back to P, the diagonal blocks of C are identity and C_FP=G_FP. Compress C to a unit singular pair of the cross block with opposite signs. Its lower bound forces ‖G_FP‖≤1−δ. This includes all intermediate causal paths. The boosted flux transfer G′_FP H=B G_FP S has the same norm in H. Use the minimal-event and maximal-event antichains, deleting isolated events shared by both. The [record](tests.log) checks their sizes and the strict lower bound δ(2−δ) on the missing squared norm for any unit input. An isometric completion must provide an extra output space of dimension at least twice the number of retained source events since the deficit matrix has full rank. This is a bound on a completion, not an identified environment. The old identity-diagonal fixed-component failure stands. Positive flux costs a supplied normal and leaves the omitted channels unresolved.

[Lean](Flux.lean) proves the abstract matrix identities under explicit product, inverse and additive laws and the compressed scalar implication. [Z3](tests.py) checks flux, boost, error and defect reductions. The operator norm and Schur arguments are analytical reductions to the checked inequalities. The P,F membership rules depend solely on order. The calibration of h, spin frame and wavelengths retains the embedding. Neither absolute duration nor length follows, and a fundamental metric remains allowed.

The CAR is a positive anticommutator, not a choice of fermionic vacuum. The scalar SJ positive part alone has no spinor indices or normal. Transporting this CAR by congruence does not yield a many-body current or a nontriangular determinant. No single SJ state for all three sectors has been established.

## Can the spinor simply use the scalar SJ state?

**Certified obstruction for the direct lift.** Keep all events as in the positivity calculation. Each order has isolated points, with counts 11, 6, 7, 13 respectively, checked by [integer light-cone comparisons](tests.py). Any strictly causal scalar propagator with real contact, including the layer and cover choices, gives A=i(G−G†) with every isolated row and column zero at every link field. Both positive parts A₊ and (−A)₊ therefore vanish on those vectors. Taking the particle and hole covariances directly proportional to these two scalar parts tensored with the spin identity cannot sum to the strictly positive C. Their sum lacks rank at least 22, 12, 14, 26 respectively. Even a common invertible congruence mixing all components preserves the deficiency. [Lean](Flux.lean) checks the resulting scalar contradiction. Dropping the boundary degrees of freedom would change the problem.

**Constructive control, analytical.** In the rest frame take P to be the positive spectral projector of A plus one half of its kernel projector. Set the two spin covariances to C^(1/2) (P⊗I₂) C^(1/2) and its complement in C. Both are positive and sum to C. Under a gauge rotation the construction transforms by unitary conjugation. Under a change of spin frame transport both forms by B on both sides. Any occupation in [0,1] could replace one half on the kernel. This control retains the scalar sign subspaces as input but adds the independently constructed CAR and a kernel prescription. It does not identify the retarded current, select a unique state, or show that spin and photon responses arise from a common variational law.
