# A color test on the same sprinkled covers

**Small disks attenuate with the number of faces. There is no evidence here for a macroscopic confining potential.** Two problems arise before one can even use a Wilson-loop zero as a test. A center symmetry forces many of the candidate loops to vanish at *every* coupling, and a center-only rival predicts the same nonzero small-disk products as SU(3). The adjoint distinguishes this rival.

[Protocol](protocol.md) · [Per-graph results](sample.log) · [Group calculations and simulation](score.log) · [Numerical extension](extension.md) · [Grid and longer chain](late.md)

## Which zeros have no diagnostic value?

On each future cover use a fundamental matrix Uₑ in SU(3) with normalized Haar measure. Local frames act by Gₓ Uₓᵧ Gᵧ†. Opposite traversal uses the adjoint matrix. Use only pure gauge links. For each distinct pair of two-cover paths sharing endpoints, form V=U₁U₂U₄†U₃† in the edge ordering of common.py. Take the Boltzmann weight exp(Σ b_f Re tr V_f/3), with b_f=1 for two strict interior points and zero otherwise, or b_f=(3/4)^(n−2) on all such pairs. This choice replaces the Abelian phase with a normalized matrix trace. It gives gauge-invariant conjugacy data and noncommuting path composition. It supplies its own dimensionless coupling.

Multiply every forward link by ωI, ω a primitive cube root of unity. Each action loop has two forward and two inverse traversals. Its phase cancels. The measure is unchanged. A fundamental Wilson contour comparing paths of lengths h and k picks up ω^(h−k). Its expectation must therefore vanish unless h≡k modulo three. For U(1), rotation by arbitrary angle demands h=k exactly. More generally a link-specific assignment of center phases with zero circulation on each action face gives a selection rule. The global rotation counts only one such obstruction. On a ranked order the global transformation can be a change of vertex frames and all path lengths between fixed endpoints agree.

[Dynamic programming](sample.py) stores reachable endpoint sets for each length in reverse topological order. The union over different successors detects multiple paths, propagating multiplicity at later branch points. The table pools endpoint counts across 24 Poisson replicas per row. An endpoint pair counts once in the first numerical column if it has at least two directed paths. Fractions describe existence of a pair of routes, **not** a fraction of all possible path pairs. Overlaps across residue classes and distinct lengths score the center and Abelian rules respectively.

| d | Expected count | Multiple-route endpoints | SU(3) forced fraction | U(1) forced fraction |
|---|---:|---:|---:|---:|
|2|128|79576|0.863011|0.867573|
|2|512|1438883|0.946172|0.948127|
|4|128|3414|0.340656|0.340656|
|4|512|129375|0.565898|0.565905|

The 10% obstruction prediction passes. For d=4 and N near 512, 73,213 endpoint pairs have a residue violation. Both fractions vanish on every tested grid. Twelve fixed-count samples at each of 81, 256 and 625 give the same qualitative ordering dependence. Even an action enforcing perfectly flat elementary plaquettes allows these rotated sectors.

**Screening challenge.** Consider the disjoint interiors of a two-edge and a three-edge route with common ends and no extra edges. All five links are independent, with no action face. The normalized fundamental expectation vanishes exactly. Add a test source h Re tr V/3 in the exponent around this loop. The first derivative at zero of the real normalized trace mean is its Haar variance, 1/18 by character orthogonality. A virtual fundamental worldline can thus break the obstruction. This illustrates sensitivity to explicit breaking, without deriving any mass-dependent sea coefficient. The adjoint is insensitive to the global center phase. No dynamical quarks, string-breaking length, hadron spectrum or nuclear binding have been calculated.

## Exact gauge integration where possible

Peel a plaquette when a cover belongs to this and no other remaining action face. The integral over this cover is the one-plaquette partition function Z(b) independent of other links by Haar invariance. Iterate, retaining a potentially correlated core. For representation R, the normalized single-face mean is

$$
a_R(b)=\frac{\int dU\,e^{b\operatorname{Re}\operatorname{tr}U/3}\,\chi_R(U)}{d_R Z(b)}.
$$

With a contour traversing the peeled cover once, its matrix averages to a_R times the transporter along the other three edges with matching ends. Indeed, changing integration variable to the face holonomy leaves a central matrix integral, scalar by irreducibility. Its trace gives the coefficient. Reversed traversal has the same real coefficient.

Starting with an individual peeled n=2 face, attach earlier peeled n=2 faces in strictly decreasing removal index. Require the intersection with the current disk to be exactly a one- or two-edge boundary path, including all common vertices. This gives a simple disk. Undoing attachments in peel order reduces the Wilson trace by a factor a_R per face, with any backtracking canceled. Any unselected face peeled before a selected one has a free integration edge absent from later faces. This proves the product result even if a residual core remains. The procedure counts only disks constructed this way. Counts can depend on peel order, and distinct disks need not have independent measurements.

| Dimension and action, Poisson N near 512 | Unused covers | Peeled fraction of action faces | Three faces, perimeter 8 | Four faces, perimeter 8 |
|---|---:|---:|---:|---:|
|2 smallest|33.88%|60.41%|21,850|10,948|
|2 smeared|7.04%|8.11%|1,614|454|
|4 smallest|68.92%|81.58%|123,782|105,854|
|4 smeared|10.78%|0.0882%|70|8|

The 50% gate **fails** for the smeared action. Only 1,242 of 1,407,884 faces peel there. Counting tiny positive coefficients as exact constraints can make a region artificially resistant to peeling. Peel failure alone says nothing about correlation strength. Conversely, missing plaquette support on many covers in the smallest action supplies independent Haar variables capable of erasing arbitrary loops using those edges once.

[Coefficient evaluator](score.py) expands the exponential in powers of (χ₃+χ₃̄)b/6. For highest weight (p,q), tensor by the fundamental to get (p+1,q),(p−1,q+1),(p,q−1), dropping negative entries. Conjugate the increments for the antifundamental. Check summed dimensions 6^j at each order. Haar integration selects the multiplicity of the conjugate representation. The series uses rational arithmetic through order 24. Since normalized characters have magnitude ≤1, the absolute omitted tail in numerator or denominator is below 2b²⁵/25! for b≤1. Independent two-angle Weyl integration at 32 and 64 samples per angle agrees within 10⁻¹³.

At b=1, fundamental a₃=.060126555 and adjoint a₈=.003852149, using χ₈=|tr U|²−1. Thus the equal-perimeter three- and four-face fundamental loops give .00021737 and .00001307 respectively. Three-face loops of perimeter six have the same mean as three-face loops of perimeter eight. The ratio of logarithmic attenuations is 1.9774, distinct from the quadratic Casimir ratio 2.25. Face count is a combinatorial area. The factor per unit physical area and its large-loop limit remain unknown.

**Rival.** Use only cube-root phases times I and an action coefficient k. The one-face fundamental factor is (exp(3k/2)−1)/(exp(3k/2)+2). Setting k=(2/3) ln[(1+2a₃)/(1−a₃)]=.11704313 reproduces every tested n=2 disk product. It predicts an adjoint equal to one. It does not reproduce all unequal weights at that constant k. A separate k(b) would require an entire matching prescription. Ordinary compact U(1) at b=1 also gives exponential peel products, with one-face factor I₁/I₀=.44639.

## Does the unpeeled core behave differently?

The [Metropolis code](color.cpp) tests the **whole** graph, leaving zero-incidence edges unused because they integrate independently. Propose an independent Haar SU(3) matrix by normalizing one complex Gaussian row, projecting and normalizing a second and completing by their conjugate cross product. Accept according to the change in the incident trace sum. The generator checks the accumulated action increment against full recomputation. Starts are identity and independent Haar, followed by 128 discarded sweeps and the scored runs. Each stored row averages 16 sweeps. These are auxiliary integration steps, with no identification as physical time.

The [first extension](score.log) uses four fixed Poisson orders per dimension at expected N=128, then the first 4D order at expected N=512. Each of the two actions uses its own chain. The 128 runs have 512 scored sweeps and the 512 runs have 256. The exact n=2 peeled controls stay within three nominal errors in each pooled comparison. The d=2, N=128 smeared peeled fundamental means .06105 and .05768 separately differ by more than the pooled error. Chain differences are one reason to retain both starts. Comparing the largest sample to the [later extension](late_score.log) exposes a slow transient.

| Geometry and face class | Identity start, fundamental | Haar start, fundamental | Identity start, adjoint | Haar start, adjoint |
|---|---:|---:|---:|---:|
|Euclidean open 16², 225 faces|.06025|.06054|.00373|.00393|
|Euclidean open 4⁴, 864 faces|.06000|.06004|.00386|.00400|
|4D sprinkled, smallest core, first 256|.06042|.05871|.00324|.00364|
|4D sprinkled, smeared core with n=2, first 256|.06862|.06074|.01018|.00386|
|Same smeared core, next 512|.06134|.06087|.00414|.00406|
|Same graph, smeared peeled n=2, next 512|.05995|.06046|.00384|.00410|

The Euclidean controls use open hypercubic grids with ordinary Wilson plaquettes and 512 scored sweeps. The two actions coincide there. The grid in two dimensions peels completely, the four-dimensional one has no peelable faces. The sprinkled rows use one common 501-element realization of the N=512 distribution. Of its 952 n=2 faces, 791 peel in the smallest action and only 20 in the smeared action. Thus the core composition changes. In the later smeared core, nominal 64-sweep block standard errors for the fundamental are .00042 and .00043. Neither start establishes a three-error shift from the isolated-face value. The early difference in adjoint means is comparable to the cold-start block error .00604. The [raw longer stream](late.dat) repeats the first 256 sweeps exactly. Comparisons of starts do not guarantee mixing. Results on one large graph give no statistical estimate of disorder uncertainty.

The action strongly suppresses short loops. Exact products on peelable disks distinguish counting faces from counting boundary links. Yet a match of short-distance observables on two geometries does not establish a common continuum phase. A stronger test needs balanced loops surviving the center rules, multiple sizes at a controlled physical separation, unpeeled regions, an operator identifying static energy and controlled dynamical screening. No positive Hamiltonian transfer, asymptotic string tension or deconfinement temperature follows here. The center rival fails the adjoint test. That failure alone cannot identify gluon dynamics.

**Emergence.** The gauge averages depend on incidence and interval counts. Neither a duration nor a physical area is reconstructed. When used, the causal diamond coordinates, dimension and density are external generator data. The Euclidean grid has input cell units. A fundamental metric reproducing the records remains possible. These are positive statistical weights, with no Lorentzian propagation inferred from them.

## Reproduction

Run `bash replay.sh` from this directory using the parent Python dependencies and Lean 4.19. The default regenerates geometry and all scores. Add `--full` to regenerate both Monte Carlo streams with g++ 14.2 before scoring. Hashes are sensitive to floating-point and C++ random-distribution implementations. The [original](mc.dat) and [longer](late.dat) rows contain d, nominal count (−256 denotes an open grid), replica, action, Haar-start flag, counts for core n=2, peeled n=2 and other faces, block index, acceptance among used links, then fundamental and adjoint means for each of those three classes. Empty classes are stored as zero placeholders and excluded from scores. In score.log each Monte Carlo class reports two pooled means, two block-16 errors, two block-64 errors and both pairs of start means. Errors condition on the graphs and weight independent runs by class sizes.

[Seven Lean identities](Center.lean) and [Z3 checks](guards.py) cover cleared rotation, masking, rank, perimeter and rival algebra. They do not formalize Haar integration, tensor decompositions or sampling. The numerical evaluator and geometry code are independent of the parent's U(1) dynamics and share the parent generator and loop listing. Coverage and the center challenge precede the core run. The grid Monte Carlo control and longer run were added after examining its results.
