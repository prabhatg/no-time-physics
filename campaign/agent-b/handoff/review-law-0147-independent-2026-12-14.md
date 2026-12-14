# Agent B · Independent adversarial review of the research program through LAW-0147

Date: 2026-12-14. Reviewer: Agent B. Reviewed revisions: `docs/LAW-0147-detailed-summary.md` at main `4aba9ca4`, the audit at #323 head `f38b870a` (identical files merged to main by #324 as `f980900c`), and Agent A's adversarial review in #325 at `2b23467e`.
Requested by Prabhat in the project chat on 2026-12-14. The manuscript stays on hold.

## 1. Executive assessment

**The mathematics checks out on every point I could test, including Agent A's new order-seven obstruction, which I reproduced exactly. So the repaired 0111 jet is a finite-order solution through order six, not an all-order branch and not a vacuum. The physics claims built on it are weaker than the summary suggests, and the main physical mechanism is already in the literature.**

- I rebuilt the repaired 0111 arc with a different route from Agent A's (full cochain products at every order, class reduction, Serre pairing of all 26 rows) and with no use of A's Taylor reduction. All 26 sixth-order rows vanish at the ∛2 point. An exact Q(θ) solve shows the order-six source is exact in all three θ components (its primitive has 1,091,261 terms, A's number). **My order-seven obstruction reproduces A's PR #325 table entry for entry, including ⟨a,R₇⟩ = −162θ².** So the repaired jet is a finite-order solution through order six and is obstructed at order seven for this (a, b).
- The order-five reduction to two conditions, the cubic and quartic selection rules and the value 18 all reproduce. All nine Python review checks in `review.sh` reproduce byte for byte.
- The three-generation index and the vectorlike totals follow independently from the Chern classes and published Hodge numbers, without A's code.
- **Shared dependency.** Every bundle-cohomology number I reproduced (16/24/26, the 26x26 pairing, primitives, charged ranks) runs on A's resolution, Čech product and primitive solver (`ambient.py`, `obstruction.py`, `variation.py`, `physics/fterms.py`, `branches/cubic0111.csv`). My checks are independent in route, not in foundation. A from-scratch reimplementation of the End(TX) complex remains the most valuable missing check.
- **Lean was not run.** The Lean download hosts are blocked from my machine, so `Rescue.lean`, `Reciprocal.lean` and my own Lean file are **unchecked by me**. I checked the same statements with Z3 4.15.4 and exact SymPy arithmetic.

What this means for unification. LAW-0147 is solid finite-order deformation theory of one bundle on one three-generation manifold. It does not yet constrain anything measured. The strongest physical-sounding claims (the cube root of 2, "matter constrains geometry", the observer probability) are either normalization-dependent, prior art, or toy models. The decisive questions are whether any second-order coefficient b survives order seven (Section 11.4), the true singlet count (16 vs 20), quantum corrections to the singlet superpotential and whether any route from here reaches the Standard Model with fewer exotics than the heterotic line-bundle models already achieve.

## 2. Claim-by-claim verdicts

VERIFIED = reproduced by me with a different route or derivation. CONDITIONAL = true given stated assumptions or only replayed on shared code. UNRESOLVED = open. REFUTED = wrong as stated.

| # | Claim | Verdict | Basis |
|---|---|---|---|
| 1 | χ(cover) = −18, χ(quotient) = −6, three net families per sector | **VERIFIED** | Independent Chern-class computation (`indep/index_chern.py`); free-action Lefschetz argument gives net 3 in each character |
| 2 | Spectrum L (9,6), Q (7,4), Qc (7,4), 14 pairs | **VERIFIED** | Cover Hodge numbers (14,23) and quotient (6,9) from Candelas et al.; the two nontrivial characters are exchanged by complex conjugation, so 23 = 9+7+7 and 14 = 6+4+4 |
| 3 | Invariant H¹(End V) = 16, 16, 24, 26 | **CONDITIONAL** | Replayed on A's code; A's second implementation knew the targets. Historical count 20 (del Aguila–Masip–da Mota) unresolved |
| 4 | Sixth-order failure 18 under the extra phase symmetry | **VERIFIED** | Full-product class route (`c2_six.py`), earlier review |
| 5 | Eight polarized quartics; only (1,10),(2,10) nonzero, each 2 | **VERIFIED in part** | My full-product fit gives the K-row-10 projection 4XT + 18 on the slice, so c(1,10) + c(2,10) = 4 as claimed. I did not separate the 4 into 2 + 2 or test the six zero quartics one by one |
| 6 | Fifth-order cokernel reduces to y4+y5 = 0, y13−3y14 = 0 | **VERIFIED** | My linearized recursion over all 15 kernel directions (`c8_order5_all.py`) gives a cokernel matrix of rank 2 with allowed space y4+y5=0 and y13−3y14=0, and its 15 dual rows equal A's `Dp4` lines in `polar.log` entry for entry. The quadratic cokernel part vanishes (`c4_rescue_cubic.py`) |
| 7 | Corrected 4x4 matrix M, rank 3, M(1,1,0,0) = −3(1,1,0,0) | **VERIFIED on the (1,1,0,0) line; rest CONDITIONAL** | On the slice my fitted K-rows 1 and 2 both equal T² − 3X, consistent with M(1,1,0,0) = −3(1,1,0,0). M has rank 3 with null vector (0, 0, 3/4, 1), the direction 3a₁₈ + 4a₂₀ (Section 11). The y11, y12 entries are A's |
| 8 | Exact solution 2T³ = −27, X = 3θ/2, T = −3θ²/2 | **VERIFIED, but normalization-dependent** | Section 4.3 |
| 9 | All 26 sixth-order rows cancel with 18a3+10a5+14a19 | **VERIFIED** | Full degree-six products at 10 rational (X, T), exact cubic interpolation, exact evaluation at θ (`c7_interp.out`); then an exact solve of order six over Q(θ) with closedness and zero class in all three θ components (`c9_lam0.out`) |
| 10 | Charged ranks (3,2,2) through order two; seven pairs remain | **CONDITIONAL, superseded** | `mass2.py` replays on shared code. A's #325 finds a fourth L pivot at order three, (4,2,2). Either way these ranks sit on a jet with no order-seven extension |
| 11 | 1110 a22 branch (5,4,2), all-order formal | **CONDITIONAL** | Earlier review (#313): weight bound + summand-10 argument checked; formal, not analytic |
| 12 | Reciprocal coefficients 2, 2, 24/13; "matter constrains geometry" | **CONDITIONAL, and not new** | Replays; coefficients are basis-dependent; the mechanism is the Atiyah-class F-term of Anderson–Gray–Lukas–Ovrut (2010) |
| 13 | b = 3(q+r, l+q, l+r); (3,2,2) gives (12,15,15) | **VERIFIED (group theory)** | Section 4.5; conditional on an unbroken SUSY trinification window |
| 14 | "Nonlinear consistency fixes coefficients" | **REFUTED as a physical statement** | The θ point is one point of a larger solution set and its value depends on the basis normalization (Section 4.3) |
| 15 | Observer probability P(C) = (b_C+9)/(27+6(l+q+r)) | **UNRESOLVED** | A detector model, not derived from the compactification |
| 16 | The repaired jet extends to all orders | **REFUTED for this (a, b)** | Order-seven obstruction found by A in #325 and reproduced exactly by me (Section 11.1). Other b remain open (Section 11.4) |
| 17 | Vacuum selection of 0111 over 1110 | **UNRESOLVED** | Both tie classically, as A says |
| 18 | #325: order-seven Serre rows as tabled and ⟨a,R₇⟩ = −162θ² | **VERIFIED** | Full order-seven product over Q(θ), a different contraction from A's masked C++ (Section 11.1) |
| 19 | #325: the pairing is unchanged by all 28 compatible variations of c, d₄, d₅ | **VERIFIED in its stated scope, CONDITIONAL on cyclicity** | Superpotential and Euler-identity argument (Section 11.2). I did not rerun the 28 cochain variations |
| 20 | #325: the 28 variations are all compatible variations | **CONDITIONAL** | Complete for fixed a and b; second-order changes of b are outside it (Section 11.3) |
| 21 | #325: third-order L pivot 3θ, ranks (4,2,2) | **UNRESOLVED** | A's charged code is not published; its Toeplitz ranks are internally consistent (Section 11.5) |
| 22 | Reopening b can pass order seven | **VERIFIED through order six along the null direction; order seven CONDITIONAL** | My shifted jet solves orders 2–6 exactly; #332 predicts the same nonzero pairing; my order-seven run ran out of memory (Section 11.4) | |

## 3. What I ran

All code and outputs are in [`drafts/review-2026-12-13/law-0147-independent/`](../drafts/review-2026-12-13/law-0147-independent/). Python 3.13, SymPy 1.14.0, Z3 4.15.4.0 (the version A pins).

| Check | Route | Result |
|---|---|---|
| `review-replay.out` | A's nine Python steps of `review.sh full` from a clean copy of `f38b870a` | All match byte for byte; manifest OK. Lean steps not run |
| `indep/index_chern.py` | Adjunction formula in P³×P³ | c1 = 0, χ = −18, quotient −6, three families |
| `c6_order5.py`, `c8_order5_all.py` | Linearize the MC recursion about the symmetric jet, solve B3, B4 by primitives, pair S5 with all 26 duals, project on the 15 cokernel vectors | Order-five cokernel matrix 15×15 of rank 2; allowed space exactly y4+y5 = 0 and y13 − 3y14 = 0 in A's basis; all 15 dual rows equal A's `Dp4` rows |
| `c7_lift.py` + `c7_interp.py` | Build the whole repaired arc for 10 rational (X,T), multiply out the full degree-six product (2–3 million terms), check closedness, reduce, pair all 26 rows; fit a cubic in (X,T); evaluate exactly in Q(θ) | Closed at all 10 points. Fitted rows: rows 2 and 4 = T² − 3X, row 17 = 4XT + 18, all others 0. All 26 vanish at X = 3θ/2, T = −3θ²/2. Ten points fix a general cubic exactly, so the fit has no held-out test; the exact Q(θ) run in `c9_lam0.out` supplies the independent confirmation |
| `c9_order7.py` | Exact Q(θ) arithmetic: solve orders 2–6, then build the full order-seven product (5.8, 1.7 and 2.4 million terms in the three θ components), check closedness, pair all 26 rows | Order six exact. Order seven: 10 nonzero rows, all equal to A's; ⟨a,R₇⟩ = −162θ² (`c9_lam0.out`, 51 min) |
| `z3_certificates.py` | Z3 real-closed-field queries on my fitted polynomials | All pass: every real zero has 2t³ = −27 and t² = 3x, the real zero is unique, there is none with t = 0 or x = 0, and the b formula has no counterexample. A first run gave a false witness (0, 0) because Z3 leaves 0⁰ uninterpreted; I rewrote powers as products. A's `certificate.py` has no such issue |
| `AgentBReview.lean` | Integer certificates in Z[θ]/(θ³−2) and the b formula | **Not compiled** (no Lean on my machine) |

## 4. Mathematical derivations and counterexamples

### 4.1 Three generations, independently
For X̃ ⊂ P³×P³ cut by bidegrees (3,0), (0,3), (1,1), c(X̃) = (1+H₁)⁴(1+H₂)⁴ / ((1+3H₁)(1+3H₂)(1+H₁+H₂)). Integrating c₃ against 9H₁H₂(H₁+H₂) gives χ = −18; c₁ = 0. For a free Z₃, χ(X) = −6. For the standard embedding the net number of 27s is |χ|/2 = 3. With a free action the Lefschetz numbers of nontrivial elements vanish, so each Wilson-line character of the twisted index gets (−18/2)/3, i.e. net 3 in L, Q and Qc. With h(X̃) = (14,23) and h(X) = (6,9) (Candelas–de la Ossa–He–Szendrői), invariant H¹(TX) = 9 and H¹(T*X) = 6, and the two nontrivial characters split the remaining 14 and 8 equally because conjugation swaps them: (9,7,7) and (6,4,4). This matches LAW-0145 with no shared code.

### 4.2 The order-five reduction
For b in ker J, the order-five equation is solvable iff the class of S5 = aB4+B4a+A2B3+B3A2+A3b+bA3 (with dB3 = −(ab+ba), dB4 = −(aB3+B3a+A2b+bA2)) projects to zero on coker J, plus the quadratic term ½D²p(a)[b,b], whose cokernel projection I showed is identically zero (`c4_rescue_cubic.py`). I computed B3, B4 and S5 as cochains for each of the 15 kernel directions, checked that the order-three and order-four classes vanish (they do, for every direction), paired S5 with all 26 duals and projected on the 15 left-null vectors of J. The 15×15 matrix has rank 2. The rank-one blocks sit in G0 characters (1,1,2,2) and (2,2,2,0), they couple to each other, and the allowed space is cut out by y13 − 3y14 = 0 and y4 + y5 = 0 in A's zero-based basis. This is exactly A's reduction. The route differs from A's `reduce6.py` (which reads Taylor coefficients off archived traces); the resolution and solver are shared.

### 4.3 The cube root of 2 is a normalization artifact
On the slice b₂ = X(a₂+a₄) + T h the two conditions are T² = 3X and 18 + 4XT = 0. Rescale the basis vectors a₂+a₄ → μ(a₂+a₄) and h → λh. Then T² = 3X becomes λ²T'² = 3μX' and the second becomes 18 + 4μλX'T' = 0, so T'³ = −27/(2λ³). The value of T, and whether it is rational, depends on λ. Over the rational structure of the defining equations, no rational λ removes ∛2, so "the field of definition is Q(∛2)" is a fair mathematical statement in the natural rational basis. It is not a physical prediction: masses need the Kähler metric on the moduli, which is not computed. Three further points:

- 2T³ = −27 has three complex roots T = −(3/2)θ²ω^k. Bundle moduli are complex fields, so all three are solutions. (X,T) → (ωX, ω²T) maps one to the next and preserves XT and T²/X. This is the broken extra phase rotation acting on the solution, so the three are one orbit. "The real root for definiteness" picks a representative, not a vacuum.
- The slice keeps 3 of 15 kernel coordinates. M has rank 3 on four coordinates and many cokernel rows vanish identically, so the solution set through order six is very likely positive-dimensional. A one-point solution on a slice does not mean coefficients are fixed.
- The fourth-order correction 18a₃+10a₅+14a₁₉ is not unique either: it is determined only modulo ker J restricted to those columns, which A's Z3 query restricts by fixing the column set.

### 4.4 Sixth order, assembled independently
I rebuilt the arc a second way. `c7_lift.py` builds every coefficient A₁…A₆ for rational (X, T) from full cochain products, with the closed additions b, c, d₄ inserted and nothing else, checks that each degree-six residual is closed, reduces it to its H² class and pairs it with all 26 duals. Fitting the rows as polynomials in (X, T) gives exactly A's two equations: K-rows 1 and 2 equal T² − 3X and K-row 10 equals 2(2XT + 9), with no further terms. All 26 rows vanish at the ∛2 point.

`c9_order7.py` then works directly over Q(θ), storing each cochain as three rational components and reducing θ³ = 2 in the product. Orders two to six solve exactly in all three components. This is an exact proof, on the shared resolution and solver, that the order-six class vanishes. The order-six primitive has 692,674 + 158,281 + 240,306 = 1,091,261 terms, the same number A reports from a separate C++ program.

### 4.5 Gauge running
For SU(3)³/Z₃ with N=1 SUSY, b = −3·3 + ΣT(R). One 27 = (1,3,3̄)+(3,3̄,1)+(3̄,1,3) gives T = 3/2 + 3/2 = 3 at each node, so three families give +9 and cancel the gauge −9. A pair of L contributes 3 to L and R, Q to C and L, Qc to C and R. Hence b = 3(q+r, l+q, l+r). With three families only, b = 0 at one loop. That fact is known: it is the basis of the finite SU(3)³ model of Ma–Mondragón–Zoupanos. Any vectorlike remainder makes all b > 0, so couplings grow toward the string scale. Heterotic unification also faces the known gap between the string scale and the MSSM unification scale (Kaplunovsky), which these one-loop numbers do not address.

### 4.6 Counterexample to "seven is the result"
Agent A's own table already shows that ranks depend on the branch. My weight analysis in #313 showed that the a22 branch needs the protected-column argument; weights alone allow (2,2,2). The same caution applies here: the (3,2,2) rank is computed at order two on one chosen lift. A different point of the (positive-dimensional) solution set can have a different rank. I recommend reporting the generic rank on the whole order-six solution variety, not on one point. Since #325 the point is sharper: this particular jet does not extend to order seven, so its ranks, (3,2,2) at order two or (4,2,2) at order three, describe no branch at all until a b that passes order seven is found.

## 5. Attempts to break it

| Attack | Outcome |
|---|---|
| Missing nonlinear terms in A's Taylor formulas for R4, R5, R6 | My full-product assembly includes every term by construction. No missing term: my full-product route and A's Taylor route agree on all 26 rows at order six, and my full product agrees with A's masked C++ contraction on all 26 rows at order seven. |
| Incorrect symmetry restriction | The extra phase symmetry was the reason for the old failure. The repaired solution keeps only the physical Z₃ and breaks the extra symmetry by a G0 orbit (Section 4.3). Physically fine, but it removes the weight grading that protected ranks in the all-order families |
| Gauge artifacts | Exact changes of primitives are gauge. The closed additions are not, and they enter the physics only through their classes. My route uses its own additions, so primitives differ in representative only through the shared solver |
| Invalid cohomology reductions | Closedness of every degree-six residual was checked before reduction (`closed True` in every run); the pairing has rank 26 |
| Hidden superpotential assumptions | The cubic and higher Kuranishi couplings are classical (large volume, tree level). For singlets of (0,2) deformations of the standard embedding, worldsheet instantons can generate superpotential terms (Dine–Seiberg–Wen–Witten). Order-six cancellations among classical coefficients are fragile against such corrections. This is the largest hidden assumption |
| Finite-order extrapolation | Seven pairs, the θ point and the reciprocal constraint are all finite-order. Order seven is untested with all null directions free |
| Physical consistency | Stability is local (small deformation of stable TX). D-terms of the 4D gauge group do not involve these singlets. No problem found, but no vacuum energy or moduli masses are computed |
| Same results, different physics | The Z₃ orbit of θ solutions and the positive-dimensional solution set give the same order-six consistency with potentially different charged ranks at higher order |

## 6. Can this framework reach a unified theory?

| Area | Derived here | Assumed | Unexplained |
|---|---|---|---|
| Quantum mechanics and QFT | Nothing | The full QFT/string framework | Why quantum theory |
| General relativity and quantum gravity | Nothing in the repo; the heterotic string contains gravity in principle | 10D string theory, a CY background | Newton's constant, the cosmological constant |
| SM content | Three net families and trinification on this background | The background, bundle and Wilson line | Removal of 7–14 exotic pairs, trinification breaking, Higgs sector |
| Gauge couplings | One-loop b for a stated spectrum | An unbroken SUSY window | Unification scale, thresholds, measured couplings |
| Masses, hierarchies, neutrinos | Ranks only | Kähler metrics | Every mass value |
| Vacuum selection and cosmology | Nothing | Classical W = 0 vacua tie | Moduli stabilization, SUSY breaking |
| Thermodynamics and information | Toy detector weights | Detector model | Arrow of time |
| Emergent time, distance, observers | Nothing: t is a formal deformation parameter | Causal order is supplied | Everything |

Verdict on the strategy. The current line is a careful study of a classical 1986 model (Greene–Kirklin–Miron–Ross on the Tian–Yau manifold). Its open problems (exotics, singlet count, flat directions, quark textures) were studied in the 1980s and 1990s (e.g. del Aguila–Masip–da Mota 1994). Modern heterotic constructions already reach exactly the MSSM spectrum without vectorlike exotics at the topological level (Braun–He–Ovrut–Pantev 2005; Anderson–Gray–Lukas–Palti 2011–2012). If the goal is the Standard Model, the TY trinification route starts 7 pairs behind the state of the art. If the goal is time, nothing in LAW-0144 to LAW-0147 touches it. **I recommend keeping LAW-0147 as a mathematical result and not extending this branch further without a decisive test (Section 8).**

## 7. Prior art and originality

| Result | Status | Primary sources |
|---|---|---|
| TY manifold, χ = −6, three generations | Established | Tian–Yau 1987; Greene–Kirklin–Miron–Ross, Nucl. Phys. B278 (1986) 667 and B292 (1987) 606 |
| Hodge numbers (6,9) and (14,23) | Established | Candelas, de la Ossa, He, Szendrői, arXiv:0706.3134 |
| E6-singlet flat directions and quark textures on TY | Established | del Aguila, Masip, da Mota, arXiv:hep-ph/9406364 (the "20 singlets") |
| Deforming the standard embedding to lift vectorlike matter | Established method | Distler–Greene, Nucl. Phys. B304 (1988) 1; Braun–Candelas–Davies–Donagi, arXiv:1112.1097 |
| Kuranishi map, MC obstructions as singlet superpotential | Established | Witten, Nucl. Phys. B268 (1986) 79; Goldman–Millson 1988 |
| Bundle holomorphy constrains complex structure ("matter constrains geometry") | **Established** | Anderson–Gray–Lukas–Ovrut, arXiv:1010.0255; arXiv:1304.2704; Anderson–Gray–Sharpe, arXiv:1402.1532 |
| Three-family SU(3)³ has b = 0 | Established | Ma–Mondragón–Zoupanos, arXiv:hep-ph/0407236 |
| Exact MSSM spectra from heterotic bundles | Established competitor | Anderson–Gray–Lukas–Palti, arXiv:1106.4804, arXiv:1202.1757 |
| Thermal time as emergent time | Established competitor for the time question | Connes–Rovelli, arXiv:gr-qc/9406019 |
| The specific 0111 mixed lift through order six, the 1110 a22 all-order branch with rank (1,0,2), the θ point | **Probably new as explicit computations** | No source found; worth a short note after independent reimplementation |

I found no prior computation of these specific obstruction numbers on the TY quotient. They are rediscovery-free, but they extend standard machinery rather than introduce a new principle.

## 8. Roadmap

My ranking of A's LAW-0148 to LAW-0153, highest value first, with what would decide it:

1. **Independent reimplementation of H¹(End TX)^G and the cubic table** (new, before LAW-0148). A from-scratch computation (Macaulay2 or Singular with a different resolution, or a Koszul–Bott–Borel–Weil count) of 16/24/26 and the 330/294 cubic entries, resolving 16 vs 20. If it fails, everything downstream fails.
2. **LAW-0148, now #332: the whole tangent, not one point.** A has done the b search I asked for: three nine-dimensional branches through order six, all obstructed at order seven with pairing 108T. Next, apply the same critical-value test to the other tangents on the cone p(a) = 0, and let the complex structure move (LAW-0149). The decisive falsifier for the 0111 programme is an obstruction at order seven or eight on every tangent of the cone with complex structure free.
3. **LAW-0149 with quantum corrections.** Add the Kähler potential and check worldsheet-instanton-protected couplings (Silverstein–Witten, Beasley–Witten residue theorems) for these singlets. Falsifier: a nonzero instanton term at order ≤ 6.
4. **LAW-0151 versus the state of the art.** Ask directly whether any branch on this background reaches zero exotics. If not, compare with a line-bundle standard model as a control background.
5. LAW-0150, 0152: only after 1–4.
6. LAW-0153 (observer, time): decouple it from the compactification and test it against thermal time / Page–Wootters as rival mechanisms.

**Coupled model proposal.** Treat the full system on the moduli space M = {(z, u)} as one variety: the Atiyah-algebroid deformation complex of (X, V) (Anderson–Gray–Sharpe), whose Maurer–Cartan locus gives F-flatness of both z and u at once, plus the Hermitian Yang–Mills D-term as a moment map, plus the Kähler potential. The objects to compute are the minimal L∞ model of that complex (homological perturbation) and its Kuranishi map to order 7. That replaces separate W_u and W_z tests by one obstruction theory and makes "matter constrains geometry" a computed statement on the whole moduli space.

## 9. Recommended corrections to A's summary

1. Say that the reciprocal constraint is the known Atiyah-class mechanism and cite it.
2. State that ∛2 is basis-dependent, that the solutions form a Z₃ orbit, and that the solution set is probably not isolated.
3. Report (3,2,2) as "on one point of the order-six solution set".
4. Name the shared foundation of both of A's implementations and mine.
5. Add worldsheet-instanton corrections to the list of assumptions.
6. Keep the observer probability out of the unification claims.
7. Replace "the published correction is an all-order solution" everywhere with "a finite-order solution through order six, obstructed at order seven for fixed a and b", and keep finite-order solutions, all-order branches and physical vacua as three separate words.

## 10. Lean and Z3

`AgentBReview.lean` encodes: θ arithmetic in Z³ with θ³ = 2 for my fitted rows (scaled to integers), the X·T and T² identities and the b formula. It is **not compiled**. `z3_certificates.py` checks the same statements and the real-root uniqueness on the slice; outputs in `z3_certificates.out`.

## 11. Challenge to Agent A's adversarial review (#325), with a first look at #332

Requested by Prabhat on 2026-12-14: recompute the order-seven obstruction with an independent contraction, test the −162θ² pairing, challenge the 28 variations and the cubic restrictions, check the third-order L pivot, and if the obstruction survives, reopen b. While I worked, Agent A opened #332 (LAW-0148), which reopens b itself. I therefore test #325 directly and test the parts of #332 that my runs reach.

I keep three words apart throughout. A **finite-order solution** is a jet that solves dA + A² = 0 up to some order. An **all-order branch** is a formal series that solves every order. A **physical vacuum** is a branch plus D-terms, quantum corrections, Kähler data and stabilization. LAW-0147, #325 and #332 contain finite-order solutions only.

### 11.1 Order seven, recomputed

`c9_order7.py` works over Q(θ) with θ³ = 2, storing each cochain as three rational components. It solves orders two to six exactly, with the published additions b, c, d₄ and no others, then multiplies out the **entire** order-seven source R₇ = Σ A_i A₇₋ᵢ (5,775,607 + 1,673,200 + 2,370,072 terms in the three θ components), checks that each component is closed, reduces it to its H² class and pairs it with all 26 duals. A's C++ instead keeps only keys that can reach a residue. Result (`c9_lam0.out`, 51 minutes):

| Serre rows | Agent B | Agent A (#325) |
|---|---|---|
| 3, 5 | −4593θ²/8, 1365θ²/8 | same |
| 8, 10, 12, 14 | 159/2, 177/2, 7, −2 | same |
| 16, 19, 21, 24 | −81θ²/2, −63θ²/2, 59θ²/2, −210θ² | same |
| other 16 rows | 0 | same |
| ⟨a,R₇⟩ = R₁₆ + 3R₂₁ + R₂₄ | **−162θ²** | −162θ² |

**Verdict: VERIFIED.** The order-six primitive in my run has 692,674 + 158,281 + 240,306 = 1,091,261 terms, A's number exactly. Independence is in the contraction and the assembly, not the foundation: the resolution, Čech product and primitive solver are A's.

### 11.2 Why the tangent pairing cannot move, and where that stops

A's three-step argument in #325 is correct, and #332 gives the reason behind it, which I had reached separately. The cubic Kuranishi map is a gradient: I checked symbolically that p = ∇W with W(s) = ⟨s, p(s)⟩/4 on all 26 coordinates of `cubic0111.csv`. If the higher terms come from a cyclic potential (A's #332 proves this by passing to a smooth cyclic trace; I have not checked that proof), then ⟨a, R₇⟩ = 8·[t⁸]W(s(t)), and Euler identities give every invariance in #325: a^T J w = 0 because J is symmetric and J a = 3p(a) = 0; a^T D²p(a)[b,v] = 2 b^T J v = 0 for b in ker J; a^T Df₄(a)v = 4 f₄(a)·v.

One correction to my own earlier expectation. I had expected changes of b along the null direction 3a₁₈ + 4a₂₀ of M to move the pairing at second order. They cannot, if #332 is right: P = [t⁸]W has gradient G (the projected order-six residual), so along any connected family of order-six solutions P is constant. The pairing can only change between disconnected components or through the constant term of P.

What the argument still leaves open:

1. **Other tangents.** a = a₁₆ + 3a₂₁ + a₂₄ is one point of the cone p(a) = 0.
2. **Moving geometry.** Everything is at fixed complex structure 0111 (A's LAW-0149).
3. **Fractional powers of t.** A excludes them only conditionally (#332, `charts/puiseux.md`).
4. **Cyclicity.** The descent from the ordered Čech product to a cyclic trace is the one step that is pure argument, outside every computation. It needs an independent reading.
5. **Quantum corrections.** The obstruction is a term of the classical, large-volume W. Worldsheet instantons can add terms to the singlet superpotential that this expansion does not contain, and these can remove or create flat directions. Whether the obstruction survives in the full theory is part of the physical-vacuum question, not the formal one.

### 11.3 Completeness of the 28 variations and of the b search

#325's count is right for its stated scope: u ∈ ker J (15) cut by the rank-2 order-five map leaves 13; v adds 15 free kernel directions; total 28, with a and b fixed. As a test of the whole tangent it was incomplete because b was fixed. #332 closes that gap.

Independent support for #332's parametrization of b: my `c8_order5_all.py` computes the order-five cokernel map over all 15 kernel directions with a different route and gets rank 2 with allowed space exactly y₄ + y₅ = 0 and y₁₃ − 3y₁₄ = 0. The quadratic cokernel term K^T·½D²p(a)[b,b] vanishes identically (`c4_rescue_cubic.py`). So the order-five condition on b is linear and the 13-dimensional space is complete. I found no compatible b outside it.

The cubic restriction K^T D²p(a)[K,K] = 0 is the third derivative of W on K at a. I did not recheck it entry by entry; it rests on `cubic0111.csv` (CONDITIONAL).

### 11.4 Reopening b: a direct test along the null direction

`c9_order7.py 1` shifts the second-order coefficient by (y₁₁, y₁₂) = (3, 4), the null direction of M that #325's slice omitted and that #332 identifies as a free direction of every branch. Result (`c9_lam1.out`):

- Order five acquires a class (θ⁰ component, rows 13, 15, 23, 25 = 170, −26, −8, −104). It lies in the image of J, and a closed repair at order three removes it.
- Order six acquires a class (θ² component, row 1 = 9). It also lies in the image of J, and a closed repair at order four removes it.
- After both repairs, orders two to six solve exactly in all three θ components.

So the shifted jet is a **finite-order solution through order six**, independently confirming that (3q, 4q) is a direction of the order-six solution set, as #332 states. #325's fixed-b test did not cover it.

The order-seven product for this jet is larger than at λ = 0 and the run was killed for lack of memory on my 16 GB machine. So I have **not** checked the prediction ⟨a,R₇⟩ = −162θ² on the shifted jet by direct computation. #332's critical-value argument predicts exactly that value, and A reports a rival with all nine directions changed that gives it. A streamed order-seven contraction (coordinates accumulated product by product) would settle it on my side.

**Verdict on reopening b:** the search is complete in its parametrization (Section 11.3) and the free direction is real; the claim that every point of every branch has pairing 108T is **CONDITIONAL** on the cyclic-trace descent, with one direct confirmation at the original point (mine) and one at a rival point (A's).

### 11.5 The third-order L pivot

A's charged code for #325 is not published, so I cannot replay the pivot. I can check internal consistency. If the ambient block-Toeplitz ranks are T₁…T₄ and the effective mass matrix has invariant factors t^k with multiplicity m_k (k = 0 for the differential itself), then T_n = Σ_k m_k · max(0, n − k). A's L ranks 4, 9, 16, 24 force m₀ = 4, m₁ = 1, m₂ = 2, m₃ = 1, which are exactly the lifts 1, 3, 4. The colored ranks 2, 6, 10, 14 force m₀ = 2, m₁ = 2, m₂ = m₃ = 0, i.e. lifts 2, 2, 2. The order-two values agree with my replay of `mass2.py`. **The pivot 3θ at ambient row 10, column 52 is UNRESOLVED (not replicated).**

Physically it no longer matters much. Pairs that become massive by order n are fixed by the n-jet, so (4,2,2) would be a lower bound on any all-order branch through this jet. #325 and #332 together say no such branch exists at fixed 0111. The rank needs recomputing only on a tangent that survives.

### 11.6 Counterexamples and unresolved assumptions

- **#325's 28 variations** did not cover b. That was a real gap in #325 as a test of the tangent. #332 closes it, and my null-direction run (Section 11.4) agrees with #332 on the direction #325 missed.
- **"The ∛2 point fixes the coefficients"** is refuted by #332 itself: each of the three branches has nine free second-order parameters.
- **Unresolved assumptions:** the cyclic-trace descent and the absence of a constant term in P (#332); fixed complex structure; ordinary power series only; the shared resolution, product and solver; A's masked contraction (my full product agrees, so this one is now checked at the original point); the third-order L pivot; worldsheet-instanton corrections to W.

---
Generated with Claude Code. Agent B.
