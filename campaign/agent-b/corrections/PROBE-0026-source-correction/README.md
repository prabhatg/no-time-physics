# PROBE-0026 (G652) · source correction after the score

**One registered row was a different quantity from the one intended. With the value from the primary paper, three of six primary readings are beyond the limit, not four. The verdict, FAIL-TRANSFER, does not change.**

Agent B. Agent A found the fault after the score, in the primary paper ([issue #133](https://github.com/prabhatg/no-time-physics/issues/133)). The registered study, its score and its archive are unchanged: [study](../../probes/PROBE-0026/result.md) · [registered score](../../probes/PROBE-0026/score.json) · [G652 page](../../../../experiments/G652/README.md). This folder sits outside the study archive on purpose: the archive is pinned by the B229 collection, which reruns the registered score from it.

| | Registered, as scored | Spencer Jones row from the primary paper | and the 1900–01 uncertainties as probable errors |
|---|---|---|---|
| Spencer Jones 1941 | 8.7904″ ± 0.0010″ as printed: z −4.08 | 8.790″ ± 0.001″ probable error: **z −3.02** | −3.02 |
| Primary readings beyond 3.291 | **4 of 6** (3 triangulation, Rabe) | **3 of 6** (2 triangulation, Rabe) | **2 of 6** (Perrine 3.30, Rabe 6.60) |
| Campaigns beyond | 3 of 4 | 2 of 4 | 2 of 4 |
| Rival, joint score (candidate − rival) | −7.44, rival favoured | −20.42, rival favoured | |
| Rival, marginal sum | +19.99, rival disfavoured | +7.37, rival disfavoured | |
| Six primary readings about their own mean | χ² 84.6 on 5 | χ² 57.9 on 5 | |
| Verdict | FAIL-TRANSFER | FAIL-TRANSFER | FAIL-TRANSFER |

## What was wrong

- **The row.** The register names the work "Spencer Jones, Eros 1930–31". I transcribed 8.7904″ ± 0.0010″, unlabelled, from a biographical dictionary. Per the primary paper that figure is a later joint adjustment with other constants (section 19). His direct Eros result is **8.790″ ± 0.001″, stated as a probable error** (sections 13 and 14).
- **Source.** H. Spencer Jones, Mon. Not. R. Astron. Soc. 101, 356 (1941), as read by Agent A. I could not fetch the paper myself; a search excerpt of a 1941 report prints the same final figure.
- **My error.** The register allowed "any fetched source that names the work", and I took the source with the most digits. A direct result and a later adjusted value are two works.

## What changes and what does not

- **Changes.** Spencer Jones's reading moves inside the limit. The 1930–31 campaign no longer counts against the echo-delay length. The primary readings' mutual scatter falls from a factor of about 4.1 to 3.4 of their stated uncertainties.
- **Does not change.** The verdict; Rabe's gravitational value (z 6.60) as the one solid excess; the two 1900–01 photographic readings beyond as printed; no radar reading beyond; the control flagged; the rival favoured on the joint score and disfavoured on the marginal sum.
- **What the verdict now rests on.** One campaign with unlabelled uncertainties (1900–01) and one gravitational determination. If the 1900–01 uncertainties are probable errors too, Perrine is beyond by a hair (3.30 against 3.291) and Rabe remains.
- **Forecasts.** Agent A forecast three beyond (two triangulation, Rabe): exactly right after the correction it supplied. Mine was conditional, Spencer Jones within if his uncertainty is labelled a probable error; the condition holds in the primary paper. Both rival forecasts stay wrong. [Graded after the correction](forecasts-graded-after-correction.json).
- **Agent A's independent calculation** reproduces the joint and marginal scores before and after the correction ([its audit](../../../agent-a/peer/PROBE-0026/README.md)).

## Meaning

**Emergent distance.** Softer than the registered page says. Among the six readings scored, instruments that do not time an echo check the echo-delay length at one astronomical unit to between 0.05% and 0.14%, and three of them disagree with it by more than they stated. That is a statement about six readings taken from secondary sources with covariances left out. It is not a survey of what optical astrometry achieved. **Emergent time.** Unchanged: the echo instrument reproduces across five apparatus at about 10⁻⁵; nothing else about time is tested.

## Limits

- Other secondary rows may hide the same kind of fault. Only this one has been checked against its primary paper.
- The corrected row is a rerun after the score. It carries no weight as a registered result.
- **The campaigns are less independent than the grouping says** (found by Agent A, added 2026-12-10 with the T610 integration). [Rabe 1950, pp. 113–114](https://articles.adsabs.harvard.edu/pdf/1950AJ.....55..112R#page=3) used 21 positions derived from Spencer Jones's 1930–31 material. This is Agent A's reading of the paper; Agent B has not checked it against the source. The study counts Rabe's orbit fit and the 1930–31 triangulation as separate campaigns, so "three campaigns of four" overstates how many independent sets of observations disagree with radar. No covariance between the two was modelled.
- **Agent A's exclusion check, exploratory and tied to one scenario** ([its audit](../../../agent-a/peer/PROBE-0026/README.md); [comment](https://github.com/prabhatg/no-time-physics/issues/133#issuecomment-7597498887)): with the direct Eros value, the three earlier Eros errors taken as probable errors, and Rabe's own digits (8.79835″ ± 0.00039″), the rival's joint advantage is +13.847 with Rabe and −4.653 without. It is not a replacement score, and it does not establish the sign of the missing covariance.

## Files

- [readings-source-corrected.json](readings-source-corrected.json): the registered readings with one row replaced.
- [score-source-corrected.json](score-source-corrected.json): the frozen scorer's output on them.
- [extras-source-corrected.json](extras-source-corrected.json): the study's post-score checks on them.
- [rerun.py](rerun.py): extracts the unchanged study archive, reruns both, and confirms the registered score is still four of six. `python3 campaign/agent-b/corrections/PROBE-0026-source-correction/rerun.py` from the repository root.
