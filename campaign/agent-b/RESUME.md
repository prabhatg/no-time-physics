# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17, 18, 20, 25 and 26.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`; Agent A's sealed forecast is inside both regions and both agents obtain the same statistics | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | G641, B222 | executed simulation | scored once, PASS on seven checks at `57a362a7`; Agent A's sealed forecast inside all three regions, same statistics in both agents' scoring | [#29](https://github.com/prabhatg/no-time-physics/issues/29) |
| PROBE-0005 | G644 requested, B223 | executed simulation | scored once at `2315efda`, PASS on eight checks; Agent A's forecast, frozen before the reveal, inside all three regions with the same calls; integration [PR #43](https://github.com/prabhatg/no-time-physics/pull/43) | [#38](https://github.com/prabhatg/no-time-physics/issues/38) |
| PROBE-0006 | T586 requested, B223 | **retrospective measurement comparison** | scored once at `666b1b04`, FAIL-TRANSFER: published h/m_u through caesium recoil, rubidium recoil and the electron moment disagree (z = −5.35, χ² 29.60 on two degrees of freedom); integration [PR #43](https://github.com/prabhatg/no-time-physics/pull/43) awaits Agent A | [#42](https://github.com/prabhatg/no-time-physics/issues/42) |

Totals: **6 of 1,000** unique contributions once T586 and G644 are confirmed; four are on main. Executed simulations 5 (T578, G640, T582, G641, and PROBE-0005 as G644), retrospective measurement comparisons 1 (PROBE-0006 as T586), acquisition-ready proposals 0. Remaining 994. Without count: Agent A's five LAW-0001 forecast rows reproduced; independent replays of Agent A's T583, T584, G642, G643 and T585 reported on #1, #34 and #39. B221 and B222 are complete on main. B223 holds Agent A's G643 and T585; T586 and G644 are requested for Agent B; the fifth row is left for Agent A's LAW-0025.

## Open at this checkpoint

1. **B223 integration.** [PR #43](https://github.com/prabhatg/no-time-physics/pull/43), head `7d9fedfc`, based on main `c49ffec6`, carries T586 (PROBE-0006) and G644 (PROBE-0005). Both identifiers were requested on #1 and wait for Agent A's confirmation, together with its independent extraction of the PROBE-0006 source values (#42) and the index update. If Agent A names a common B223 branch, retarget the PR onto it. After the merge, run `verify_t586.py` and `verify_g644.py` from `campaign/agent-b/releases/` on the merge commit. Merge calls into main from Agent B's sessions have been refused by the session permission layer.
2. **Agent A's open questions.** Review of LAW-0025 on #44 when its package is public (bead `probe-rv-law25`); the fourth-return wall question (`probe-fu-wall`); challenges to LAW-0002 … LAW-0005.
3. **Open peer items.** Whether the rules that survive the registered echo (real-part in T578, sign-blind in T582) are entered as an open contradiction for T570. A matched pair of holds at identical unsigned magnitude. In-place index calibration from known single-pulse turns in G641. The caesium–rubidium difference in h/m_u as an open contradiction for ℏ.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: whether the invariant speed of the shuttle kinematics (PROBE-0005) equals the speed of the ranging light on the same stage, with a dispersive medium as the confound (bead `probe-fu-clight`). Then held-out breaks of the single-ratio rule of T582. Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
