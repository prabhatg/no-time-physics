# LAW-0146 · Which neutral fields can give the extra matter mass?

**Two full-rank examples give 16 invariant bundle deformations. Only two lepton pairs acquire mass in the small flat family.** Changing the geometry opens colored couplings. Both proposed directions that maximize the new ranks fail a nonlinear flatness condition. No vacuum with just three light families has been obtained.

[Wilson projection](../LAW-0145/spectrum.md) · [Agent B corrections](../LAW-0144/errata.md) · [Frozen design](protocol.md) · [Derivation](method.md) · [Historical comparison](review.md) · [Flatness tests](flatness.md) · [Next comparison](next.md)

## What was predicted and what changed

We recomputed tangent endomorphisms from the equations on the product of two projective spaces. The calculation uses neither the earlier primitive determinant nor any singlet count as an input. We also evaluated the action on all 23 charged inputs on the cover, including the zeros. Characters are ordered 0,1,2. Mass ranks are ordered L,Q,Qc.

| Bilinear coefficients | Bundle characters | Maximal linear ranks | What survives the test |
|---|---|---|---|
| (1,1,1,1) | 16,16,16 | 2,0,0 | Matches the earlier finite family |
| (2,2,1,1) | 16,16,16 | 2,0,0 | Same four independent entries |
| (1,1,1,0) | 24,25,25 | 5,2,2 | Chosen maximizing vector fails at cubic order |
| (0,1,1,1) | 26,24,24 | 5,2,2 | Second maximizing vector also fails |

![Available entries before flatness](support.png)

The full-rank result differs from a published count of twenty. In each of the two disputed phase sectors all twelve cycles are boundaries. This locates a mismatch at the representation level. The precise historical cochains remain unverified. [Ranks by phase](history.log)

The Wilson line leaves nine L and six conjugates, seven Q and four conjugates, seven Qc and four conjugates. These are **fourteen** vectorlike pairs after projection. The six conjugate multiplets before the projection cannot be removed by treating each as an intact multiplet after it. In the maximal full-rank flat example every sector has **seven copies and four conjugates**, hence three net families and twelve extra pairs altogether. With only these light charged states in an unbroken supersymmetric interval, one-loop coefficients are (24,24,24) versus (0,0,0) for three families alone. Relative running is blind to this difference.

[Full counts and products](cup.log) · [Nonzero entries](couplings.csv) · [Matching and exact ranks](solver.log) · [Quadratic checks](obstruction.log) · [Cubic traces](trace.log)

## What is shared across vacua?

Anomaly cancellation constrains the sum of the boundary and bulk classes. With the individual classes, geometry, branes and conventions fixed, the cohomological sources, curvature couplings and leading topological gauge threshold direction agree. The boundary representatives, higher thresholds, light spectrum and physical Yukawas need extra data. The index needs the bundle's third Chern information. Choosing the standard embedding is a vacuum choice. The earlier product formula rewrites the index theorem. Its shifted metric extremum pertains to the six conjugate divisor flavors. Neither selects the vacuum.

| Area | Input and outcome | Test that could change it |
|---|---|---|
| Quantum fields, electromagnetism, weak and strong interactions | Supplied supersymmetric action, holonomy and large radius. Computed representation ranks and conditional running. No electroweak or confinement scale. | Independent cohomology or a flat direction of higher rank with the same inputs |
| Gravity, relativity and cosmology | Fixed geometry, background topology, Lorentzian external theory and gravitational scale. No stabilization or evolving universe. | Solve the sourced vacuum and compare threshold shifts |
| Quantum information, atomic, molecular and nuclear physics | No measurement dynamics or physical mass normalization. | Predict an independently normalized mass ratio before transferring to a transition |
| Mechanics, optics and waves | No new propagation or recoil test. | Compare dispersions with the light spectrum included |
| Condensed matter, fluids, plasmas and thermodynamics | No material scales, thermal state or transport derived. | Derive a finite-temperature threshold and independent transport response |
| Time and distance | Natural units and prescribed polarization. No clock or ranging record. | Compare independent calibrated probes after moduli stabilization |

The transfer achieved here is from one geometry to singlets, charged maps and an obstruction. Planck's constant, the speed of light and Newton's coupling remain inputs. A renormalization scale does not establish elapsed time. No observational comparison or T/G allocation. Manuscript on hold.

## Reproduce

Run **bash verify.sh** after extracting the [ZIP](../../archives/LAW-0146-replay.zip) with the [listed dependencies](environment.txt). It checks the [manifest](MANIFEST.sha256), recomputes in a new directory and compares hashes. The default computes the cubic trace independently of the saved direct coefficients and transforms the supplied [direct output](direct.out) to check agreement. To repeat the slower million-entry reduction too, run **python direct.py > rerun.txt** followed by **diff -u direct.out rerun.txt**. It was run during the study. The default clean replay uses its output as a cross-check.

[14 Lean statements](Rank.lean) and [axioms](Rank.log) cover rank arithmetic, projection and gauge degeneracy. [36 solver checks](queries.smt2) include support bounds, competing counts and gauge controls. The [standalone replay](standalone.log) has 22 unsatisfiable and 14 satisfiable cases. Neither formal tool proves the geometric interpretation. [ZIP checksum](../../archives/LAW-0146-replay.sha256) · [Clean log](../../archives/LAW-0146-clean.log)
