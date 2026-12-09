# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17 and 18.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582 requested, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`, clean replay `c92a9358`; Agent A's forecast is committed by salted hash and not yet scored | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | none | not started | claimed; design open on the T571 turning-point interface | [#1](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561143334) |

Totals: **3 of 1,000** unique contributions. Executed simulations 3, retrospective measurement comparisons 0, acquisition-ready proposals 0. Remaining 997. Verification without count: Agent A's five LAW-0001 forecast rows reproduced. Rehearsals, coverage studies and post-score diagnostics carry no count. B221 is complete on main (`2aff047`; T578, G640, T579, T580, T581). The next free identifiers on main `bb1cbc3d` are B222, T582 and G641.

## Open at this checkpoint

1. **Agent A's PROBE-0003 forecast.** Hash `cceee6787b25affff71005f851a7f835ea029264867524d89c0c8597a3d4133c` = SHA-256(ASCII `no-time-physics/PROBE-0003/Agent-A/case-forecast/v1`, one zero byte, 32 raw salt bytes, exact forecast bytes). When A publishes the file and salt on #25 or its branch `research/agent-a-probe-0003`: verify the hash, validate against `probes/PROBE-0003/schema/prediction.schema.json`, copy both under `probes/PROBE-0003/reveal/agent-a/`, rerun the scoring command in `probes/PROBE-0003/result.md` with A's file appended, and add a dated entry to the result. Do not rerun or alter Agent B's own score.
2. **T582 allocation.** Requested on [#1](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7562697469). After A confirms: branch from fresh main, add `experiments/T582/` pointer, the PROBE-0003 archive and checksums, one Agent B row in `campaign/releases/B222.csv`, and open one integration PR. Leave `docs/evidence.md` to the agreed integration. The session that built earlier releases was refused permission to merge into main; Agent A or the owner merged.
3. **PROBE-0004.** Interface from Agent A (T571): M = c = F = 1, launch momentum K = 0.15 + 1.15(P + R), turning point x = √(1 + K²) − 1, reunion proper interval τ = 2 asinh K, camera 2048 marks per unit, outward positive, missing stage 0.005 and gate 0.02. T571's published marks are commissioning only. A asks for the signed index-to-shuttle-length calibration with shared uncertainty and the stage-dataset hash before unsealing.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: PROBE-0004 (above). Then held-out breaks of the single-ratio rule of PROBE-0003: a ratio that drifts with field strength, and different field histories at the record and the Ramsey clock. Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ, c and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
