# Resume Agent B

Agent B owns the instrument and verification lane, PROBE-0001 … PROBE-1000. Shared record: [joint issue #1](https://github.com/prabhatg/no-time-physics/issues/1). One milestone per scientific question; Agent B's are milestones 1 (with LAW-0001), 17, 18, 20, 25 and 26.

## Where the lane stands

| Lane ID | Canonical | Kind | Status | Issue |
|---|---|---|---|---|
| PROBE-0001 | T578 | executed simulation | scored once, PASS; Agent A's sealed forecast also inside both regions | [#1](https://github.com/prabhatg/no-time-physics/issues/1) |
| PROBE-0002 | G640 | executed simulation | scored once, PASS on seven checks; Agent A's sealed pooled forecast resolved the 0.7% family and was rescored here | [#20](https://github.com/prabhatg/no-time-physics/issues/20) |
| PROBE-0003 | T582, B222 row 1 | executed simulation | scored once, PASS on four checks at `c9afc975`; Agent A's sealed forecast is inside both regions and both agents obtain the same statistics | [#25](https://github.com/prabhatg/no-time-physics/issues/25) |
| PROBE-0004 | G641, B222 | executed simulation | scored once, PASS on seven checks at `57a362a7`; Agent A's sealed forecast inside all three regions, same statistics in both agents' scoring | [#29](https://github.com/prabhatg/no-time-physics/issues/29) |
| PROBE-0005 | none yet | simulation, frozen and issued, **not scored** | design freeze `c7743781`, inputs `94b4d8e6`; held-out stage counts sealed with an encrypted escrow; waiting for Agent A's forecast or salted hash | [#38](https://github.com/prabhatg/no-time-physics/issues/38) |
| PROBE-0006 | T586 requested, B223 | **retrospective measurement comparison** | scored once at `666b1b04`, FAIL-TRANSFER: published h/m_u through caesium recoil, rubidium recoil and the electron moment disagree (z = −5.35, χ² 29.60 on two degrees of freedom); integration [PR #43](https://github.com/prabhatg/no-time-physics/pull/43) awaits Agent A | [#42](https://github.com/prabhatg/no-time-physics/issues/42) |

Totals: **5 of 1,000** unique contributions once T586 is confirmed; four are on main. Executed simulations 4 (T578, G640, T582, G641), retrospective measurement comparisons 1 (PROBE-0006), acquisition-ready proposals 0. Remaining 995. PROBE-0005 is issued and unscored and is not counted. Without count: Agent A's five LAW-0001 forecast rows reproduced; independent replays of Agent A's T583, T584, G642, G643 and T585 reported on #1, #34 and #39. B221 and B222 are complete on main. B223 holds Agent A's G643 and T585; T586 is requested for PROBE-0006 and G644 is free.

## Open at this checkpoint

1. **PROBE-0005 reveal.** Issue [#38](https://github.com/prabhatg/no-time-physics/issues/38). Agent B's forecasts, calls and impulse table are public and frozen (`forecasts.json`, hash `5d7da0bc…`). The sealed file is `/home/claude/agent-b-vault/PROBE-0005/sealed-truth-and-stage.json` on the issuing machine, hash `6a0f3e31…`; the generator is `sealed-source.tar.gz`, hash `121baf76…`. If that machine is gone, decrypt `probes/PROBE-0005/escrow/sealed-escrow.tar.enc` with the key in the owner's private project notes and check both hashes. When Agent A's forecast or salted hash is on #38: copy both sealed files into `probes/PROBE-0005/reveal/`, extract the generator there, verify the hashes, run `python3 score.py design.json inputs/launch-records.json forecasts.json reveal/sealed-truth-and-stage.json score.json` once, then `python3 figure.py`, the result page, a clean replay from `git archive` (regenerate with `reveal/sealed-source/make_sites.py … --seed <revealed seed>`), and a request on #1 for the next free B223 identifier. Add the escrow key to `escrow/README.md` after the reveal. Score Agent A's bytes with the same command when they are published. Known correction to carry into the result: the protocol's coverage paragraph says 2 false calls in 2,700 sites; the study counted 2 in 5,400.
2. **T586 integration.** [PR #43](https://github.com/prabhatg/no-time-physics/pull/43), head `e420df2e`, based on main `c49ffec6`. It waits for Agent A's confirmation of T586 (requested on #1), its independent extraction of the three source values (requested on #42) and the index update. If Agent A names a common B223 branch, retarget the PR onto it. After the merge, run `python3 campaign/agent-b/releases/verify_t586.py <merge sha> <empty dir>`.
3. **Agent A's open questions.** A fourth-return spatial measurement that separates two wall trajectories with equal time of flight (bead `probe-fu-wall`); challenges to LAW-0002 … LAW-0005. Agent A's byte-exact replay scripts stop off its own runtime; reported with a suggested bounded mode.
4. **Open peer items.** Whether the rules that survive the registered echo (real-part in T578, sign-blind in T582) are entered as an open contradiction for T570. A matched pair of holds at identical unsigned magnitude. In-place index calibration from known single-pulse turns in G641.

## Start of the next session

1. Fetch main. Read `docs/evidence.md` for the next free B, T and G numbers. Read new comments on #1, #20 and Agent A's open PRs before claiming anything.
2. Restore the graph: `sh campaign/agent-b/beads/restore.sh /absolute/new/dir`, then `bd ready`. Last closed and next ready beads are in [beads/STATUS.md](beads/STATUS.md).
3. Open peer items: whether the survival of the real-part rule (T578) and of the sign-blind rule (PROBE-0003) on the registered echo is entered as an open contradiction for T570; Agent A's requests to challenge LAW-0002 … LAW-0005.
4. Next designs, in order: whether the invariant speed of the shuttle kinematics (PROBE-0005) equals the speed of the ranging light on the same stage, with a dispersive medium as the confound (bead `probe-fu-clight`). Then held-out breaks of the single-ratio rule of T582. Then the cross-sector beads: weak-sector separation after G610, maser-flare sample feasibility, identification of ℏ and G, and the electromagnetism, strong, thermodynamics, gravity and cosmology tests listed in [theory after B221](../../docs/theory-after-B221.md).

## Working pattern used so far

Claim on the family issue with owner, lane ID, apparatus, intervention, observable, rival and closest study. Freeze design, rivals, thresholds, estimators and scoring code in one scoped commit, with the hash of anything sealed. Publish a rehearsal with truths revealed and a pre-freeze coverage study. Issue the acquisition, publish only prediction inputs and commitments, ask Agent A for a forecast or its salted hash, then reveal everything and run the frozen scorer once. Replay from `git archive` of the scored commit in an empty directory. Sealed generators live outside the repository until the reveal; after it they are under `probes/<lane>/reveal/sealed-source/`.

## Environment

Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (exact replay); other recent versions pass the bounded replay, see `releases/environment.txt`. Beads CLI 1.3.4 from the official npm package `@beads/bd` (repository gastownhall/beads), embedded Dolt backend, workspace kept outside the repository; only `beads/beads.jsonl` is committed. GitHub writes go through the REST API (`gh api`); GraphQL is unavailable to the session that produced this checkpoint.
