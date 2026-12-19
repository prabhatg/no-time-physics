# One order, two-way charged matter and Wilson loops

[Predictions after #662](review-plan.md) · [Control protocol](control.md) · [Lean](Screen.lean) · [Z3](gates.py) · [Audit](audit.log)

## What a local determinant can see

Use a finite order. Its covers carry independent Haar links before matter is integrated. A directed path uses ordered fundamental parallel transport, the reverse uses the dagger. The observable is the real character of the holonomy divided by the representation dimension. Global gauge fixing on a tree leaves Haar chord variables. Work conditional on the order throughout. An annealed sum over orders weighted by their matter partition functions would be a different theory.

**Proved in Lean.** In a natural labeling with color indices expanded in contiguous blocks, a retarded strict hop L has zero determinant for positive dimension. The determinant of $dI+L$ is $d^N$, hence one for d=1. Screen.triangular works directly with the Leibniz sum for any coefficients equal to one on the identity, including permutation signs. A nonzero product requires every chosen column ≤ its row. Equality of sums forces the identity. This corrects the shorthand in #662. Even a nonsingular purely retarded kinetic matrix with fixed local diagonal cannot induce a gauge action.

For central z, $(zg)x(zg)^{-1}=gxg^{-1}$, independently on every edge. Thus any functional of the adjoint actions is invariant. A triplet loop crossing one such edge once picks up a nontrivial cube root of unity. Changing variables forces its complex weighted mean to vanish. Lean proves the group identity, functional invariance and cancellation for an invariant homogeneous integral and explicitly for finite sums. Applying this to Haar uses the usual translation invariance, scalar center of SU(3) and a finite nonzero partition function. Z3 checks the modular transformations of each edge on cycles of sizes 4,5,6. Retracing or overall triality zero on **every** edge escapes this proof. An additional fundamental face term makes the argument local to untouched edges. This is the obstruction in [Kogan, Semenoff and Weiss](https://arxiv.org/abs/hep-th/9206095) for [Kazakov–Migdal](https://arxiv.org/abs/hep-th/9206015).

## The two-way proposal

Use the two chiral cover channels of [309](../LAW-0309/fermions.md), replacing continuous null displacements by the corresponding rank gaps in hop units, and compare unit weights. On a pair of disjoint chains of p and q covers between common endpoints, the two linear extensions place the interior blocks in opposite orders. In one channel only the last p-arm edge and first q-arm edge change from 1, to q and p respectively. The other channel exchanges roles. This pair is intrinsic up to swapping. General two-dimensional orders can have nonunique realizers. A marked pair or an extra law over realizers would then be required. The arbitrary-order enumeration here uses unit weights only. The rank rule is a discrete surrogate and does not inherit the continuum pole calculation.

For each channel use the forward matrix R of weighted links and $H=R-R^\dagger$. Adopt $D=mI+H$ as a statistical kinetic matrix, add the conjugate species and integrate the Grassmann variables. This uses both directions of the 309 hop. It supplies a new kinetic prescription in place of the retarded propagator. No derivation as a Feynman inverse or Sorkin–Johnston (SJ) state is known. Independent link gauge transformations act by unitary similarity. With m positive the paired weight $\prod_\chi|\det D_\chi|^2$ is strictly positive since H is skew Hermitian. The unpaired determinant can be complex. For $m>\max_\chi\|H_\chi\|$,

$$\log w=\mathrm{const}-\sum_\chi \mathrm{Re}\left[\frac{\mathrm{tr}H_\chi^2}{m^2}+\frac{\mathrm{tr}H_\chi^4}{2m^4}+\frac{\mathrm{tr}H_\chi^6}{3m^6}\right]+O(m^{-8}).$$

Each trace sums all rooted closed walks with one minus sign per reverse traversal, hop weights multiplied, and a color trace. Length two is constant. Odd traces are imaginary. We use the full determinant even outside the expansion's convergence domain. Bridges do not carry flux. A link lying on a cycle is necessary for sensitivity and does not guarantee a nonzero first harmonic.

## Exact integration and an odd-cycle selection rule

[Code](fermion.py) · [Exact fractions](fermion.log). Put $P=p+q$, with $P-2$ interior events. After tree fixing, for one eigenvalue z of the loop,

$$\det D=A+B[(-1)^{p-1}z+(-1)^{q-1}z^{-1}],\quad
A=\sum_{\text{matchings }M} m^{P-2|M|}\prod_{e\in M} w_e^2,\qquad B=\prod_e w_e.$$

In Leibniz expansion a permutation contributes only fixed points, isolated adjacent transpositions and the two complete windings. A transposition cancels the reverse-hop sign. The extensions give the same A,B by reflection and the same modulus. Hence the eigenvalue density is $f(z)=|\det D|^4$. On the circle use the constant term, on the three-element group retain powers divisible by three. For SU(3) multiply f over three eigenvalues with product one. Expanding the Weyl determinants for Schur label λ gives the unnormalized integral

$$I_\lambda=\sum_{\pi\in S_3}\mathrm{sgn}(\pi)\sum_k\prod_{i=0}^2 f_{k-\lambda_i-\pi(i)+i}.$$

One antisymmetrizer was removed by permuting the variables. Divide by dimension and $I_0$. Use λ=(1,0,0),(2,1,0),(2,0,0). For odd P the density has only even powers. U(1) loses its fundamental harmonic. For the octet all three $\lambda_i-i$ are even, so no k matches all parities. The triplet can survive through double winding using the determinant-one constraint. All 144 tested odd cases give positive triplet, zero octet, negative sextet. The three-element gauge group here is an Abelian toy with one phase per link, distinct from restricting a three-color determinant to central matrices.

**Exact, no sampling errors.** 456 combinations across masses 1,2,4, both weights, p,q from 2 through 8 and extra balanced arms through 32,48,64,96. The 294 small combinations also pass direct complex-matrix checks and 19×19 phase quadrature to the stated tolerances. An initial endpoint indexing error was caught in that check and fixed before recording results. Selected SU(3) means at m=2 are rounded below.

| Hop | Interior events | p,q | Triplet | Octet | Sextet |
|---|---:|---|---:|---:|---:|
| Unit | 2 | 2,2 | −.0363874 | .00160717 | .000700310 |
| Unit | 3 | 2,3 | .00009910 | 0 | −.00004955 |
| Unit | 4 | 3,3 | .00681918 | .00005166 | .00002637 |
| Unit | 14 | 8,8 | −1.0012e−6 | 1.1277e−12 | 5.6387e−13 |
| Unit | 190 | 96,96 | −4.2856e−74 | 2.0662e−147 | 1.0331e−147 |
| Rank | 2 | 2,2 | −.0635029 | .00524460 | .00197080 |
| Rank | 14 | 8,8 | −6.1275e−7 | 4.2239e−13 | 2.1120e−13 |
| Rank | 190 | 96,96 | −2.1655e−76 | 5.2755e−152 | 2.6378e−152 |

**Analytical rate.** For balanced arms h the unit matching partition is $\lambda_+^P+\lambda_-^P$, $\lambda_\pm=(m\pm\sqrt{m^2+4})/2$, by the two-state dimer recurrence. A path of P hops has endpoint inverse magnitude reciprocal to its path partition by cofactors. This gives the same exponential mass $\mu=\log\lambda_+=\mathrm{asinh}(m/2)$. Weighting two edges by h changes A and B by at most polynomial factors. With $x=B/A$ and $\epsilon=(-1)^{h-1}$ the eigenvalue weight is proportional to $(1+\epsilon x(z+z^{-1}))^4$. Expansion through second order yields normalized means $4\epsilon x/3+O(x^2),\,2x^2+O(x^3),\,x^2+O(x^3)$ in 3,8,6. Thus the **magnitudes** have asymptotic per-hop rates μ,2μ,2μ. In the raw log balanced rows give rank flag, m, h, interior count, means, three such rates and μ. Open rows give the independent path estimate.

The rate ratios 2,2 describe perimeter attenuation. They are not intermediate string tensions. A hypothetical strip with $P=2(R+T)$ would have magnitude energies $2\mu,4\mu,4\mu$ with no force at large T. No physical R and T follow from an isolated circuit. The alternating sign already defeats an everywhere-positive spectral interpretation of these Wilson data with that assignment. Positive sampling weight removes a determinant sign problem, while extremely small signed observables still have a severe cancellation problem. Three length-two arms cannot be fixed simultaneously by scalar sign choices since their pair products multiply to +1 (Lean and Z3). Spin transport could behave differently.

## Overlapping loops

[Exact enumeration](orders.py) · [All orders](orders.log). For each permutation of n interior ranks add a minimum and maximum, take covers in the product order and follow first versus last successors. Fix a tree of first successors. For each of the $3^{E-V+1}$ assignments the subset determinant adds one row at a time in the ring of Eisenstein integers. The signed sum uses the number of earlier chosen columns above the chosen column. Conjugating all phases is checked on each assignment. With unit hops the two channels give the square of the norm squared. Normalize within each order, weight permutations equally. Rows store n, permutation, cycle rank, number of assignments, all and interior bridges, uncancelled perimeter and exact mean. The checks on the diamond and three-arm star agree with independent cycle and Gram formulas.

Across n=0…6, 874 permutations and 60,832 assignments, the nontrivial means split **642 negative, 225 positive**. Seven chain cases give the identity. At n=6 the split is 526 and 193 plus one identity, average including that identity −.00249839. The three-arm mean at m=2 is −356089/4550482. The total 88 interior bridges include rare ordered chains, consistent with B finding none in larger random samples. These are complete finite populations with different multiplicities from a uniform graph ensemble. The tiny-order signs preclude universal positive exponential area decay on this family. They do not settle the typical large-order behavior of the fermion determinant.

## Positive matter control on arbitrary graphs

[Arb and independent quadrature](scalar.py) · [Results](scalar.log). Give each vertex a unit complex three-vector with uniform prior and each edge density proportional to $\exp(\kappa\,\mathrm{Re}\,\phi_i^\dagger U_{ij}\phi_j)$ against Haar. Integrating the matter induces a positive gauge measure. To compute gauge-invariant expectations rotate all vectors to the same unit vector e. Link normalizers are independent of the endpoint vectors and links are now independent. The SU(2) stabilizer on the left and right projects each of 3,6,8 onto its one-dimensional invariant subspace. For $z=e^\dagger U e$ the three matrix elements are $z,z^2,(3|z|^2-1)/2$. Put $t=\mathrm{Re}\,z$. Its unweighted density is proportional to $(1-t^2)^{3/2}$ from the uniform five-sphere. Conditional on t the remaining five components each have second moment $(1-t^2)/5$, so both higher elements average to $(6t^2-1)/5$. Bessel integration or differentiation of $I_2(\kappa)/\kappa^2$ gives

$$a_3=I_3/I_2,\qquad a_8=a_6=I_4/I_2,\qquad
 W_r(P)=a_r^P/d_r,\qquad G_r(p)=a_r^p.$$

The last two identities follow by multiplying rank-one projectors along simple loops and open paths with matter endpoints in the invariant states. They hold even when other cycles overlap the measured simple loop. Backtracking must first be removed. Thus **$8W_8=6W_6$**, and the strip energy for $P=2(R+T)$ is exactly twice the open-line rate $M_r=-\log a_r$. At κ=4, $2M_3=1.30920849$, $2M_8=2M_6=3.02345680$. Their ratio goes from 2 at weak coupling to 12/5 at strong alignment by the Bessel series and large-argument expansion. The equality of the two composite rates fails the distinct Casimir ratios. This model screens immediately, with no intermediate string and no onset distance. No κ fit can change that property.

On the planted random order the extreme paths visit prefix maxima and suffix minima. Each record count has mean $H_n$ and variance at most $H_n$ from independent insertion ranks within each scan. The chance of any common interior vertex is bounded by $\sum_{i=1}^n 1/[n{n-1\choose i-1}]=O(1/n)$, by requiring all smaller values to come first. Thus with probability tending to one the paths form a simple cycle of perimeter $(2+o_p(1))\log n$. The conditional scalar mean is $n^{-2M_r+o_p(1)}$ on typical orders. This statement concerns typical records, not the annealed exponent. It explains why a count of boundary records cannot be substituted for area. The graph law uses no physical clock or distance. Its translation to laboratory units would require a separate calibration.
