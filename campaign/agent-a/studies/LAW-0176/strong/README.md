# Strong sector · which surfaces can a causal order support?

**VERIFIED within a compact link model.** Rectangular products of two finite chains have an exact tile area law. Two natural generalizations disagree even on the leading power of the coupling. Keeping just four-link diamonds on a general order can force a fundamental loop expectation to vanish identically. Including every simple chain pair in the action gives a term of order β even on a huge loop. Neither rule establishes an invariant physical string tension.

## Link law and calibration

**CONDITIONAL.** Following [Wilson](https://doi.org/10.1103/PhysRevD.10.2445), put independent Haar reference measures on SU(3) elements for each cover link of a finite order. Use left-to-right transport with changes of frame $U_{ij}\mapsto g_i U_{ij}g_j^{-1}$. For any two saturated paths with common tips use $W_R(C)=\chi_R(U(P)U(Q)^{-1})/\dim R$. Reversal is the algebraic adjoint used in an interference measurement. It transmits no information to the past. Measure the fundamental trace by averaging the arm overlap for a color input with density matrix $I/3$, e.g. by including a conjugate reference and tracing that reference out. This presupposes a coherent splitter, gauge-invariant preparation and readout, matched other phases and no field recoil. The sign of the imaginary component requires a phase reference. A zero ensemble mean need not indicate that any path wrote a record.

**CONDITIONAL statistical law.** Use the normalized density proportional to
$$
\prod_{p}\exp[\beta\,\mathrm{Re}\,W_3(p)]
$$
where p runs over unordered distinct pairs of **two-link** paths between the same tips. Supply free boundaries and no dynamical quarks. The graph is causal. The statistical ensemble is a positive Euclidean weight, with no derived analytic continuation, transfer Hamiltonian or Lorentzian vacuum. β is supplied. Each one-tile mean acts as the calibration for larger loops. Gauge invariance follows by endpoint cancellation and cyclicity.

## The positive case

**VERIFIED.** For the product order $[0,m]\times[0,n]$ on integers the action terms are precisely the mn elementary squares. Their boundaries generate the cycle space. Fix a spanning tree of all horizontal links and the vertical links of the leftmost column. Haar invariance removes those links, with the remaining vertical links in each row changed successively to their increments relative to the preceding column. These increments have independent central one-tile laws. The two extremal saturated chains enclose the rectangle, whose holonomy is an ordered product of those increments up to orientation. By Schur's lemma the expected irreducible matrix for one increment is $a_R I$. Thus
$$
\langle W_R\rangle=a_R^{mn},\qquad
a_R=\frac{\int W_R(U)e^{\beta\,\mathrm{Re}\,W_3(U)}dU}
{\int e^{\beta\,\mathrm{Re}\,W_3(U)}dU}.
$$
The same power for adjacent rows follows regardless of ordering by independence. The two-row and larger predictions require the joint law.

**VERIFIED exact series test.** Expand in $(\beta/6)^j/j!$. The Haar denominator coefficient counts singlets of $(3\oplus\bar3)^{\otimes j}$. The numerator counts copies of the conjugate probe representation divided by its dimension. For Dynkin pair (p,q), multiplication by 3 gives shifts (1,0), (−1,1), (0,−1), omitting negative coordinates. They follow by adding one box to a Young diagram with row lengths $(p+q,q,0)$, dropping any complete height-three column. Interchange p and q for the conjugate. The code checks dimension conservation at each depth. Since $|\mathrm{Re}\,W_3|,|W_R|\le1$, the tail above j=N for either integral is bounded by
$$
{\beta^{N+1}\over(N+1)!}\left(1-{\beta\over N+2}\right)^{-1}.
$$
[Exact rational recursion](character.py) at depths 24 and 32 gives [enclosures](character.log) of relative width below $10^{-16}$.

| β | representation | 1×1 | 1×2 | 2×2 | 4×4 |
|---:|---|---:|---:|---:|---:|
| .5 | 3 | .02893167 | .00083704 | 7.0064e−7 | 2.4098e−25 |
| 1 | 3 | .06012655 | .00361520 | 1.3070e−5 | 2.9178e−20 |
| 1 | 8 | .00385215 | 1.4839e−5 | 2.2020e−10 | 2.3510e−39 |

**REFUTED as a unique prediction of local data.** On two neighboring squares write their transported holonomies U,V in the gauge above and denote the normalized central density by f. Replace the joint density by $f(U)f(V)+\mathrm{Re}\,W_3(UV)/100$, using the orientations for which UV gives the outer loop. This is gauge invariant and positive for $0\le\beta\le1$ since $f\ge e^{-2}>1/9$. Either marginal is unchanged exactly by Haar invariance. The outer fundamental mean increases by $1/1800$ since $\int\chi_3^2=0$ and $\int|\chi_3|^2=1$. At β=1 the rival gives .00417076. The price is an adjacent correlation. For a strong-coupling family also requiring the β=0 Haar limit, multiply the extra term by β. This preserves the β=1 challenge. Resolving the shift at three standard errors with a unit-variance proxy takes about 29.2 million independent outer readings at fixed exact calibration.

## Failure on general orders

**VERIFIED selection rule.** Let each oriented edge pick up a central factor $\exp(2\pi i z_e/3)$ with $z_e$ in $\mathbb F_3$. If the boundary matrix B of the action tiles has $Bz=0$, the measure is invariant. A probe with oriented chain difference c transforms by $\exp(2\pi i c z/3)$. Its mean vanishes at every β whenever c lies outside the row span of B, by duality. The constant z already excludes different path lengths modulo three. Other center shifts exclude even equal lengths. A bottom, top and two disjoint saturated paths of length three with no additional relations give a six-cycle with this failure. This is a constraint on the bare gauge ensemble. Fundamental dynamical matter could break it. A cycle inside the span passes only a necessary test.

**VERIFIED finite tests.** [Frozen design](protocol.md). For each spacetime dimension, sample 32 flat diamonds of half-duration one with 24 independent uniform-volume interior events and insert both tips. Coordinates generate cover edges. The decoder gets only the order. Count unordered distinct saturated path pairs by dynamic programming on the quotient of edge chains by tile rows. [Second implementation](repair.py) enumerates every individual chain and independently constructs the annihilator by column operations. Both evaluations agree for every row. No orders discarded.

| Dimension | forbidden / all pairs | forbidden / equal-length pairs | mean forbidden fraction across orders ± sample SD | same, equal length |
|---|---:|---:|---:|---:|
|1+1|64785 / 82205|9657 / 27077|.8694 ± .1059|.5428 ± .1939|
|3+1|6728 / 12154|395 / 5821|.5840 ± .1431|.1104 ± .1471|

**VERIFIED scope.** Pooled pairs share edges. They are not independent draws. Rows of [orders.dat](orders.dat) give dimension, trial, edge count, tile count, rank, missing cycle rank, saturated paths, all pairs, forbidden, equal, forbidden equal, and the upper triangular cover bits in lexicographic order. The missing rank is $E-V+1-\mathrm{rank}(B)$. The rectangular controls through 4×4 have zero missing rank and no forbidden pairs. [Output](triality.log).

**REFUTED opposite extreme.** Suppose instead all distinct simple chain-pair loops, each unoriented contour once, enter with identical Wilson coupling. At β=0 a simple fundamental probe has zero mean. In the first derivative all distinct contours give zero since some edge occurs once and integrates to zero. The probe's own term gives $1/18$ by the same two Haar integrals as the rival. Thus the first nonzero order is β for *every* such probe on a fixed finite graph. Even on the rectangle it loses the β raised to the tile-area power. This does not bound an infinite-volume limit at fixed β or rule out decaying coefficients.

## A repair and its cost

**VERIFIED structural result.** In increasing order of open interval size, for every comparable pair inspect the undirected comparability graph of its open interval. If it has c>1 connected components, join one representative saturated path through each component to a designated representative by c−1 chain-pair faces. Existing two-link tiles suffice if every component is a singleton. In the mixed case choose the center in a nonsingleton component. This [follow-up](repair.md) was frozen after the original failure.

**VERIFIED proof.** Two paths sharing an interior event can be related by replacements entirely inside the two proper subintervals, by induction. For comparable interior vertices there is a saturated path through both, hence all paths visiting the same component are connected by replacements. The added faces join the components. The induction starts with cover links. Consequently every probe difference is a signed integer sum of faces. On an order with a bottom, a shift leaving those faces invariant has a unique integrated vertex potential once the bottom potential is fixed, since all paths to each vertex integrate identically. The only residual shifts are changes of frame.

**VERIFIED tests.** The missing ranks summed over the 32 orders are 339 and 101. All 64 cases need repair. Adding respectively 1014 and 562 terms of perimeter at most eight and six removes all missing rank. [Per order](repair.dat) gives dimension, trial, initial deficit, additions and largest added perimeter. [Results](repair.log). These are redundant generating sets. A deterministic tie breaker uses supplied vertex labels. Symmetrizing over equivalent paths could remove that choice at additional cost. No uniform perimeter bound holds across arbitrary orders since two long disjoint chains may need the entire cycle.

**UNRESOLVED.** A count of formal tiles does not yet measure physical area. Even on the product grid the embeddings $(u_i,v_j)$ in null coordinates with arbitrary strictly increasing u and v preserve the same order and all tile predictions but change the physical area $\Delta u\,\Delta v/2$ for metric $ds^2=-du\,dv$. Homogeneous density is extra structure. Confinement needs physical length and time, a conserved static source and its response, the appropriate large-loop limit and dynamical gauge dynamics. None follows from the finite positive ensemble here. An independent test should compare the same one-tile calibration on nested and distorted loops with physical area supplied separately by count rulers.

**VERIFIED replay.** Run bash replay.sh with the parent dependencies. [Lean](Loops.lean) checks frame composition and loop invariance with explicit algebraic assumptions, center identities, the area-power induction, grid count and a dimension recurrence. [Z3](repair.py) checks two tiled paths, a center witness, its removal, the star relation, rival positivity and its response gap. The Haar argument, induction over interval replacements, interpretation and limiting qualifications are analytical.
