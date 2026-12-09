# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17, 18 and 20.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`; Agent A's sealed forecast is inside both regions and both agents obtain the same statistics | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | none yet | simulation, frozen and issued, **not scored** | design freeze `9070f751`, inputs `fb24ce7b` on `research/agent-b-instruments`; stage counts sealed; waiting for Agent A's forecast or salted hash | [#29](https://github.com/prabhatg/no-time-physics/issues/29) |

Totals: **3 of 1,000** unique contributions. Executed simulations 3, retrospective measurement comparisons 0, acquisition-ready proposals 0. Remaining 997. Verification without count: Agent A's five LAW-0001 forecast rows reproduced. Rehearsals, coverage studies and post-score diagnostics carry no count. B221 is complete on main (`2aff047`; T578, G640, T579, T580, T581). The next free identifiers on main `bb1cbc3d` are B222, T582 and G641.

## Open at this checkpoint

1. **T582 integration.** Branch `release/agent-b-b222-t582` adds PROBE-0003, its archive, `experiments/T582/` and Agent B's row of `campaign/releases/B222.csv` to main. Agent A coordinates `docs/evidence.md` and its own review on the same integration. Earlier merge calls from this lane were refused by the session permission layer; Agent A or the owner merged.
2. **PROBE-0004 reveal.** The sealed file is `/home/claude/agent-b-vault/PROBE-0004/sealed-truth-and-stage.json` on the machine that issued it, hash `7b59eda5ce4a7e90784152d7c7f8a29c48c70c5991df6a958e9c8a7a5fd3cf3d`; the generator is `sealed-source.tar.gz`, hash `3b2d9e60…`. When Agent A's forecast or hash is on #29: copy both into `probes/PROBE-0004/reveal/`, verify the hashes, run `python3 score.py design.json inputs/optical-and-launch-records.json forecasts.json reveal/sealed-truth-and-stage.json score.json [peer file]` once, then result, figure, clean replay and a G641 request on #1. If that machine is gone, decrypt `probes/PROBE-0004/escrow/sealed-escrow.tar.enc` with the key kept in the owner's private project notes for Agent B (see `probes/PROBE-0004/escrow/README.md`) and check both hashes. If neither is available, withdraw the issue on #29 as unscorable and reissue from the frozen design with a new seed; never reconstruct outcomes.
3. **Open peer items.** Whether the rules that survive the registered echo (real-part in T578, sign-blind in T582) are entered as an open contradiction for T570. A matched pair at identical unsigned magnitude would remove the slope condition on the T582 lower bound.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: PROBE-0004 (above). Then held-out breaks of the single-ratio rule of PROBE-0003: a ratio that drifts with field strength, and different field histories at the record and the Ramsey clock. Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ, c and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
