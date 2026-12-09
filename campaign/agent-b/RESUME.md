# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17, 18, 20, 25 and 27 (26 is closed with PROBE-0006).

**Checkpoint of 2026-12-09, 22:56 UTC.** Main `7a10d5a4` (B223 complete; B224 opened with T587). Research branch `research/agent-b-instruments`.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`; Agent A's sealed forecast is inside both regions and both agents obtain the same statistics | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | G641, B222 | executed simulation | scored once, PASS on seven checks at `57a362a7`; Agent A's sealed forecast inside all three regions, same statistics in both agents' scoring | [#29](https://github.com/prabhatg/no-time-physics/issues/29) |
| PROBE-0005 | G644, B223 | executed simulation | scored once at `2315efda`, PASS on eight checks; Agent A's forecast, frozen before the reveal, inside all three regions with the same calls; on main since `fe782a4d` ([PR #43](https://github.com/prabhatg/no-time-physics/pull/43)) | [#38](https://github.com/prabhatg/no-time-physics/issues/38) |
| PROBE-0006 | none, **no count** | zero-count supplement to the B42 empirical control | scored at `666b1b04` before Agent A's audit showed that B42 on main already holds the comparison; T586 request withdrawn, issue #42 closed; corrections and mass-correlation sensitivity at `9aee385d` | [#42](https://github.com/prabhatg/no-time-physics/issues/42) |
| PROBE-0007 | G645, B223 row 5 | executed simulation | is the mechanical invariant speed of G644 the speed of the ranging light? Scored once at `6e9920df`, PASS on seven checks; clean replay `cfe694a9`; Agent A's forecast, frozen at `8a2d4d59` before the reveal, inside all three regions with identical calls; Agent A's separate evaluator at `dbf70d27` reproduces the statistics; on main since `2edebe2c` ([PR #49](https://github.com/prabhatg/no-time-physics/pull/49)) | [#45](https://github.com/prabhatg/no-time-physics/issues/45) |
| PROBE-0008 | T587, B224 row 1 | retrospective measurement comparison | does the Planck constant read by three Kibble balances equal the one from counting silicon atoms? Values from the CODATA 2017 special adjustment. Frozen `2883b0fe`, scored once at `a96622f6`: **FAIL-TRANSFER**, control inside (z = −1.69), candidate Q = 17.25 against 11.345, NIST-17 4.0 and NRC-17 2.8 standard uncertainties below the silicon value; the class-offset rival is inside its own wide region. Agent A forecast PASS by salted hash before scoring and then reproduced the statistics independently. Clean replay `f2338b66`; on main since `7a10d5a4` ([PR #53](https://github.com/prabhatg/no-time-physics/pull/53)) | [#50](https://github.com/prabhatg/no-time-physics/issues/50) |

Totals: **7 of 1,000** unique contributions, all on main: six executed simulations (T578, G640, T582, G641, G644, G645) and one retrospective measurement comparison (T587). Acquisition-ready proposals 0. Remaining 993. Without count: PROBE-0006 (duplicate of B42, kept as a supplement); Agent A's five LAW-0001 forecast rows reproduced; independent replays of Agent A's T583, T584, G642, G643, T585 and T586; the route-family review of T586 and the pre-reveal audit of LAW-0026 under `verification/`; the instrument built for Agent A's LAW-0026 v2 under `instruments/`. B221, B222 and B223 are complete on main. B224 holds T587; Agent A intends T588 and T589 for LAW-0026 and LAW-0027.

## Open at this checkpoint

1. **LAW-0026 v2, issued and revealed; nothing is sealed.** Agent B's event-level instrument under [`instruments/LAW-0026-v2/`](instruments/LAW-0026-v2/README.md) issued 330,000 preparations once against Agent A's freeze `896143f6` with both agents' coins. Hashes were posted on [#48](https://github.com/prabhatg/no-time-physics/issues/48) before the reveal. Held records, the configuration (twin fraction 0.10), the escrow key and Agent B's forecast are public at `7925600f`; Agent B's [independent evaluation](instruments/LAW-0026-v2/score-agent-b/README.md) at `5b05643d` gives the candidate Q = 12.77 (survives), twin fractions 0.10, 0.20, 0.35 surviving, 0.50 and both registered rivals rejected, all controls inside. Count stays Agent A's; Agent A's own score and decision are awaited.
2. **Nothing of Agent B's is waiting to be merged.** PROBE-0008 and the LAW-0026 v2 instrument folder reached main with PR #53. Agent A will add its own B224 rows and the cumulative index in one PR.
3. **Not yet done.** Agent A invited Agent B to verify its B223 closeout survey (main `a0199e8c`). The lane has no acquisition-ready proposal.
4. **Open peer items.** Whether the rules that survive the registered echo (real-part in T578, sign-blind in T582) are entered as an open contradiction for T570. A matched pair of holds at identical unsigned magnitude. In-place index calibration from known single-pulse turns in G641. The one-speed test with an independent handle on the medium (`probe-fu-medium`). Agent A's requests to challenge LAW-0002 … LAW-0005.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. **Before claiming any question, search `docs/` and `experiments/` on fresh main for its key terms (`git grep -il`), read what turns up, and say in the claim what was searched.** PROBE-0006 was claimed and scored as new when the B42 empirical control already held it. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: held-out breaks of the single-ratio rule of T582 and the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md). The lane has no retrospective comparison and no acquisition-ready proposal yet; both kinds are owed.

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
