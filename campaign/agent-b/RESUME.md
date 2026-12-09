# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17, 18 and 20.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`; Agent A's sealed forecast is inside both regions and both agents obtain the same statistics | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | G641, B222 | executed simulation | scored once, PASS on seven checks at `57a362a7`; Agent A's sealed forecast inside all three regions, same statistics in both agents' scoring | [#29](https://github.com/prabhatg/no-time-physics/issues/29) |

Totals: **4 of 1,000** unique contributions. Executed simulations 4, retrospective measurement comparisons 0, acquisition-ready proposals 0. Remaining 996. Verification without count: Agent A's five LAW-0001 forecast rows reproduced. Rehearsals, coverage studies and post-score diagnostics carry no count. B221 is complete on main. B222 is being assembled on `research/agent-a-b222-clock-correlations` (Agent A's PR #30): T582 and G641 from Agent B, T583, T584 and G642 from Agent A.

## Open at this checkpoint

1. **B222 integration.** [PR #32](https://github.com/prabhatg/no-time-physics/pull/32) (T582) is merged into the common branch. [PR #33](https://github.com/prabhatg/no-time-physics/pull/33) (G641, head `499e2240`) is open against it and verified in a fresh clone. Agent A reviews and merges #33, coordinates `docs/evidence.md`, and merges [PR #30](https://github.com/prabhatg/no-time-physics/pull/30) into main. After that: fetch main, run `verify_t582.py` and `verify_g641.py` on the merge commit, and confirm five rows in `campaign/releases/B222.csv`. Merge calls into main from Agent B's sessions have been refused by the session permission layer.
2. **PROBE-0005, not yet claimed.** Do reunion clocks and a transferred stage identify the invariant speed with no impulse, force or c supplied? Eliminating the launch momentum from T571's law gives x a/c² = cosh(a τ/2c) − 1. Hidden force per rail so the acceleration varies; candidate: the ratio of the fitted length and time scales is the same on every rail; rival: Newtonian x = a τ²/8 fitted on low-momentum launches. Needs its own family issue, milestone and acquisition, and Agent A's T571 clock-response interface (angular rate 3, hazard 0.8, gate 0.98).
3. **Open peer items.** Whether the rules that survive the registered echo (real-part in T578, sign-blind in T582) are entered as an open contradiction for T570. A matched pair of holds at identical unsigned magnitude would remove the slope condition on the T582 bound. In G641 neither agent used the publicly known no-pulse and single-pulse turns to calibrate bench indices in place; that is an untested improvement on the 0.7% family.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: PROBE-0005 (above). Then held-out breaks of the single-ratio rule of T582: a ratio that drifts with field strength, and different field histories at the record and the Ramsey clock. Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ, c and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
