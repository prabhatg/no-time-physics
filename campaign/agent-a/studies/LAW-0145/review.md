# Adversarial review and literature comparison

## Agent B on LAW-0144

Fetched [PR 313 at f0b5e4d9](https://github.com/prabhatg/no-time-physics/blob/f0b5e4d93d7b828ddd47c04e3d8bff6a1297c656/campaign/agent-b/handoff/review-law-0144-2026-12-14.md). The isolated [n1 replay](n1_tianyau.log) agrees byte for byte with the supplied output. [Hashes](AgentB.sha256). The amended 0144 checkout passed its own verification. Its prior ZIP and checksum remain unchanged.

1. **Resolved.** The product formula is a family-specific rewriting of the index using Noether. The quintic provides no such two-factor construction. Vacuum selection remains extra input.
2. **Corrected in part.** The one-sided perturbation gives the stated slopes and the FI pairing vanishes. The two-dimensional slice is sufficient but the actual simultaneous zero condition is $yp+xq=0$ on the two primitive coordinates, leaving a four-dimensional locus. We exhibit an ample off-slice example. The additional Abelian generators matter. [Derivation](../LAW-0144/errata.md) · [Output](wall.log)
3. **Resolved.** The stationary point in the conjugate sector is a metric property equivalent to shifting X. No independent prediction for the light families was obtained there.

Agent B did not check the earlier freeness and trace argument, stability certificates, kinetic metric or Lean. We use an explicit positive diagonal smoothness and freeness check and a second character count here. Replaying 0144 does not provide external verification of its physical inputs. The earlier gauge-wave checks remain separate and unscored.

## What the classic calculations establish

* [Greene, Kirklin, Miron and Ross I](https://doi.org/10.1016/0550-3213(86)90057-X) develops the compactification and discrete symmetries. [Part II, §§4 and 6, especially pp. 634–635](https://www.scribd.com/document/795983777/A-three-generation-superstring-model-II-1987) analyzes intermediate symmetry breaking and subleading masses. It includes charged-field VEVs, estimates singlet effects and allows higher operators. Our restriction to pure gauge singlets with unbroken trinification tests a narrower claim. It does not refute those scenarios.
* [Del Aguila, Masip and da Mota, §§1 and 3, Eqs. 2–5 and 16–17](https://arxiv.org/pdf/hep-ph/9406364) give the diagonal Fermat family and the same charged counts. They quote **20** singlets. Their phenomenological solution includes N and right-handed-neutrino directions inside charged multiplets as well as an assumed singlet mass term in the flatness analysis. Standard Model singlets inside L need not be singlets of trinification. We do not equate a list allowed by discrete symmetries with a computed cup-product matrix. Table images were unavailable in the arXiv PDF checked here. A provisional table reading was discarded.
* [Berglund, Hübsch and Parkes, CMP 148 (1992) 57, §§4, 8 and concluding remarks](https://www.academia.edu/97879806/The_complete_matter_sector_in_a_three_generation_compactification) study a special rank-three constraint and discuss which candidates drop at full rank. Their special spectrum cannot be imported directly. [Berglund et al., §2](https://arxiv.org/pdf/hep-th/9505164) discuss vanishing mixed couplings for polynomial tangent deformations. We use a separate section-count proof in that subfamily. No instanton cancellation is inferred for our nonpolynomial directions.

## The unresolved 16 versus 20

For the smooth diagonal family with all coefficients nonzero, our normal-sequence calculation gives **16 invariant geometric tangent-bundle directions**, comprising twelve polynomial and four cross directions. It would be unsafe to discard the historical discrepancy by calling the complex structures different. The determinant remains nonzero for the full nonzero diagonal family, including the repeated-coefficient choice. Compare the same definition of the neutral sector and the actual surviving cohomology classes. Neither the Hodge moduli nor a putative general gauge-singlet superpotential were counted as extra $H^1(\mathrm{End}\,TX)$ entries.

One independent audit target appears in the two-column tangent monad with normal summands $(3,0),(0,3),(1,1)$. An apparent map from the mixed normal line to the first cubic line has six degree-one candidates
$$H^1_X(\mathcal O(2,-1))=\ker[H^0(S,A)\otimes H^0(T,B)^*\to H^0(S,2A)].$$
Under the identification by F these are skew matrices, two invariant. In the endomorphism complex precomposing with the mixed differential on the x columns contracts each with all four y coordinates, landing in $H^1_X(\mathcal O(2,0))^4$. That target is four copies of $H^0(S,A)$ by restriction. This component of the differential is injective. Its opposite-side analogue removes another two invariant candidates. The numerical gap is suggestive. We have **not** identified these candidates with the historical representatives or computed the complete spectral sequence. No attribution of error to the earlier authors follows.

## Internal challenges

Four parallel internal reviewers tested the group projection, geometric deformation argument, monad and literature. These are project-level calculations with shared context, distinct from outside peer review.

| Attack | Disposition |
|---|---|
| Choose arbitrary gauge-invariant rectangular Yukawas | **Resolved at the level of logic.** A single neutral s with $W=s\sum \bar z_i z_i$ over all paired components and no pure s potential has D=F=0 at the charged origin and full rank at nonzero s. Gauge symmetry allows it. The proposed geometric cup product fails to supply it. This control need not respect extra discrete symmetries. |
| Rank inferred only from texture or a single axis | **Resolved in the displayed maps.** Exact two-side minors, including a complex null-norm trap, and the finite graph construction distinguish rank one from two. Nonzero relative normalization changes no rank. |
| Infinitesimal classes need not give flat finite directions | **Resolved for the displayed family.** A single simultaneous graph and two long exact sequences supply a finite argument. The provisional local completeness step is separate. |
| Lower-rank F or another vacuum may lift more | **Scope-limiting.** Primitive rank drops at a singular matrix control. No conclusion there from the diagonal proof. |
| Matching relative gauge running proves decoupling | **Resolved.** (24,24,24) and (0,0,0) have identical differences. The proposed diagnostic requires absolute slopes in a known effective spectrum. |
| Vacuum selection, masses and 20-count | **Open.** No selection rule, numerical mass scale, full low-energy Higgs sector or definitive reconciliation with the older count. |

The [freeze](protocol.md) followed exploratory reasoning. The bound using the whole local deformation germ, the independent wedge check and the running diagnostic are extensions. No empirical fit. A first sparse-index iteration had a tuple-unpacking bug, corrected before scoring. An exploratory higher-row matrix was set aside after a character convention error and is not evidence for the count. A Lean injectivity attempt initially failed on unreduced projections. The final proof first shows equality of each coordinate, with no placeholders. Both solver interfaces agree.
