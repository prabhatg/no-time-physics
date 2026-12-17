# A different chamber on the same bicubic

**VERIFIED geometry.** In [the nonambient extension](geometry/README.md), L=O(−1,2) is a subline and its inverse the quotient. Both the visible SU(4) bundle and this nonsplit hidden SU(2) bundle are stable at J=x+3y. The inherited visible holomorphic data are unchanged there. The residual Chern pair is (9,18), effective but still to be physically supplied. This changes the hidden background and the polarization. The prior all-degree result need not be assigned to this model without a new measure calculation.

**VERIFIED zero-mode gate.** For a smooth rational curve of bidegree (a,b), a,b positive, the hidden subline has degree 2b−a. A positive degree guarantees spin-twisted sections, killing the ordinary hidden Pfaffian. This kills every (1,1) graph independently of all visible and hidden extension coefficients. At equality the restriction splits as a trivial pair since H¹ of O on the sphere vanishes. The first mixed degree with this property is (2,1). At a>2b no conclusion follows from the degree alone.

## Geometric and arithmetic tests

**VERIFIED.** [mirror.py](mirror.py) computes the primitive genus-zero invariant by the [toric mirror theorem](https://arxiv.org/abs/alg-geom/9701016). Truncate the bicubic hypergeometric I-function at Novikov powers x³=y²=0 and divisor degree two. Normalize by the scalar period, remove the divisor exponential and invert the two flat coordinates by increasing monomial order. The leading two divisor checks reproduce 189 in the rulings and 8262 at (1,1). At (2,1) the two divisor insertions give 285768 and 142884, consistent with a primitive invariant **142884** upstairs. Its quotient normalization is 15876 for the lifted class. This is a virtual number. It does not count isolated graphs on the special shape.

**VERIFIED existence search.** Use domain coordinates (u,v) and maps
$$
x=u^2X+uv H+v^2 Z,\qquad y=(u,v,Au+Bv).
$$
Demand X,H,Z independent and normalize the first nonzero X entry to one. At each A,B the [C++ enumerator](conic.cpp) interpolates x at domain points 0,∞,1 using the corresponding plane cubic fibers. All other rational points must lie in the corresponding fibers. [Python](conic.py) checks all ten coefficients of the restricted degree-nine polynomial even over the small fields where rational-point vanishing would be insufficient. The Jacobian is taken against eight free coefficients of x and A,B, after removing automorphisms by the y chart. A unit Jacobian gives an isolated algebraic lift by Hensel and the Jacobian criterion. Simultaneous lifts at the same prime can be considered over a common number field and embedded into the complex numbers.

**VERIFIED.** [Search log](conic.log) and [per-graph data](curves.csv). For each prime the first count is after the rational-point filter. The second includes exact graph solutions inspected before stopping. The last rank is among rows with nonzero Jacobian, Pfaffian and both derivatives. A singular reduction is not used to deny a possible characteristic-zero lift.

| Prime | Filter survivors | Graphs inspected | Pass | Gradient rank |
|---|---:|---:|---:|---:|
| 5 | 408 | 1 | 0 | 0 |
| 7 | 216 | 30 | 12 | 1 |
| 11 | 3 | 3 | 0 | 0 |
| 13 | 15 | 4 | 4 | 2 |

**VERIFIED determinant.** After spin twisting, the three O(1,0) terms have two sections each, and the three O(0,1) terms have one each. The two targets have three and six sections. Use the 9×9 section determinant in binary monomial frames. The two variations are s adding one to c₁,c₂,c₃ together, and t adding one to c₂ alone. Their visible target Jacobian has first row (1,0) and second row (−200263524620,−770160537941/3) in the inherited normalization. For the first and fourth inspected graphs at 13 the incidence Jacobians are 8 and 7, visible factors 1 and 4 and the determinant derivatives are
$$
\begin{pmatrix}4&9\\7&11\end{pmatrix}\pmod {13}.
$$
The determinant is 7 modulo 13. The linear responses remain independent in characteristic zero. Because the two determinant sections would be proportional with a map-independent factor on a single deck orbit, the witnesses are on distinct orbits. This is an individual visible-block statement, with the hidden block invertible.

## What these two measurements can determine

**VERIFIED follow-up.** [align.py](align.py) lifts both graphs modulo 169 using exact SymPy polynomial Jacobians. It computes each derivative as tr(adj(M)δM) independently of the primary column-replacement sum. Normalize the visible map by a=b=1, d₁=0 and c₄=1. Order the ten remaining indices as 2,3,4,6,7,9,10,11,12,13 in [bench.py](bench.py), starting at zero. Stack the two gradients with the covectors for Δ and 3h. In the first four columns [the matrix](align.log) reduces to
$$
\begin{pmatrix}
9&9&12&12\\
3&11&6&0\\
1&0&0&0\\
8&11&11&6
\end{pmatrix}
\pmod {13}.
$$
Its displayed integer determinant is 192, a unit at 13. Thus the four readings are locally independent also in characteristic zero. The analytic submersion theorem allows both particle targets to vary independently with the two graph determinants fixed. The chart and normalization are held fixed throughout this test. If an overall frame multiplier depends on the visible parameters it must be included anew.

**REFUTED in this frame.** A potential built solely as a differentiable function of these two graph readings and their conjugates cannot enforce both targets throughout its local minimum set with the other visible map directions free. For a holomorphic W depending only on the two readings, full row rank similarly equates its vanishing gradient to stationarity in those two variables. It then leaves the other directions free. Other curve contributions, kinetic terms and sources can change this conclusion. No ability of an experimental observer to resolve individual instantons is assumed.

**UNRESOLVED.** The complete class sum, its compactification terms, the extra Chern sector and the actual kinetic responses. The quotient character, area and flat B phase do not supply independent fitted weights for these two curves. A physical choice has to arise in one anomaly-consistent construction.
