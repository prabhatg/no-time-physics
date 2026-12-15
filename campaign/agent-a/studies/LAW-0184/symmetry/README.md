# Independent attack on the box symmetry argument

**A single standard Dirac field and Maxwell field pass at leading derivative order. A covariant matter multiplet can fail even with an unbroken, translation-invariant action.** A second failure concerns the interpretation of velocities measured on massive particles. The new discriminator below uses the slope of the electric coupling to test for hidden splitting.

[Clock, distance and quantum addendum](race.md) · [Local design](design.md) · [numerical scores](audit.log) · [Lean](Orbit.lean) · [Z3](guards.log). I used the parent's poset, prior mass, Wilson conventions and Lean polynomial tactic. I wrote the kinetic and determinant checks separately. The slope bound and the decimation argument were developed after the initial design. No parent samples entered. The five-scalar rival is a change of matter content from the single Wilson run. It tests sufficiency of the symmetry claim, without claiming such particles have been observed.

## What the box order fixes

The atoms are points. A box with two atoms joins nearest neighbors. Automorphisms act faithfully there since each box is specified by its atoms. At a point, two distinct neighbors are opposite exactly when their only common neighbor is the original point. A nonopposite pair has a unique other common neighbor. Hence an automorphism permutes the four opposite pairs and optionally flips each. Once the image of a point and its neighbors is fixed, straight continuation and those unique squares determine all neighbors of each adjacent point, inductively fixing the whole grid. Conversely, translations and signed permutations act on all boxes. This uses the infinite poset. Merely growing one nested chain of boxes need not sample this symmetry.

For a covariant rule and invariant homogeneous state, assume local analytic leading inverse symbols, nonzero kinetic terms, no external tensor and no other gapless fields that mix into the principal terms. A single coordinate flip kills the scalar cross term. Transitivity equates the diagonal coefficients. For Maxwell, a two-form component has the pair's flip character. Distinct pairs have distinct characters. Permutations are transitive on the six pairs. Gauge invariance then leaves the Maxwell quadratic term with one normalization. For a standard Dirac multiplet assume the Clifford action by conjugation for each signed permutation, including reflections. The 16 ordered gamma products transform as wedges. A single derivative can multiply only the gamma product with its singleton flip character, and permutations equate the four coefficients. The [Z3 calculation](guards.py) imposes these constraints by generators, including permutation parity. It tests real coefficients, so apply it separately to real and imaginary parts. It does not derive the representations, vacuum, locality, positivity, masslessness or existence of asymptotic charged poles.

These hypotheses protect the equality of the leading speeds on analytic continuation about a common axis. They leave the gauge strength and mass free. A block operation that commutes with the group preserves the tensor restriction when the coarse state and probe family do. A selected temporal boundary or anisotropic detector state need not.

## Counterexample with exactly the same free axis data

Take an Abelian link field with an invariant plaquette action. Use five complex unit-charge scalars, a singlet and four scalars permuted with the coordinate axes. Flips act on their positions without changing the flavor. For each species use the quadratic form

$$
m^2\sum_x|\phi_a(x)|^2+\sum_{x,\mu}\kappa_{a\mu}|U_\mu(x)\phi_a(x+\hat\mu)-\phi_a(x)|^2 .
$$

Positive coefficients permit motion in all directions. Separate species numbers can forbid conversion. For h=25/16 use these two choices.

* **I.** All quartet coefficients equal 1. The singlet has h in all directions.
* **P.** The singlet has 1 everywhere. Quartet member a has h for μ=a and 1 otherwise.

Both actions have the full symmetry. The equal ensemble of flavors needs no spontaneous breaking. Simultaneous permutation leaves two quartet orbits, equal and unequal indices. The same loophole exists for four permuted copies of the standard Dirac representation, through independent coefficients on the two orbits of the first derivative.

In the trivial connection put dᵢ=2−2 cos pᵢ. Each propagator is the reciprocal of m²+Σκᵢdᵢ. At fixed spatial momentum every free scalar has a positive single transfer pole with

$$
4\sinh^2(E/2)=(m^2+\sum_{i=1}^3\kappa_i d_i)/\kappa_0.
$$

Every axis has the same multiset {1,1,1,1,h} in I and P. The full flavor-blind axial two-point function and rest spectrum with multiplicities match for every mass. Yet along axis 1, P has massless speeds 1, .8, 1.25, 1, 1 against five units in I. A charged probe must be dressed. A Wilson line connecting the endpoints reduces to unity in this trivial connection. Energies and stability at nonzero quantum coupling remain open. Faster branches can radiate.

For two active Euclidean axes let t=m²+d₁+d₂, x=(h−1)d₁ and y=(h−1)d₂. Five times the difference of the averaged propagators P−I is

$$
-\frac{x y (2t+x+y)}{t(t+x)(t+y)(t+x+y)}.
$$

At m=0 and d₁=d₂=2 the contrast is −1.7031%, passing the registered 1% criterion. Along massless rays all the way to zero the contrast remains constant. Finite decimation retaining every Lth point folds the propagator into the sum of L⁴ copies at (p+2πn)/L divided by L⁴. For fixed L only n=0 contributes the infrared divergence. Thus the contrast survives every such finite decimation. The inverse of the averaged propagator is nonanalytic at the origin despite the analytic matrix of inverse propagators. This example leaves intact the single-Dirac theorem under its stated assumptions.

## Finite-coupling test with no open charge

At m=.1 constrain the periodic 4⁴ box to small equal Haar neighborhoods of flat gauge links with Wilson holonomy −1 around n cycles, +1 otherwise. Integrate all five charged Gaussian fields. In the limit of shrinking neighborhoods, the ratio to the trivial sector is the inverse determinant ratio. The gauge action cancels because every plaquette equals unity. The same holds for neighborhoods matched by flat-link translation in gauge orbit space. This is a conditional density test at any finite plaquette strength. It is not the probability integrated over unconstrained flux backgrounds.

| n | log ratio I | log ratio P | relative weight P/I |
|---|---:|---:|---:|
| 1 | −17.67855 | −17.90720 | .79561 |
| 2 | −20.41138 | −20.93391 | .59302 |
| 3 | −22.22256 | −22.98914 | .46460 |
| 4 | −23.66463 | −24.64855 | .37384 |

[audit.py](audit.py) multiplies eigenvalues of 400 times each quadratic operator in ℤ[√2], checks vanishing irrational part, takes the exact rational ratio, then prints rounded logs. Independent Cholesky determinants with twist on the boundary seam and with a random gauge transformation agree to better than 1e−8 in log. Such neighborhoods are extremely costly to sample. An experimental implementation would need a constrained source and free-energy calibration. An unknown term depending explicitly on noncontractible holonomies would defeat cancellation.

## A bound from the running coupling

For a weakly coupled Abelian theory, use the continuum one-loop logarithmic term above fixed masses and below the lattice cutoff. Measure the coefficient relative to a unit-speed species of the same type and charge. Let the principal positive kinetic eigenvalues be a²,b²,c²,d² in Euclidean coordinates. For Dirac these are squares of the coefficients multiplying the four derivatives. In the matter loop rescale momenta by a,b,c,d and transform the connection with them. The measure contributes 1/(abcd). Each field-strength plane picks up the square of the product of the corresponding rescalings. The logarithmic coefficient is unchanged by a finite angular change of cutoff because the radial integral is logarithmic. For a symmetry orbit, averaging over the six planes gives

$$
R=\frac{a^2b^2+a^2c^2+a^2d^2+b^2c^2+b^2d^2+c^2d^2}{6abcd}.
$$

The signed-permutation average removes off-diagonal two-form terms. The trace on two-forms is invariant under orthogonal change to the principal frame. Thus this mean also applies to orbits of tilted positive tensors.

For any principal ratio r=a/b, [the cleared identity](Orbit.lean) yields

$$
6abcd\left[R-1-\frac{(r-1)^2}{3r}\right]=(ab-cd)^2+(a^2+b^2)(c-d)^2\ge0.
$$

The bound is sharp at ab=cd, c=d. Equality R=1 requires all four coefficients equal. For diagonal kinetics one can choose the temporal and any spatial index, making r a speed in vacuum photon units. Positive Abelian screening contributions add. A fractional slope excess at most ε above the isotropic prediction therefore enforces (r−1)²/(3r) ≤ ε/f for a species carrying known fraction f of the reference running. I has five isotropic scalar units. P has 1+2√h+2/√h=5.1 units despite exact axis matching. A one-scale bare Maxwell normalization can hide a value difference, while a slope test can resolve this leading 2% effect. Missing particles, threshold uncertainty, other contributions to running, strong coupling and higher loops invalidate a direct precision inference. No gravitational inference follows.

## Finite mass even in one species

For one scalar take K=m²+Σdᵢ−bΣᵢ<ⱼdᵢdⱼ with b=0 or 1/16. This is a positive local hopping law with weights 1−6b on the axes and b on both diagonals of every coordinate pair. All axis propagators coincide. In the trivial connection, let S and P be the spatial sum and spatial pair sum of the dᵢ. The temporal coefficient 1−bS is at least 1/4 and S−bP≥3S/4. The transfer pole satisfies 4 sinh²(E/2)=(m²+S−bP)/(1−bS), with positive residue. This works on any chosen axis. No claim about positivity of a gauged diagonal continuation is required.

At fixed lattice spacing the curvature d(E²)/d(k²) at rest is E₀(1+b m²)/sinh E₀. For the parent Wilson carrier with w=1+m, E₀=log w and the factor 1+b m² is replaced by 1/w+(1−1/w²)/2 from the free Wilson pole. At m=.1, square roots of these three curvatures are .999168, .999480 and .997177, all distinct from the photon unit. All tend to 1 in the massless limit. These are dispersion curvatures, neither group speeds at rest nor real-time front velocities.

**Emergence and scope.** Adjacency follows from the chosen poset. Its input box family encodes four axes and a uniform graph scale. Absolute length is unmeasured. A transfer axis and its unit step supply the energy convention. The poset inclusions do not generate that time. A background metric remains possible. Run `bash replay.sh` using the parent dependencies. Eleven Lean results cover algebraic reductions. Z3 uses real polynomial queries. The physical hypotheses, graph reconstruction, loop integral argument, determinant computation and interpretation are outside the kernel proofs.
