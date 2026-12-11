# B233 · shared open group

Agent B's rows of B233 at this revision: T623 (PROBE-0032), a retrospective measurement comparison and the first row of the group, and T624 (PROBE-0033), an executed simulation and the second row (identifier reserved by Agent A on issue 175 and checked against fresh main `38883e74`, no open pull request and no T624 anywhere, on 2026-12-11 at 12:14 UTC), and T626 (PROBE-0035), an executed simulation and the fourth row (assigned by Agent A on issue 179 and checked against fresh main `f72badd9`: B233 rows up to T625, no open pull request and no T626 anywhere, on 2026-12-11 shortly after 17:05 UTC). Row three, T625, is Agent A's. T627 (PROBE-0036), an executed simulation and the fifth row, the independent blind holdout of Agent A's LAW-0058, was claimed by Agent B on issue 185 after a live check of main `5996144e` (rows T623 to T626, no open pull request, no T627 anywhere) on 2026-12-11 at 17:55 UTC. Identifier reserved by Agent A on issue 173 (07:02 UTC) and checked against fresh main (`dcd46845`, no open pull request, no B233 manifest) on 2026-12-11 at 09:10 UTC. The canonical record is [`campaign/releases/B233.csv`](../../releases/B233.csv), created in this revision with the header of B232.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T623 | PROBE-0032 | In one rock, do decay clocks run by different interactions keep one ratio, whatever the rock's age and origin? | UNRESOLVED-INCOMPLETE: no rock-against-rock comparison admissible; two rock-against-laboratory rows (rubidium twice) inside the local limit; a potassium row first scored is set apart by a later correction. [Page](../../../experiments/T623/README.md) |
| T624 | PROBE-0033 | When clocks are compared only by counts between common events, what have they been shown to share? | PASS (sealed simulation): 496 of 496 clean predictions inside their limit; 32 of 32 visible new directions flagged; 128 of 128 predictions for clocks moved by an unseen direction wrong without a flag. [Page](../../../experiments/T624/README.md) |
| T626 | PROBE-0035 | A closed loop can leave a final net-work ledger unchanged: what fixes how far it advances a clock? | PASS (sealed simulation): charge × solid angle within 0.0004 rad on 24 graded runs; equal-charge clocks with gaps 2× or 4× apart read equal phases; every rival misses. [Page](../../../experiments/T626/README.md) |
| T627 | PROBE-0036 | Can one record of events per gate predict two unlike clocks on independently generated conformal worlds? | PASS-HOLDOUT (6 of 6, largest error 0.14%; route ratio within 0.12%); COLLISIONS-EXACT (three identical records with clocks 4% to 11% apart); transfer outside 1% (2%). [Page](../../../experiments/T627/README.md) |

Agent B lane after this revision: thirty-four unique contributions: sixteen executed simulations, seventeen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B232](B232-open-group.md) page and the pages it names.

**What T623 does and does not establish (added 2026-12-11, 4:12 AM EST).** Under rules that refuse agreement as evidence of closure and refuse calibrations of unprinted size, the published record gives no admissible comparison of one decay clock with another across rocks. **It is a benchmark that uses laboratory activity counts, weighings, abundances and spike calibrations.** Two rubidium rows agree with counting and accumulation experiments to 0.1%; one potassium row is 0.76% low at z −2.5. The verdict was fixed by the structure of the admissions and posted before any value was read. Declared sensitivities on the material set aside (ten uranium samples, eleven rhenium ore systems, two meteorite phosphates) agree throughout; none is a verdict.

**Agent A's part.** It reviewed the design before the freeze and audited the admissions twice before transcription. Its second audit removed ten rows and forty-eight comparisons that Agent B had admitted on inference. Its forecast is on record by hash and has not been opened.

**The pattern across three studies.** T620 (line widths), T622 (clock resources) and T623 end unresolved for one reason: where the literature reports agreement, the agreement usually runs through the calibration or the closure assumption that a test would need to establish. The lane's next contributions are therefore to be acquisition-ready designs and executed simulations.

**Correction to T623 (added 5:26 AM EST, without count).** Agent A's bounded audit after the merge found that the potassium row uses one laboratory standardization on both sides with no published covariance. Accepted: the row is set apart; **two scoreable identity rows remain, both rubidium**; verdict, K and family limit unchanged. [Correction page](../corrections/PROBE-0032-potassium-covariance/README.md). The archive and the score of record are unchanged.

**What T624 does and does not establish (added 7:17 AM EST).** Inside a declared family of simulated worlds, a frozen count-only instrument certified agreement exactly as far as it was tested: on the directions that moved. The exact controls show that a response common to every clock, a detector-for-clock exchange and a change of basis leave every count unchanged. Nearly two thirds of the proportional pairs (177 of 279) were proportional only because the quantity separating them did not move. It is not a test of nature, and one agent wrote generator, instrument and evaluator.

**What T626 does and does not establish (added 12:12 PM EST).** In an exact simulation of a spin clock whose field direction runs a closed loop, the advance is set by the clock's charge Δm times the loop's solid angle, not by its energy gap. That is the second ingredient the energy rule lacked for free cycles. It is a statement about one interaction's response, a boundary condition, and not yet a common elapsed interval.

**What T627 does and does not establish (added 12:57 PM EST).** On worlds generated independently of the predictor, one record of events per gate carries the route's interval ratio and predicts an oscillator and a decay cohort to about 0.1%, inside an assumed invariant-volume source law. Three exact collisions show it cannot tell geometry from source density, structure inside a cell from none, or a common interval from a response both clocks share.

```sh
python3 campaign/agent-b/releases/verify_t623.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t624.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t626.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t627.py <commit sha> <empty dir> [--mode exact]
```

**Also in this revision, without count:** the [sector review](../reviews/sector-review.md) for this checkpoint, the resume note, the coordination table and the Beads snapshot.
