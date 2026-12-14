# Testing whether the singlet can actually condense

At fixed geometry, supersymmetric perturbations of a holomorphic bundle obey the Maurer–Cartan equation. The endomorphism algebra of the resolved monad, with the ordered Čech cup and composition, gives a model for derived deformations. Use the complex over the cover and invariant perturbations. A finite group in characteristic zero permits averaging primitives. This computation concerns the bundle obstruction. Additional fields or a changing complex structure change the problem.

For a curve with coordinate t, write $\alpha=t a-t^2z+\cdots$ and $d\alpha+\alpha^2=0$. The differential is the total one. The tests are

1. $da=0$.
2. $dz=a^2$. The class of the square must vanish.
3. The class of $az+za$ must vanish. Changing z by a closed degree-one term changes the class by a polarized quadratic obstruction. Thus if all invariant quadratic obstructions vanish, this cubic obstruction is independent of the choice of invariant z. Exact changes give exact differences by Leibniz.

The variable t parametrizes a local deformation, with no physical duration attached. A failure here concerns the bundle F equation along an arc with the stated leading tangent. A D equation or field renormalization cannot rescue that arc while preserving the assumptions.

## Calculation

[obstruction.py](obstruction.py) forms the associative ordered product on the tensor cover. Require the last chart of the left factor to match the first of the right on each projective space. The signs move the right x chart past the left y chart and the right chart degrees past the left internal degree. Apply graded K-linearity and order the exterior masks. Check closure before projection. Compute diagonal squares and off-diagonal symmetrized products over the rationals.

| Diagonal | Invariant directions | Unordered pairs with repetition | Nonzero cochains | Nonzero quadratic classes |
|---|---:|---:|---:|---:|
| 1111 | 16 | 136 | 52 | 0 |
| 1110 | 24 | 300 | 181 | 0 |
| 0111 | 26 | 351 | 221 | 0 |

The [sparse output](quadratic.csv) has only a header because every class vanishes. [Counts](obstruction.log) include the raw positive controls. [Strict checks](strict.log) find some representatives square to zero before taking cohomology, e.g. index 16 for 0111. It couples to one pair in each colored sector. Such a representative gives a formal linear Maurer–Cartan solution in this complex. We have not constructed its finite stable bundle and exact light spectrum. The nonzero raw squares are basis dependent.

## A failure at the next order

For each rank-three example choose coefficients one at the listed zero-based indices and zero elsewhere. Selection was exploratory after inspecting the matrices. These two choices simultaneously attain all three maximal **linear** ranks.

| Diagonal | Nonzero coordinates | Ranks L, Q, Qc | First nonzero cubic trace component, up to overall sign |
|---|---|---|---|
| 1110 | 12,16,17,21,22,23 | 5,2,2 | index 2 gives 2 |
| 0111 | 13,17,19,22,24,25 | 5,2,2 | index 1 gives −4 |

We solve for z using $h(1+\delta h)^{-1}$ on the square plus a lifted primitive of the projected boundary. Check $dz=a^2$ on the original cochains. [Direct reduction](direct.py) builds $az+za$, checks closure and retracts it. The [output](direct.out) has respectively 14 and 16 nonzero coordinates. [Independent contraction](higher.py) instead computes the supertrace of $b(az+za)$ for each invariant b by looking up the complementary monomial, exterior mask and chart interval. Take the full mask and both top chart faces, and exponent −1 on all eight variables. This functional kills boundaries by the supertrace and Čech residue rules. The pairing between the two invariant degrees has full rank 24 or 26. [Trace vectors](trace.log) are in the dual basis, so compare by the computed pairing matrix. The implementations share the resolution and the primitive.

**Both paths fail.** The formal remaining pair counts (1,2,2) and one-loop coefficients (12,9,9) evaluated at those ranks do not describe either path as a supersymmetric vacuum. This does not exclude other vectors with the same ranks. No rank-three claim follows for all finite deformations from a first-order ceiling. Later terms can also lift modes with zero first derivative.

## Full-rank examples

At 1111 and 2211 the 16 tangent directions match the twelve polynomial and four mixed directions of [the finite graph construction](../LAW-0145/flatness.md). In an adapted basis the mixed cubic is
$$W_{\rm mix}=\bar L_B(s_1 L_1+s_2 L_2)+\bar L_A(s_3 L_3+s_4 L_4)$$
up to invertible basis changes. Both colored matrices vanish. The section counts in that construction apply to small simultaneous deformations, with slope stability open at a fixed polarization and integrability supplied by the graph. Taking both rows nonzero lifts two pairs. If that analytic family has the stated full tangent map, the inverse function theorem in Kuranishi coordinates gives local completeness. Our independent calculation verifies the tangent dimension and cup action. It does not independently prove the analytic construction, nor exclude remote vacua. A generic gauge-invariant singlet matrix with freely assigned entries can lift all fourteen pairs. Its coefficients are precisely the extra physical input missing from this mechanism.
