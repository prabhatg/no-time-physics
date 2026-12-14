# From isolated curves to a candidate mixed class sum

## Axis checks and the first mixed curve

**VERIFIED.** In [axis.py](axis.py), x=(u,t,au+bt), y=(1,c,d) parametrize one ruling, and exchanging them gives the other. These chart letters are independent of the coefficients in the monad. The four coefficients of P restricted to the line define its incidence equations. Singular checks eight boundary patches, the chart length 189, and the absence of zeros of the Jacobian and Pfaffian on the chart scheme. Two primes 10009 and 10039 agree. The projective complement, Jacobian and zero tests lift by properness. The count is the top Chern number in [the independent derivation](lines.md). A second implementation at 100003 and 100019 uses another chart.

**VERIFIED.** [residue.py](residue.py) constructs four multiplication matrices from the Singular standard basis. Deterministic Krylov inversion yields a separating coordinate Z. [lines.json](lines.json) stores each monic square-free eliminant F and chart coordinates, determinant and Jacobian as polynomials in Z in increasing order. Substitution verifies every equation. Thus these data encode all geometric points over algebraic closures, including nonrational points. For a reduced polynomial g the trace is the coefficient of Z¹⁸⁸ in g F′ mod F, by Lagrange interpolation. Applying this to the visible determinant times each complement divided by the Jacobian gives [zero for all 90 allowed monomials per ruling per prime](traces.csv). There are 40 nonzero controls per run outside the global degree box. Those controls are not physical weights. The exact zero over characteristic zero follows from the global residue argument, independently of modular zeros.

**VERIFIED.** In mixed degree take x=(U,T,AU+BT), y=(U+GT,HU+IT,JU+KT). The seven coefficients of the restricted sextic vanish modulo 7 at (A,B,G,H,I,J,K)=(3,0,3,5,0,0,5). The graph projections have rank two and the seven-by-seven Jacobian determinant is 4 modulo 7. [mixed.py](mixed.py) evaluates the six source columns against linear and cubic targets. The response 5+3s+4s² survives while the simultaneous shear leaves 5. An invertible modular Jacobian gives an isolated lift over the 7-adics by Hensel's lemma and hence an algebraic characteristic-zero solution. Nonzero minors and coefficients persist on an embedding into the complex numbers. Smoothness of the whole reduction at 7 is unnecessary. The [logged integer values](mixed.log) are for coordinate representatives before lifting. The finite search is for one witness. It is not a count.

## Why the naive cancellation test is insufficient

**VERIFIED geometry.** Use the graph compactification and notation of [the physical review](physics/review.md). Write α,β for dual plane classes, γ for the graph hyperplane, R for the divisor of reducible equations q, and E for the rank-seven incidence bundle. In that order the classes are

| Line | Class |
|---|---|
| R | (1,1,2) |
| T = K det E | (10,10,5) |
| Visible determinant | (6,6,5) |
| Holomorphic complement for the direct residue | (4,4,0) |
| Ambient anomaly complement | (6,6,4) |

**VERIFIED.** The final two entries differ by 2R. The independent [localization calculation](physics/check.log) gives top Chern number 8262. [Boundary elimination](physics/boundary.log) excludes all 189² possible meeting pairs by two modular computations and properness. Thus the incidence section has no zero on R. **UNRESOLVED** Whether the entire mixed zero scheme is finite at this precise tuned P. No claim of 8262 distinct instantons.

**CONDITIONAL model.** Investigate the numerator D_vis H/(det q)² with H a global section of the ambient anomaly complement. The class is T. This is a specific meromorphic continuation, regular near graph solutions. It is not determined by class matching. A globally holomorphic numerator in T instead has zero residue on a finite regular zero scheme. [Beasley–Witten](https://arxiv.org/abs/hep-th/0304115) give the residue mechanism. The full string measure contains more information than the visible zero-mode determinant.

**VERIFIED pole reduction.** Write a graph near R as
$$
x=r(1,0,a)+tN,\quad N=(m,1,am+b),\quad
y=rY+ztV,\quad Y=(1,c,d),\quad V=(0,1,l).
$$
Here z is det q in an affine frame. The visible determinant obtained from parametrized polynomials must be divided by z to recover the regular graph frame. Its constant-in-s term before division starts at order at least one in z. The linear and quadratic terms start at order at least two, and the [order samples](order.log) rule out a universal third-order zero. Three shear insertions vanish by a two-dimensional image bound. Thus the s-dependent part of the candidate has only a **simple** pole. See [the frame proof](trace-review.md). The constant term and its derivatives in other moduli have not been calculated.

**VERIFIED boundary functional.** The restricted order-z² coefficients of the raw determinant have bidegrees at most (3,2) in m,l. On R use the 189 x-lines and write Gⱼ for the three coefficients of P(N,rY+tV) with positive t powers j=1,2,3. Set G₁=A+Bl and Q=B²G₂(m,−A/B). Over every line algebra, Q has degree nine and is square-free, B and the cleared G₃ are units modulo Q. These 1,701 simple auxiliary points are configurations on R, not curves on X. The code works in the full algebra, with no sampling of roots.

**VERIFIED.** At each auxiliary point divide the boundary numerator by G₃ and by the product of the axis Jacobian and the two-equation Jacobian −Q′/B. Evaluate the summed trace by the remainder formula in [the pole audit](trace-review.md), with one common sign convention. This defines the boundary functional directly. [trace159.py](trace159.py) uses five by four interpolation nodes, checks the extra coefficients, and evaluates the full spanning set of restrictions of H. The 8,100 entries are indexed by N⁴ Ly² and Y⁴ Lx², with Lx and Ly the two line covectors. Monomials follow combinations with replacement, lexicographically, with the degree-two index running fastest. [mixedtraces.csv](mixedtraces.csv) contains prime, shear power, row index, then 90 columns. Incidence relations mean this is a spanning list. Each tested matrix has rank 90 in this grouping and 2,700 nonzeros modulo each prime. Linear and quadratic functionals have joint rank two. [Reverse calculation](reverse.log) exchanges the rulings and changes all intermediate line and auxiliary point data. All 32,400 entries agree after transposition and the expected odd sign. The routines share trace code.

**CONDITIONAL interpretation.** For a finite regular zero scheme the Koszul boundary map gives precisely this trace up to a common sign. The flag computation only uses the first-order pole, avoiding an assumption about individual inverse Jacobians at singular graph solutions. For general bicubics the incidence bundle is generated by restrictions of ambient cubics in each variable, so a generic section is transverse. Near this witness the flag functional also gives an algebraic continuation from that open set as long as its stated unit conditions hold. This does not prove transverse mixed incidence at the special point or extend a physical path-integral prescription.

## An explicit hidden completion

**VERIFIED construction.** Put D=(1,1). Choose three of four pairs indexed by (r,d)=(1,0),(0,1),(1,1),(2,1). For each pair use the two opposite-character sections
$$
U_{r,d}=\sum_{i=0}^2\omega^{ri} x_i y_{i+d},\qquad U_{-r,-d},\qquad \omega^2+\omega+1=0
$$
with indices modulo three. Multiply each pair by a two-vector, respectively (1,0), (0,1), (1,t), with t nonzero. Use the resulting columns as β in
$$
O(-D)^2\xrightarrow{\Omega\beta^T}O^6\xrightarrow{\beta}O(D)^2.
$$
Take Ω block diagonal with the standard alternating two-by-two form. The composition is zero. Assign opposite characters on each middle pair so the maps commute with the action. The two row multiplicities are trivial. At least two distinct pairs are active everywhere on X. [hidden.py](hidden.py) checks all six choices of two simultaneously vanishing pairs, in nine patches at both primes. The incidence obstruction is projective and the cyclotomic coefficients reduce at primes above each rational prime. Thus β is surjective. Its middle cohomology U is symplectic of rank two.

**VERIFIED.** The [independent hidden audit](physics/hidden-review.md) proves slope stability at equal polarization and torsion-freeness of degree-four integral cohomology downstairs. In the conventional index-one embedding
$$
c_2(V)+c_2(U)=(x^2+5xy+y^2)+2(x+y)^2=c_2(TX)
$$
even for the ambient polynomial representatives. Here x,y denote the two hyperplane classes. This closes the ordinary cohomological anomaly condition integrally on the quotient. It does not solve the local corrected Bianchi identity, fix the metric, or certify all quantum anomalies. The hidden bundle has 12 first cohomology classes upstairs and two invariant ones. In the indicated E₇ embedding there are two hidden 56 multiplets. They carry no visible charge. This sector supplies no visible B−L breaking.

**VERIFIED determinant.** On an axis line twist by O(−1). The middle term is acyclic. The map from H¹ of the left term to H⁰ of the right term is two-by-two. For a pair of restricted linear forms u,v its connecting contribution is their coefficient determinant times the outer product of the two-vector with itself. Indeed split the Čech generator 1/(r t) after multiplication by u or v into its 1/r and 1/t parts. Applying β to one split gives the alternating combination of constant and linear coefficients, up to a common sign. Thus the hidden factor is the sum over pairs of pairs of the two Wronskians multiplied by the squared two-vector minor. It has global degree (2,4). At t=1 none of the 378 hidden line factors vanishes in any of the four constructions, by unit tests. Their complete axis residues vanish.

**VERIFIED extension in the chosen spin frame.** For the mixed graph twist by O(−1,0). The hidden middle term is acyclic even on a reducible graph. The two negative summands each yield H² of O(−3,−2) on the product of the two projective lines tensored by the tautological graph line. This is a rank-two bundle of first Chern class −3α−2β−2γ per summand. The positive summands each give the dual of the y plane of class β. Taking the determinant gives 6α+6β+4γ as required. On R the normalization sequence first takes the x-component with twist −1 and the y-component with twist 0 minus its node. Both components therefore contribute their spin-twisted line complexes. Multiplicativity of the determinant and acyclicity of the two middle terms give the product of the two line determinants in the boundary frame, up to common convention. The argument applies to the complexes themselves, including graphs outside X. No ambient local freeness of their cohomology is used.

**VERIFIED contractions.** [hidden.csv](hidden.csv) gives the boundary responses at t=1. For example the first triple at 10009 yields linear 8049, quadratic 2448. At 10039 it yields 6403 and 3359. The values are residues in finite fields, without energy units. Nonzero reductions prove nonzero characteristic-zero coefficients since all polynomial inversions were at units. [tuning.py](tuning.py) then varies zₕ=t², unrelated to the local boundary coordinate z. The three squared minors are (1,zₕ,1). The contraction takes the form
$$
W_{11}(s,z_h)-W_{11}(0,z_h)\ \propto\ L(z_h)s+Q(z_h)s^2 .
$$
For each triple L is quadratic with nonzero constant and discriminant, and coprime to Q. [Lean checks](Certificates.lean) verify the reduced coefficients and resultants. Over the complex numbers this gives two distinct nonzero zₕ roots per triple where the first derivative vanishes but the second does not. These are algebraic choices in the hidden parameters, not a dynamical selection of those parameters. No assertion that all presentations are inequivalent vacua.

**CONDITIONAL decision.** If this trace is the leading nonvanishing physical shear response with a nonzero s-independent factor, none of the four t=1 benchmarks is stationary at s=0 in rigid supersymmetry. At a root the necessary equation holds along the tested slice. The other gradient components, including the hidden slope, are unknown. The response alone cannot determine a rank-two stabilizing Hessian. For example W=s²+sv and W=s²+sv+v²/4 have identical s derivative. Their stationary sets are a point and a line, respectively. In supergravity DₛW also contains the Kähler connection. [Z3 rivals](solver.log). The opposite, all-degree cancellation hypothesis is tested in [the charged-field audit](physics/hidden-review.md).

## A necessary and sufficient two-variable test for this residue model

**VERIFIED algebraic refinement.** [minkowski.py](minkowski.py) tests the discriminant of L under both reductions of ℚ(ω) at each split prime. Conjugation interchanges pairs 2 and 3, reverses pair 0 and preserves pair 1, as follows by negating r in the four sections above. Reversal negates the Wronskian. [Results](minkowski.log) list p, conjugation bit, triple, descending coefficients, discriminant and Euler power. The following nonzero nonsquares suffice.

| Triple | p | Conjugation bit | Discriminant |
|---|---:|---:|---:|
| 012 | 10009 | 1 | 6593 |
| 013 | 10009 | 1 | 5665 |
| 023 | 10009 | 0 | 6526 |
| 123 | 10039 | 0 | 8934 |

**VERIFIED.** For each listed row the leading coefficient is a unit and the Euler power is −1. A square in the number field with unit reduction has a unit square root locally, contradicting this reduction. Thus every L is irreducible over ℚ(ω). The last four [kernel checks](Certificates.lean) verify the discriminant reductions and repeated squarings. The reduction argument and its connection to the model are mathematical reasoning outside Lean.

**CONDITIONAL hypotheses.** Hold all other fields at the input values and consider just this mixed term, with the entire trace taken over ℚ(ω) after dividing out a common nowhere-zero factor. Assume no additional t-dependent weights and the same determinant prescription for the constant term. Then for z=t²,
$$
W=A(z)+sL(z)+s^2Q(z),\qquad \deg A\le 2.
$$
Indeed on a smooth graph the acyclic middle gives a connecting matrix between two copies of H¹(O(−3)) and two copies of H⁰(O(1)). Its two-by-two blocks come from outer products of the three column directions multiplied by slope-independent matrices. The diagonal blocks have degrees 0 and ≤2 in t. The two off-diagonal blocks are linear in t. The four-by-four determinant is even and has degree ≤4. Taking a linear trace over the base field preserves this bound. Vanishing of W together with its differential is unaffected by the common unit.

**VERIFIED within these hypotheses.** At s=0 and t nonzero the equations W=∂ₛW=∂ₜW=0 require A=A′=L=0. The minimal polynomial of a root of L has degree two. A nonzero A of degree at most two cannot share that root with multiplicity two. Thus a solution exists **if and only if A vanishes identically**. In that case both roots of L work and the Hessian determinant in (s,z) is −L′(z)²≠0. In (s,t) multiply by 4t². The second variable here is a hidden parameter, not the independent Higgs normal. This strengthens the earlier one-derivative test without fixing the other fields.

**UNRESOLVED.** The double-pole calculation for A itself, which a single nonzero coefficient would settle negatively. Extra sectors or a different measure can change the polynomial and its field of definition. Even A identically zero here would leave the other F terms and selection of both visible targets open.
