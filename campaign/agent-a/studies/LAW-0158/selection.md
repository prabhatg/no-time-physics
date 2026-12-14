# Which deformations can holomorphy select?

**VERIFIED setup.** Work on the smooth bicubic X in two projective planes with simultaneous rotation and opposite phases, and on its free quotient by Γ = Z₃². Use the [LAW-0157 map and shape](https://github.com/prabhatg/no-time-physics/blob/55f7d3262c4a0775cb4f5bbe6a92e706cbd78c0a/campaign/agent-a/studies/LAW-0157/geometry.md). The entire input is in [bench.py](bench.py), [geometry.py](geometry.py) and [screen.py](screen.py). The monad is

$$
0\longrightarrow V\longrightarrow B=O(1,0)^3\oplus O(0,1)^3
\xrightarrow{f} C=O(1,1)\oplus O(2,2)\longrightarrow0 .
$$

**CONDITIONAL dynamics.** At large radius and to leading order use the classical holomorphic Chern–Simons functional with integrand Ω wedged with Tr(A ∂̄A + 2A³/3), relative to a holomorphic background. Its F equation is vanishing (0,2) curvature. Impose slope polystability for the Hermitian Yang–Mills equation and the effective residual second Chern class test. No flux potential, instantons, hidden-visible superpotential or soft terms supplied. This is the setting for the [Atiyah obstruction mechanism](https://arxiv.org/abs/1107.5076) of Anderson, Gray, Lukas and Ovrut. The successful examples in [their work](https://arxiv.org/abs/1010.0255) do not imply that a matter multiplicity jump stabilizes a modulus.

## The visible calculation

**VERIFIED.** For 0 → End V → Q → TX → 0 the connecting map sends a complex-structure perturbation μ to the class of μ contracted with the (1,1) curvature. Every polynomial variation of P lifts by keeping f fixed. Surjectivity on X persists by properness, even though the ambient map has defects. By the restricted Euler and normal sequences all 83 complex-structure directions are polynomial. The [two-prime certificates](certify.log) give rank 17 for the changes of P by the two general linear groups, including scaling, out of 100 coefficients. The corresponding invariant count is 12 minus 1. The visible Atiyah matrices are therefore **exactly zero**, of sizes 98 by 83 upstairs and 10 by 11 on invariants. This is a calculation of the connecting homomorphism, not a claim that the Atiyah class itself vanishes.

**VERIFIED.** The deformation problem for f uses the endomorphism complex and its Kuranishi obstruction. There is no second canonical Atiyah homomorphism with f as a complex structure. The [independent derivation](mathreview.md) gives the entire tangent. Restriction of every line summand uses O(a−3,b−3) → O(a,b) and the product formula. For each projective plane the only nonzero dimensions are the degree-zero section count (d+1)(d+2)/2 for d≥0 and its degree-two Serre dual at −d−3. [Singular](certify.py) checks the section counts by successive differences of lengths modulo powers of the maximal ideal, and ranks of the differentials over both finite fields. Zero rows of a coefficient array may be omitted. In particular 108 rows used in the gauge test sit within 126 Hom coordinates, and 42 in the family test sit within 45. The monad algebra and cohomology identifications are analytic arguments.

| VERIFIED parameter | Ambient count | Rank removed | Free dimension | Invariant dimension |
|---|---:|---:|---:|---:|
| P | 100 | 17 | 83 | 11 |
| f | 126 | 28 | 98 | 10 |
| Simultaneous | 226 | 45 | 181 | 21 |

**VERIFIED.** For f the four invariant basis changes are two source scalars, a relative row rescaling and the target shear, after removing the common stabilizer. The joint polynomial family is smooth before taking basis slices, and its linearization spans the entire tangent. Taking transverse slices gives a local family with invertible tangent to the deformation base. In Kuranishi coordinates this forces the obstruction equations to vanish locally by the inverse function theorem. In particular the nonzero obstruction *space* does not lift these directions. Stability is open at the equal polarization witness, whose eight determinant tests and the dual bound are [replayed](stable.log). No claim of stability throughout the component.

**VERIFIED.** The all-orders local diagonal defect condition is Δ = b c₁ − a d₁ = 0 for ab nonzero. Gauge-fix the first row to unit coefficients. Adding λ times the invariant bilinear ∑xᵢyᵢ times row one to row two shifts c₁,c₂,c₃ and d₁,d₂,d₃ together. Thus the two highlighted coefficients can be set to zero exactly on this divisor. Changing only c₁,d₁ to 1,1 is not this basis change. The earlier physical calculation remains intact.

**VERIFIED.** For W = ∧²V the massless weak pair requires the image of P times the appropriate bilinear to vanish in a one-dimensional ambient cokernel. Write h for a local defining function. Each phase ±1 at shift zero has projected monad rank 39 in 40 coordinates. Adding the equation gives rank 39 on the witness, 40 on moving w₀ by one, 40 on moving c₂ by one. All seven other character cokernels vanish at the witness. The two weak equations are locally equivalent by duality. Their common derivative, normalized by ∂h/∂w₀=150133, is

$$
dh=n\cdot dw + m\cdot df,\qquad
3\,dh|_{c_2,d_1,w_0}=-770160537941\,dc_2+258476980338\,dd_1+450399\,dw_0 .
$$

**VERIFIED.** All 26 entries, ordered as in bench.py, are [exact](mathreview.log). Both weak phases and both finite fields reproduce them by an independent projected elimination. The true equation is linear in w at fixed f. For moving f, [curve.py](curve.py) gives an exact degree-ten rational compensation function in the c₂ slice. [A failed pivot](curve.log) proves why a single chosen determinant at finite displacement can lie about the jump. At c₂=1 one selected 39-column block drops to 38, yet the full block is still 39 and the unretuned augmented rank is 40. The retuned shift 6182689452/5855 gives 39 for both augmented blocks. This finite point is a rank control only.

**VERIFIED interpretation.** In a local holomorphic trivialization the effective bilinear coefficient for the pair is h times a unit. Its derivative gives the relative couplings of one modulus to the two weak fields, up to that common factor. This provides a tangible F-term check. At vanishing Higgs VEV the derivative gives no modulus force. In the isolated trilinear model with canonical D terms, a nonzero electroweak D-flat pair has equal norms and orthogonal doublets and hence nonzero antisymmetric contraction. The w₀ F equation then fails. Condensing this pair is no supersymmetric selector in that truncation. Additional superpotential terms could change the conclusion.

## Testing a hidden selector

**VERIFIED exclusion at fixed shape.** In any independent hidden holomorphy model let S be its allowed projection to shape space, after quantifying over all its own moduli. Locally every f above every allowed shape near this witness is still visibly holomorphic and stable at the chosen polarization. The anomaly class is constant in f. Therefore even S consisting of one point leaves both a transverse d₁ variation and a transverse c₂ variation. It cannot enforce Δ or h. More strongly the Jacobian in just those two variables is invertible. The hidden equations cannot force any relation between the two outputs locally. This does not exclude a mechanism fixing the numerical hyperplane n·w=0 in isolation, or direct interactions between sectors.

**VERIFIED exhaustive subcase.** For an ordinary hidden SU(2) extension 0 → L → E → L⁻¹ → 0 with individually descending lines, a shape-sensitive Ext¹ requires mixed signs. Pure nonpositive or nonnegative bidegrees, including zero entries, give no variable-rank multiplication into ambient H². Set L=O(−a,b), a,b positive, and include the swapped construction. With Hx²Hy=HxHy²=3 and pure cubes zero, −c₁(L)² pairs to (3b(2a−b),3a(2b−a)). The visible remainder is (18,18). Nef intersections require each hidden entry ≤18 for an index-one embedding. If a≥b then b²≤6 and a≤(6+b²)/(2b), and symmetrically otherwise. There is no imposed charge cutoff. The phase and rotation commutator requires a+b divisible by three for a descending L. Flat twists cannot alter it. [All six budget candidates](obstruction.log) leave only the following orientations up to swapping factors.

| VERIFIED L | Residual pair | Ambient H² source → target for L² | H¹ on X | Result |
|---|---|---|---:|---|
| (−2,1) | (9,18) | (−7,−1) → (−4,2), dimensions 0 → 18 | 0 | No nonsplit extension |
| (−1,2) | (18,9) | (−5,1) → (−2,4), dimensions 18 → 0 | 18 | Constant, positive subline slope at equal polarization |

**REFUTED in this class.** Neither orientation selects shape at any polarization. The second has constant character multiplicities by the free action and index, two per character. A change of chamber cannot turn a constant Ext dimension into a jump. The budget screens are necessary conditions. They do not prove that every residual class is effective downstairs. Projectively descending higher-rank blocks and other embeddings are outside this argument.

**VERIFIED positive holomorphic control.** Make a hidden copy V′ with f′ fixed to the numerical witness and choose a flat character χ so that precisely one component of H¹(∧²V′) is invariant after twisting. Form the actual extension
$$
0\to (\wedge^2 V')\otimes\chi \to E_7 \to O \to 0 .
$$
Here the subscript denotes rank. A generator of the one-dimensional invariant Ext¹ on h(P,f′)=0 gives a nonsplit bundle there and none immediately transverse. The [two phase blocks](certify.log) compute this via duality. χ⁶ is trivial. This selects the numerical shape divisor as an extension *with its filtration and fixed f′*. Allowing f′ to vary restores the compensating direction. No claim that arbitrary unfiltered deformations preserve this filtration.

**REFUTED as a vacuum.** The equal-slope subbundle of a polystable extension would split off by the Hermitian Yang–Mills equality case. Nonsplitting therefore fails at every polarization. In the index-one SU(7) fundamental convention c₂(∧²V′)=2c₂(V′) by the splitting principle, hence the residual pair is (−18,−18). A different trace normalization would still face the slope obstruction. A hidden E₈ placement does not charge its perturbative matter under the visible gauge algebra. No consistent hidden spectrum or absence of hidden exotics is inferred. In the visible algebra the W directions are tens, and the actual surviving modes are weak doublets. Their VEVs would change the gauge group.

**CONDITIONAL alternative test.** If instead a hidden conjugate pair u,v has a single U(k) fundamental and antifundamental and superpotential h v u, the F equation at the jump requires v u=0. D flatness equates their rank-one projectors, so the trace of the squared moment map gives ‖u‖⁴+‖v‖⁴=2|v u|². Only zero solves both [tests](obstruction.py). Multiple independent pairs, an FI contribution or a different gauge contraction change these hypotheses. None was assumed.
