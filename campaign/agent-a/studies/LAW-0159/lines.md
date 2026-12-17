# Independent challenge to line-instanton selection

**VERIFIED scope.** Internal mathematical review from LAW-0158 input only, before receiving new scores. [Local forecast](freeze-math.md) and [hash](freeze-math.sha256). Run `sha256sum -c freeze-math.sha256` and `python lines.py | diff -u lines.log -` with SymPy, python-flint and Singular. I transcribed the maps and shape. The two-prime calculations use an independent chart generator and quotient reduction. The product-span and relative-shear tests are exploratory.

## A direction invisible to every individual line

**VERIFIED.** For an x-line in the kernel of a covector u, at y fixed, twist the monad by the spin line O(−1). Only the three O(1,0) summands contribute sections on the source, and the targets contribute one and two. Write the six x-block coefficients as h and the first row coefficient as a. In cyclic index order the lower entries are M(y)x. For a basis A,B of the line plane the section determinant is

$$a\det[y,M A,M B]=a\,u^T\operatorname{adj}(M)y,\qquad u=A\times B.$$

**VERIFIED.** This is a section of D = O(1,5) in line, point order. The y-block works with b and d in place of a and c. The map from quadrics in the six lower coefficients spans the seven invariant monomial orbits in D in each case. The [log](lines.log) records the exact coefficient rows, including a shear check. This is a determinant of cohomology in the indicated presentation, with no absolute path-integral normalization.

**VERIFIED counterexample.** Add t to c₁,c₂,c₃ alone. Then M changes by t y yᵀ, so both lower rows of the section matrix change by multiples of its first row. The y-line determinant never involved c. Hence **all individual line determinants in both rulings are unchanged identically**, even before summing. This is distinct from the common gauge shear that also shifts d. At the witness the relative shift has derivative +1 on Δ = b c₁ − a d₁ and −200263524620 on the normalized weak equation by summing the three entries of LAW-0158 mathreview.log. Thus a small nonzero shift at fixed P loses both tunings and preserves the entire determinant data. On the full equivariant-map space the two ruling spans have independent monomial support, hence combined rank fourteen.

**CONDITIONAL.** Any holomorphic line superpotential assembled from these determinants with weights independent of the relative shift is constant along it, even when the weights vary with P. Its ordinary gradient cannot isolate that direction. Imposing the weak jump as a separate constraint could fix the direction, but then the weak jump has been supplied. Supergravity covariant derivatives, extra field dependence, mixed-degree curves and other potential terms are outside this test.

## Why a residue argument is strong but conditional

**VERIFIED.** On the fourfold of lines and points let S be the tautological plane on the dual plane. The four incidence equations are a section of E = Sym³ S* ⊗ O(0,3). With H the dual plane hyperplane, c₁(S*) = H and c₂(S*) = H², so c₂(Sym³ S*) = 21 H² by the four cubic weights. The top count is 21·9 = 189. In both rulings at both primes the chart u₀ = y₀ = 1 has length 189 and empty singular locus. The other eight disjoint leading-coordinate strata are empty. Projectivity excludes boundary or singular points in characteristic zero by specialization. The finite transverse family near each prime is étale, so nonzero evaluation minors lift. Freeness from LAW-0157 gives 21 orbits since an order-three stabilizer on a projective line would have a fixed point.

**VERIFIED.** The residue line is T = K ⊗ det E = O(3,9). At the simple zeros Z the trace sends a section of T restricted to Z to the sum of its values divided by the local Jacobians, in consistent frames. It kills restrictions from the fourfold. Indeed this trace is the final connecting map of the twisted Koszul resolution followed by trace on H⁴(K), and a global lift has zero first connecting class. In local transverse coordinates the connecting class gives the usual inverse Jacobian. The deck action preserves the trace. On invariant orbit values its pairing is perfect since each weight is nonzero and each orbit contributes a factor nine.

**VERIFIED.** Quotient reduction gives the following characteristic-zero ranks. The lower bounds lift from both primes. The upper bounds are the input dimension or the trace kernel of dimension 20.

| Invariant sections, per ruling | Input count | Rank on 21 orbits |
|---|---:|---:|
| Visible D | 7 | 7 |
| Complement T − D = O(2,4) | 10 | 10 |
| Full T | 62 | 20 |
| Products of visible and complement sections | 70 | 20 |

**REFUTED.** Independence of the 21 visible evaluations as polynomials in the equivariant map. There are fourteen independent annihilating weight directions per ruling. Ten arise from global invariant complement sections paired by residues, leaving four further directions. Conversely the product span has just one scalar annihilator, the trace. A local weight supported on an orbit with nonzero evaluation defeats universal cancellation, as an algebraic rival only.

**CONDITIONAL.** If the full complementary factor extends as a holomorphic O(2,4) section on the line parameter space, the summed contribution cancels. Even extension away from lines through the three ambient defects would suffice by Hartogs, since each such family has dimension one in a smooth fourfold. **UNRESOLVED.** The actual hidden, fluctuation and phase factors might only be defined on the isolated curves or have other singularities. The determinant alone cannot establish that extension, a physical cancellation or a stabilized vacuum.

**VERIFIED implementation record.** A first coefficient diagnostic indexed just three of six h variables. I fixed the enumeration to all 21 quadratic monomials. An initial parser stopped on Singular initialization comments. The check now ignores comment lines. Neither preliminary diagnostic supplied a final rank.
