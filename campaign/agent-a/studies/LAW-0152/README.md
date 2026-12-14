# LAW-0152 · Can a single light Higgs pair feed both quark sectors?

**VERIFIED in the charge model · 2026-12-14.** Zero of 2,012 Oxford records with explicit downstairs spectra pass all four tests with an exact light pair. Four rows describing one spectrum pass the charge test if a small positive mass is allowed. In that spectrum, a bundle quotient protects an up Higgs that cannot couple to quarks. **CONDITIONAL** Under the classical visible-bundle interpretation this defeats the finite-mass alternative locally. **UNRESOLVED** No general exclusion of heterotic unification or observation of a new physical law follows.

[First failure by model](decision.csv) · [Exact survivors](survivors.csv) · [Finite-mass shortlist](finite.csv) · [All tables](tables.zip) · [Geometry and running](geometry.md) · [Review and Agent B handoff](review.md)

## Screening decision

**VERIFIED.** Use the [two Oxford files](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/) and [published follow-ups](catalogue.md). A row denotes a database entry. Count repeated family copies and do not deduplicate choices of Higgs labels. Arbitrary nonnegative singlet powers are permitted. The table shows the run granting all *listed* singlet arrows, including those of uncertain multiplicity.

| Gate | First failures | Left |
|---|---:|---:|
| Explicit downstairs spectrum | 101 unavailable or rejected at source | 2,012 |
| a. Up rank can reach three | 1,578 | 434 |
| a. Down rank can also reach three | 125 | 309 |
| b. Every effective matter trilinear forbidden | 305 | 4 |
| c. Dimension five forbidden or at least one insertion required | 0 | 4 |
| d. One exact light Higgs pair supports both ranks | 4 | 0 |

![Number of Oxford records remaining at each test](screen.svg)

**VERIFIED sensitivity.** Allowing every subset of the listed arrows to condense still gives zero exact survivors. The [independent audit](independent/README.md) checked 9,728 subsets on 15 distinct potentially full-rank charge records. No conclusion requires guessing that a symbolic multiplicity is positive. For 57 rows the exact first failed gate remains unresolved after the index test. The alternatives are listed. All fail. Restricting trilinears to distinct family copies and excluding three identical ten indices from the dimension-five test gives the same zero.

**CONDITIONAL interpretation of b and c.** The primary test protects against an effective three-field operator after arbitrary dressing. Testing only bare trilinears instead leaves 305 rows with some passing assignment. [Alternative list](weak.csv) records every passing assignment. For example 7862.4.5.14 requires seven insertions for the dangerous trilinear but six for the up Yukawa. A positive degree counts only as formal suppression. It says nothing quantitative about a lifetime.

**VERIFIED structural result.** If the up Yukawa uses row $u$ and the down Yukawa column $d$, the complementary Higgs mass minor carries precisely the missing charge. Multiplying three dressings gives a dimension-five permission,
$$
d_5\le d_u+d_d+d_{\rm cofactor}.
$$
A common exact light pair that feeds both full ranks therefore prevents *absolute* charge protection of every such operator in the matched square Higgs model. [Derivation and the quantitative weight bound](selection.md). A vanishing physical coefficient remains possible.

## The only finite-mass spectrum

**VERIFIED.** For 7862.4.5.15–18, up couplings require 12 while down couplings require 34. The missing opposite mass entry makes the two-by-two matrix triangular. In the charge model a finite hierarchy allows both normalized light overlaps $p,q$ to be nonzero, but
$$
\min(p,q)\le \sqrt{m_l/(m_l+m_h)}.
$$
This bound also holds with arbitrary positive kinetic normalization and lepton mixing under the [stated assumptions](independent/README.md).

**VERIFIED geometric calculation.** The one distinct candidate was tested using model 17. The actual split up, down and charged-lepton cup ranks are $(0,2,2)$. The ever-present up doublet from the dual of the 34 determinant annihilates every ten-ten product in the small classical family. A singlet extension can instead pair the 12 up doublet with a lepton. It leaves the wrong up mode. [Exact matrices, F and D equations and running](geometry.md).

**CONDITIONAL.** For an assumed 1 TeV supersymmetry threshold the actual SM-charged field counts permit a tuned one-loop meeting near $1.25\times10^{16}$ GeV with an extra doublet threshold near 14.1 TeV. This scale is not predicted. The same branch fails flavor and retains extra gauge symmetry.

## Remaining scope

**UNRESOLVED.** The 63,325 follow-up GUT entries lack a list of descended singlet and Higgs spectra. An [index and charge search](catalogue.md) considered all 6,942 singlet reachability relations on five slots. It leaves [1,257 formal possibilities](unresolved-gut.csv) among 41,358 individually compatible inputs. Another 21,967 require different descent or spectrum assumptions. None of these possibilities is a verified survivor. Additional published spectra include 5273 and 2544, which permit bare dimension-five charges. In 2544 the allowed term is intergenerational. Charge permission does not refute a mass fit.

**CONDITIONAL correction to [PR 336](https://github.com/prabhatg/no-time-physics/pull/336).** Yes, $\chi=[t^2]X_1$. The prescribed bundle witness fails both reciprocal shape rows, with values $-L/3$ and $16V/(23L)$, under the cyclic and endpoint assumptions. [Proof and qualifications](reciprocal/README.md). **UNRESOLVED** The one [bounded Tian–Yau test](review.md) permitted rank four by weights but established no lift. Work on that geometry stops here. The next question is whether a geometric vanishing or a further symmetry can protect an allowed intergenerational operator without losing realistic flavor. Unification is primary. Time remains secondary. Manuscript on hold. No merges.

## Replay

**VERIFIED environment.** Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0, Bash, coreutils and unzip. Run from the study directory. The first command replays from extracted inputs. The last two fetch the original Oxford files and add independent parsing, index and cut checks. Both raw-file digests are pinned. The publication log uses the full source path mode.

~~~bash
bash replay.sh
bash fetch.sh ../oxford
bash replay.sh ../oxford
~~~

**VERIFIED reproducibility map.** [Protocol](protocol.md) · [finite-mass amendment](finite.md) · [input map](catalogue.md) · [Z3 audit](audit.log) · [Lean](Selection.lean) · [adversarial review](review.md) · [manifest](MANIFEST.sha256). Formal checks establish selected implications. The geometric comparison and effective physics remain separate.
