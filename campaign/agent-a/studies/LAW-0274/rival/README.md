# What a complete static record still misses

**Even identical mass spectra at every constant background can conceal a 20.46% change in a scalar production rate.** This counterexample uses affine positive mass-squared matrices, canonical kinetic terms and a renormalizable Yukawa block. A second example preserves every one-loop vacuum derivative and every cold mass while changing the spectrum away from the cold point.

[Design](design.md) · [Exploratory controls](stress.md) · [Lean](Rival.lean) · [Axioms](Rival.log) · [Checks](control.py) · [Results](control.log)

## What the counterterm-free derivatives determine

Use the [LAW-0266 determinant convention](../../LAW-0266/matching.md). Normalize a complex scalar to one positive copy of

    V(z) = tr X² [log(X/μ²) − 3/2],     X=A+zB,   z=|Φ/f|².

A Dirac fermion supplies minus two copies. A and B are positive semidefinite Hermitian matrices with A+B positive definite. Equal third derivatives on an open positive interval mean equality up to a polynomial of degree two. For commuting blocks,

    V‴(z) = 2 Σ_{b>0} b²/(z+a/b).

Thus the data fix the sum of b² at each distinct pole, by uniqueness of partial fractions. Constant masses are invisible. If positive and negative sectors each have a single known mode per pole this is rigid. If all masses vanish at the origin, B alone sets the spectrum, and the entire test reduces to equality of the weighted fourth mass moments.

There is a useful intermediate result allowing arbitrary mixing. Compare two **positive** sums, as when a total boson determinant is to match a total fermion determinant in magnitude. If one side commutes blockwise, equality forces the other to commute as well.

1. Continue analytically in z off the negative axis. An eigenvalue hitting the negative real axis for nonreal z would need an eigenvector with zero B expectation, hence Bv=0 and a nonnegative A expectation. The same argument excludes zero by A+B>0. The upper boundary imaginary part at z=−u, divided by π, is D(u)=tr[(uB−A)₊²]. Each negative eigenvalue of A−uB approaches the cut from above because B is positive on its negative subspace. A real polynomial ambiguity contributes nothing. Use continuity at zeros.
2. At the **first** u₀≥0 where uB−A develops a kernel, let P project onto that kernel. The complement has H=A−u₀B strictly positive there. Write C=PBP on the kernel and E=PB(1−P). C is positive definite by A+B>0. For small δ>0 the positive branches of (u₀+δ)B−A have effective matrix δC+δ²EH⁻¹E† to second order. This follows by eliminating the complementary component with the Schur complement, whose resolvent is H⁻¹+O(δ). Degeneracies in C only require diagonalizing the second term within equal-slope subspaces.
3. Their sum of squares is δ² tr C² + 2δ³ tr(CEH⁻¹E†)+O(δ⁴). The cubic coefficient is a nonnegative squared norm and vanishes only for E=0. A commuting target has exactly a quadratic onset. Apply the argument to the direct sum with positive weights, so all onsets must split off. Both A and B then preserve P. Subtract that quadratic hinge on the entire axis, and iterate over the finite number of modes. A remaining block with no hinge has B=0.

This argument is analytic. The solver checks small algebraic controls. The conclusion does not hold when both sides have noncommuting onsets, or when arbitrary light nonlocal terms are added. It also distinguishes knowing a continuous derivative function from testing a few points.

## Two different pencils with identical mass curves

Work in units of a freely specified mass m★. Let D=diag(8,9,10), set X=D+(z−1)B, and take B with diagonal 4, adjacent entries r,r and corner entry q, real symmetric. Use

| Matrix | r | q |
|---|---:|---:|
| B₀ | 1 | 4√(2/5) |
| B₁ | 2 | √(2/5) |

All leading principal minors of each B and D−B are strictly positive. The characteristic polynomial depends on r,q only through 2r²+q² and r²q, equal for these rows. Lean checks the determinant identity. Because D has simple spectrum, a constant unitary conjugating the two pencils could only rephase the D eigenvectors. That cannot double the magnitude of an adjacent entry.

For a local implementation set A=D−B₀, U=√A and C=U√(U⁻¹ B₀ U⁻¹)U. Then Y=U⁻¹C satisfies UY=Y†U and Y†Y=B₀. Write φ=Φ/f and take a six-Dirac mass block in m★ units,

    M = [[U, −φ* Y], [φ Y, U]].

It obeys M†M=diag(X₀,X₀). The two triplets can have vectorlike phase charges −1 and +1 respectively, with Φ charge 2. Choose four copies of three complex scalars of squared mass X₀ for the baseline or X₁ for the rival. Both exactly cancel the constant-field determinant, for every magnitude and phase. They also share the ideal thermal spectrum. No gauginos, additional Ward identities or supersymmetric self-interactions are required for this one-loop coincidence. The Yukawa and scalar matrices are tuned independently. Bare scales are allowed here. This example does not satisfy an all-masses-vanish origin hypothesis and does not replace the gauge-running calculation.

With a radial perturbation at z=1 the trilinear in units 2m★²/f is B. In units of the common squared coupling divided by 16π per scalar copy, the absorptive scalar response at s in m★² units is

    Σᵢⱼ |Bᵢⱼ|² √[(s−Dᵢ−Dⱼ)²−4DᵢDⱼ]/s

over open ordered pairs. At s=33 only the lightest diagonal is open and the responses coincide. At s=35 the additional adjacent pair has phase factor 6/35. Its strength quadruples. Including the common diagonal, the two totals are **5.02717749 and 6.05574892**. The difference 36/35 is checked in Lean. Arb encloses the ratio 1.20460217. The fermion cut is unchanged and would dilute the ratio in an untagged full-sector measurement. One needs a normalized radial source with energy resolution and scalar identification or a known fermion contribution. There is no demonstrated laboratory source. The limiting pair (r,q)=(0,√2) and (1,0) even opens a forbidden adjacent channel.

## Commuting rival with distinct moving masses

Let cold squared masses in m★² units be 2ʲ, with |cⱼ| copies. Compare two profiles p=z and q=(1+z)/2. For positive cⱼ use p, for negative use q, and exchange the profiles in the rival. For P(t)=Σ cⱼ tʲ=(t−4)² the multiplicities are 16,8,1. The homogeneous vacuum terms agree exactly, because P(4)=P′(4)=0 cancels both the fourth moment and its logarithmic partner. One can use these profiles in the doubled Dirac construction and four scalar copies as above, taking the diagonal Yukawa and bare masses directly, including a zero bare mass when p=z. The first accessible scalar pair now sees one quarter of the squared coupling in the swapped model.

Taking instead P(t)=(t−1)(t−2)(t−4)² gives 32,64,42,11,1 copies. It matches the degree and squared-mass traces too. Yet the scalar cubic mass trace differs by P(2√2)(p^(3/2)−q^(3/2)), about −.615335 m★³ at z=.5 per indicated set. This changes the free high-temperature bosonic cubic term. Z3 verifies minimal total multiplicities within each fixed dyadic degree, integer weights and positive leading coefficient. No claim concerns the minimum over general spectra.

Run bash replay.sh under the parent environment, or --skip-lean for the numerical and solver checks alone. Eight Lean statements, eight UNSAT and two SAT checks, symbolic minors and 123 numerical complex backgrounds supply the reduced checks. No field evolution or two-loop stability is inferred. The source frequency and mass unit are supplied, as is spatial momentum calibration. An underlying metric with equal records survives.
