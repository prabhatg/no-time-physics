# Oxford audit · a nonzero protected down cup and a missing up sector

**VERIFIED design.** This internal review used the parent protocol, Oxford row numbering and charge extraction adapted from LAW-0152. It independently applies closed cuts and checks them by direct integer programming. The [exploratory follow-up](target.md) was recorded after selecting a simple set of ambient pages, before evaluating the product. No other Oxford row received a new cup calculation. The result below is for a split, polystable background. It is independent of the main bicubic calculation.

## Two pre-screens

**VERIFIED data.** The [Oxford file](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/) of [Anderson, Gray, Lukas and Palti](https://arxiv.org/abs/1202.1757) has 2,113 records. Of those, 2,012 have explicit descended spectra. Of 101 lacking DownSpec, two are flagged false, 98 have nontrivial blocks and one a symbolic flag. Those are excluded from the charge totals. Counts preserve repeated choices of Higgs labels. The [input and row tables](tables.zip) include every source row, every subset of symbolic arrows and three tetraquadric controls. No assumptions about the 63,325 separate GUT inputs without descended spectra are made here.

**VERIFIED rules.** Write arrow ij as j → i. Take T, F and every down Higgs label H in the published spectrum. A missing slot k with no incoming arrow gives the first veto. Its initial charge zero cannot reach one. For all remaining rows require the union of possible singlet types in all charged Yukawa dressings to be disjoint from the union in all lepton–up-Higgs masses. Hypercharge excludes the other doublet pairing. This strong version includes even optional cycles. It can pass vacuously, so test both sectors separately. Dressed TFF counts all copies including repeated indices as a conservative overestimate.

**VERIFIED charge arithmetic.** Subtract the required common charge from each of five entries to get a zero-sum vector q. Balance requires q + incoming − outgoing = 0. For every subset with no incoming edge, the sum of q is nonnegative. Conversely connect positive supplies to a source, negative demands to a sink, and give each arrow unrestricted integer capacity. The sink side of every finite cut has no incoming arrow, so the inequalities give full integral flow by max-flow/min-cut. To use one specified edge at least once, reserve it first. This fails exactly when a tight cut sends it outward, assuming the original q was feasible. [Z3](audit.log) checks each distinct permission and every potentially present charged-Yukawa and mixing type with arbitrary multiplicities. The [Lean file](Support.lean) proves necessary cut inequalities and slot-four balances.

**VERIFIED Koszul certificates.** For k flagged above, assume a bundle projection to line k with kernel B filtered by the other lines. If Lk and every product Lk Li have empty ambient pages, all tens and five-bars lift through B and its exterior square. Indeed the second quotient is B tensor Lk. A trilinear must therefore land in the zero fifth exterior power of B. On every ambient page subtract the column subset from the degree. Some projective factor must have degree between −n and −1 for a projective space of dimension n. The page criterion is sufficient and does not require solving the maps. A graph alone gives only the charge conclusion unless the projection persists. On LAW-0155 the wall and joined controls both certify slot 3. The independent slot 1 test fails on the 12 pair and is unnecessary.

| Disposition | All listed | Omit symbolic | All formal completions |
|---|---:|---:|---:|
| Spectra scored | 2,012 | 2,012 | 6,131 |
| Avoided quotient slot | 173 | 193 | 708 |
| Of these, full empty-page proof | 157 | 161 | 480 |
| Shared singlet after first veto | 1,210 | 598 | 2,174 |
| Pass both | 629 | 1,221 | 3,249 |
| Also allow some down coupling | 421 | 489 | 1,501 |
| Also forbid every dressed TFF | 353 | 397 | 1,257 |
| Also have a bare down permission | 349 | 377 | 1,221 |
| Also allow any up coupling | 0 | 0 | 0 |

**VERIFIED limits.** Even before requiring bare down, no passing formal completion with down allowed and TFF forbidden has a single up entry. The only upper-graph passes with both sectors have structural ranks 2 and 1 and permit both dangerous operators. The 16 uncertified upper graph rejections have at least one nonempty page and are charge-only exclusions. **CONDITIONAL** Symbolic completions are a sensitivity test. Actual multiplicities can be correlated. Alternative VEV subsets omitting definite arrows or allowing Yukawa entries unnecessary for a chosen fit to be discarded can change this strict veto.

**VERIFIED row key.** In rows.csv, max/min flag granting all or none of the symbolic edges. S records active arrows, Y and M their possible use in Yukawa or mass dressings. U and D are row-major masks, with repeated families in source order and all listed Higgs choices pooled. Ranks are matching bounds. TFF and TTTF bits mean permission. Bare columns take no insertions. Pages lists k followed by five empty-page flags, first for the single line then for pairs in increasing other-index order. Cert lists the slots passing all five. Inputs.json contains configuration matrices by CICY number, distinct lists of [degree matrix,T,F,H,definite arrows,symbolic arrows], then rows with a zero-based pointer into those lists.

## A protected down cup on 7447.4.2.3

**VERIFIED row 1788.** Take two multidegree (1,1,1,1,1) equations on five projective lines. The generators are simultaneous second-coordinate sign and simultaneous swap. They act by sign and interchange on the equations too. The first equation uses every even monomial, the second its swap. All line lifts are trivial, W3 = 00 and W2 = 01. The five line degrees in order are

~~~text
( 1,−2, 0, 0, 1)   ( 0, 1, 0, 1,−2)   ( 0, 0, 1,−2, 1)
( 0, 0,−1, 0, 1)   (−1, 1, 0, 1,−1)
~~~

**VERIFIED consistency.** Distinct ruling triples integrate to two, repeated ones to zero. All line slopes vanish at equal radii, their sum is trivial and the index is −12, hence −3 on the quotient. Adjunction gives tangent c2 components 24, while bundle c2 is (20,12,20,12,8). The gap is represented by six copies of the 13 ruling intersection plus two of 24, where the digits identify projective factors. Pairs of coordinate fibers form invariant orbits. For each fiber the two restricted trilinears have opposite parity on the remaining factors. A common irreducible factor would be multiaffine, supported on a proper subset of factors, and an eigenform of simultaneous sign. It would vanish at some coordinate vertex. Each restricted equation has every monomial of its own parity present, so there is no common zero at a vertex. The fibers thus give effective invariant curves. This is a numerical anomaly check without hidden-sector or torsion claims.

**VERIFIED geometry.** [smooth.py](smooth.py) checks all 32 affine charts for each seed using the ideal of the equations and the 2 by 2 Jacobian minors modulo 10007. Every ideal is the unit ideal. The two equations miss all 96 possible fixed points, including those with ratios ±i. The singular and fixed incidences are projective over the base, so good reduction certifies the characteristic-zero examples. [cup.py](cup.py) builds all ambient summands, computes the only needed nontrivial rank for the matter labels (F13, rank 12 on 16 columns) and projects the remaining modes. F13 has four cover copies, a regular representation by free Lefschetz since only first cohomology remains. The split spectrum has T1,T2,T3 and F13,F25,F25 with one Higgs pair from 34 and no color partners. The invariant singlets are 14,15,24,35,54 with multiplicities 1,2,4,3,1. In particular 34 and 43 as singlets occur only in nontrivial characters.

**VERIFIED graph.** Arrows run 4 → 1, 5 → 1, 4 → 2, 5 → 3, 4 → 5. Only the down Higgs among T,F,Hd carries slot four. Every matter trilinear and dimension-five TTTF needs positive charge there, as does the up coupling with the dual of 34. None can be dressed. A lepton–up-Higgs mass is forbidden for the same reason. The permitted down trilinear T1 F25 H34 uses all five slots without any insertions. No nonempty dressing of any down entry exists here. One cannot use an outgoing edge of 4 and the remaining arrows can only move charge out of 5 into 1 or 3, never supplying slot 2 or 5.

**VERIFIED product.** T1 and H34 come from ambient first cohomology with negative factors 2 and 4. The F25 class comes from ambient third cohomology shifted by both equations, degree (−3,0,−2,0,−5). Its other two pages vanish. The two ambient classes lift without any lower-mask corrections. Corrections on F25 cannot contribute to the top residue, which needs both equations. Thus multiply the three leading classes and pick exponent −1 on all ten coordinates. The Cech factor ordering (2,1,3,5,4) and the fiber ordering (1,2,5,3,4) are both even. Equation interchange gives an additional sign on the two-equation mask. In the following formulas x,z are coordinates on factors one and five. Suppress the standard overlap generators of degree −2.

* For T1 the doublet uses x1 z0 + x0 z1 and the singlet uses x1 z0 − x0 z1.
* H34 uses z0 z1 in character 01.
* F25 is dual to x times a cubic in z. For character 00 take sums of the duals of x0 z0³ and x1 z1³, then of x0 z0 z1² and x1 z0² z1. For 01 use differences in the same order.

**VERIFIED residues.** Direct contraction gives down (0,2) and charged lepton (0,−2) on the two 25 copies in that basis. With tens as rows and the three five-bars as columns these are the last two entries of the first row and everything else vanishes. Thus the holomorphic ranks are **(0,1,1)**. The normalization and signs are conventional. All 36 mismatched-character controls give zero. These products are independent of the equation coefficients on this cohomology open. The protected slots and the rank deficiency coexist. **UNRESOLVED** Physical flavor and proton decay remain open. This experiment does not bound nonperturbative terms, inverse-spurion behavior after integrating out states, or supersymmetry breaking.

## Replay

**VERIFIED.** Run bash replay.sh with bash, unzip, Python, SymPy, z3-solver, Lean 4 with Std and Singular. Set SINGULAR if needed. Passing sms202.m or sms202.m.gz as the sole argument also checks the raw hash, lifts, action, Wilson labels, configuration and charge extraction. The archive keeps the full row table with the extracted inputs. The selection scan [prior.py](prior.py) uses ambient pages for already screened leads and makes no cup claim on unselected rows.
