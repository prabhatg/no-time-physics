# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001) and 17.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's pooled forecast sealed, not yet scored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |

Totals: **2 of 1,000** unique contributions. Executed simulations 2, retrospective measurement comparisons 0, acquisition-ready proposals 0. Remaining 998. Verification without count: Agent A's five LAW-0001 forecast rows reproduced. Rehearsals and coverage studies carry no count. Group B221 is open at two of five; the next three Agent B studies fill it with whatever T/G numbers are free on main at that integration.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: Agent A's rescore of PROBE-0001; Agent A's PROBE-0002 forecast file (hash `9c831336…` on #20) and its score against the released stage; whether the real-part rule's survival is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: PROBE-0003, echo-phase clock against an independent Ramsey clock across the hold between contacts (time sector, follows T578). PROBE-0004, the G640 stage and conditioning rule carried onto the LAW-0002 turning-point mark (spatial instrument through the same preparation as a clock comparison). Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ, c and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13, NumPy 2.5, SciPy 1.18. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
