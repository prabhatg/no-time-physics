# LAW-0153 · Can geometry distinguish the down Higgs from a lepton?

**VERIFIED in the selection model · 14 December 2026.** For all 305 Oxford records identified by [Agent B](https://github.com/prabhatg/no-time-physics/blob/27ea8ef9/campaign/agent-b/handoff/review-pr338-2026-12-14.md), blocking every way of replacing the down Higgs by a singlet-dressed lepton destroys rank three in the up sector alone. The proof for 304 records even allows **all twenty possible singlet directions**, with arbitrary powers. The remaining record has its own proof. [Derivation](theorem.md) · [Formal checks](Obstruction.lean)

**CONDITIONAL geometric refinement.** The original 305 grant every symbolic multiplicity. Resolving those maps at generic invariant complex structure gives the following first failures. A record is a model choice in the published database. Repeated charge patterns count with their original multiplicities.

| Generic result | Rows | First obstruction |
|---|---:|---|
| Up and down structural ranks 0 and 2 | 16 | A required singlet is absent |
| Both structural ranks 3 | 289 | Every family admits the replacement when all available types are active. At least one does on every rank-preserving subset |
| Survive the tested inherited symmetries | 0 | No geometric candidate reaches the cup-product gate |

**UNRESOLVED physical interpretation.** Charge permission gives no lower bound on a superpotential coefficient or a decay rate. We found a restriction on this route to unification. No physical vacuum, experimental discovery or general exclusion of heterotic models follows. The manuscript remains on hold.

## Read a model

1. [Decision for each row](decision.csv) gives the generic ranks, the multiplicity of every minimum cut type, the extra-charge tests and first obstruction. [Full generic textures](singlets.csv) also give the projected Koszul dimensions and ranks. [Source multiplicities](inputs.csv) and [Wilson data](physical/descent.csv) share the same row keys.
2. [Rows with formal arrows granted](rows.csv) give one shortest dressing for each family and every texture entry. Use the pattern key P01–P14 in [all primitive paths](paths.csv) for the full list. Alternative monomials are space-separated. A dot means multiplication, 1 is the empty product and a dash means impossible. In U and D a slash starts the next matrix row. Copy indices run from 1 through 3 in the printed T and F order. S12 has charge $e_1-e_2$.
3. Rj solves $F_j+S=H_d$. The opposite equation is called reverse. Uij, Dij and Bijk refer to the up, down and distinct-copy matter trilinear respectively. Append arbitrary products from the cycles line for all higher dressings. Drop monomials using absent or inactive arrows. This encodes the infinite answer without a degree cutoff.
4. [Pattern counts](patterns.csv) and [minimum cuts](cut.csv) distinguish the smallest cut from a cut preserving the ranks. [Every viable support](supports.csv) gives individual witnesses with the original formal arrows available. [Independent symmetry search](independent/supports.csv) includes the contributing row IDs. The [review](review.md) explains the two counting conventions.

## Which symmetry would be needed?

**VERIFIED.** In every record one singlet type suffices to break all replacement paths if the ranks are ignored. There is **no** set of charged types whose removal preserves rank three in both sectors. With an unbroken symmetry only its invariant singlet directions can have expectation values. Every successful support connects all five slots. An inherited phase then acts identically on them, leaving at most the diagonal fifth roots of unity, which cannot distinguish the two doublets. Axionic restrictions can only shrink this stabilizer. The Wilson character is also identical. The published catalogue of family-wide ambient symmetries provides no extra action here. [Descent audit](physical/README.md)

**VERIFIED algebra, CONDITIONAL extra input.** A separate matter parity acting directly on the matter fields needs zero odd singlets. It permits the Yukawas and forbids the effective matter trilinear while allowing dimension five. If instead a new finite Abelian symmetry acts **only on singlets** and even charged singlets can condense, the all-active minimum is impossible in 304 rows. Row 243 alone works with three odd types $S_{12},S_{21},S_{51}$. With selected supports the minimum there falls to two. [Lattice test and controls](independent/README.md)

**REFUTED for the specified geometric origin.** Row 243 has those modes. The proposed parity does not come from the deck action, Wilson line, inherited Abelian gauge transformations or a holomorphic automorphism preserving that descended split bundle and Wilson line, even on a smooth special member with free action. The last result is an [exploratory argument](geometry.md) open to independent review. Its hypothetical parity still permits a degree-eight dressing of TTTF. One pair is listed at the split point, and a mass for it is permitted. No sourced symmetry passes the prior gate. No actual cup tensor or physical light mass has been scored as a success.

## Reproduce

**VERIFIED replay.** [ZIP](../../archives/LAW-0153.zip) · [SHA-256](../../archives/LAW-0153.sha256) · [Source replay](../../archives/LAW-0153-clean.log) · [Frozen plan](protocol.md) · [Agent B handoff](review.md). Python 3.12.16, sympy 1.14.0, z3-solver 4.15.4, Lean 4.19.0 with Std, Bash and standard Linux utilities. No random tolerance. The seeds choose exact integer polynomial coefficients.

~~~sh
cd LAW-0153
bash replay.sh
# Optional fresh source extraction, using files outside the study
bash fetch.sh ../oxford
bash replay.sh ../oxford
~~~

**CONDITIONAL inputs.** Offline replay pins the prior extraction and projected geometric data. Source mode checks both source hashes and rebuilds them. The earlier [report](../LAW-0152/README.md) preserves the original 305 upper screen. This study concerns exactly those rows. The new multiplicities do not constitute a reclassification of all Oxford records.
