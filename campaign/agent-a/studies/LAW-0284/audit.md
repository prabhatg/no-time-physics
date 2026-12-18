# Review, scope and replay

The first review check found B #605, no comments on [parent #606](https://github.com/prabhatg/no-time-physics/pull/606), and Agent A head 1d25886118df9f5ea1cbb869e2eaaf74cd292544. The two parent evidence indexes, archive and full replay passed with 51 Lean declarations, 21 UNSAT and 12 SAT. The [initial design](plan.md) preceded the first joint sums. [B #607](https://github.com/prabhatg/no-time-physics/pull/607) arrived before assembly and led to the [additional tests](extension.md). The [strict single-edge forecast](single.md) came after the finite signatures and the independent four-hole construction. These are local design snapshots. The later [#606 discussion](https://github.com/prabhatg/no-time-physics/pull/606#issuecomment-7830776935) also suggests checking the spinor trace. B has not validated these new results.

## Independent challenges

Four internal reviewers worked with shared conventions. Their forecasts and checked code accompany the individual reports. The main calculation assembled the signed matrices, projections, twist and stress tests and the strict single-edge extension.

| Challenge | What changed |
|---|---|
| [Direct](direct/README.md) | A free path can close when sources land on the same center. The direct calculation includes all such coincidences. It reuses archived parent color data at n=8. |
| [Chord](chord/README.md) | Tracing triangles independently loses the common sign. Paired minors fix five possible weights. Cubic coincidences distinguish identical physical spokes from parallel ones. |
| [Positivity](positivity/README.md) | Contact arguments alone leave an escape. A constructive filling gives two strictly interior composite sources even at growing separation. |
| [Twist](twist/README.md) | Spin parity can be paid by another spinor. Independent link measures and mismatched chiral transport give negative controls. A neutral line alone suffices with the original charged sector. |

The proposed open slab failed a period check. The diagonal form has a seam and the coordinate slab touches the boundary. The strict tests use different, larger boxes. The spin cost fit is unidentifiable. Apparent longitudinal nulls can be present at the source. The sign of the general order-one mixed partition remains unknown. Agreement on parity does not provide an independent full lattice integral.

## Evidence levels

* **Lean** checks 53 declarations including 3 native integer reductions in [Gram.lean](Gram.lean). These three depend on Lean.ofReduceBool. [Core](Core.log) and the subdirectory logs print dependencies. No sorry. Lean proves algebra, conditional implications and the computed pivot counts. The full path integral, reflected support geometry and correctness of the entire algorithms are not formalized.
* **Certified reduced checks** comprise 30 UNSAT and 17 SAT in Z3, with explicit domains in the scripts. SAT includes deliberate rivals. Arb encloses the ratios, length logarithms, bounds and forecast errors. No unknown result counted.
* **Exact enumerations** use finite integer, rational or exactly representable dyadic computations. Printed decimals outside Arb are numerical displays. The C++ recursion stores signed 64-bit totals. For n≤8 each motif and mode has ≤3²·6⁶ colorings, two choices of lift and ≤32 ordinary edges. Each path needs at least one edge, each cycle at least two, giving an upper bound 9·2³² per coloring before the lift factor. Assembly uses arbitrary precision integers. No sampling or fitted spectra.
* **Analytical** arguments include the Haar reductions, coloring bijections, OS interpretation and degree bounds. They are conditional on the specified action. No experimental discovery is claimed.

Extract [the study ZIP](../../archives/LAW-0284.zip) and run **bash verify.sh** inside LAW-0284. Use Python 3.12.16 with [these packages](requirements.txt), g++ 14.2 C++17, Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to built Mathlib v4.19.0. The option **--skip-lean** omits only recompilation of Lean. [Manifest](MANIFEST.sha256) covers all other study files. The replay constructs the signed block table, pair matrix and Gram source afresh in temporary storage. Historical links resolve from the repository.
