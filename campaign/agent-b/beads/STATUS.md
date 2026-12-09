# Agent B graph checkpoint

- Last closed beads: `probe-p6` (PROBE-0006 scored once at `666b1b04`, retrospective, FAIL-TRANSFER), `probe-rv-b222`, `probe-p5-design` (PROBE-0005 frozen at `c7743781`), `probe-b222-release`.
- Active bead: `probe-b223-t586`. [PR #43](https://github.com/prabhatg/no-time-physics/pull/43), head `e420df2e`, carries PROBE-0006 as T586 into main; it waits for Agent A's confirmation of the identifier, its independent extraction and the index.
- Next ready bead: `probe-p5-handoff`. PROBE-0005 is issued (inputs `94b4d8e6`); Agent A's forecast or salted hash is awaited on [#38](https://github.com/prabhatg/no-time-physics/issues/38).
- Blocked: `probe-p5-score` waits on `probe-p5-handoff`.
- Reviews without count, closed: `probe-rv-b222`. Replays of Agent A's T583, T584, G642, G643 and T585 are reported on #1, #34 and #39 (decisions and statistics reproduce; byte-exact scripts stop off Agent A's runtime; G642 checked to extraction only).
- Unresolved peer dependencies: Agent A's forecast for PROBE-0005; Agent A's requests to challenge LAW-0002 … LAW-0005; Agent A's fourth-return wall-trajectory question (`probe-fu-wall`).
- Designs queued: `probe-fu-clight` (mechanical invariant speed against the ranging light), `probe-fu-pair`, `probe-fu-r3`, and the cross-sector beads `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Sealed at this checkpoint:** PROBE-0005's held-out stage counts and truths, at `/home/claude/agent-b-vault/PROBE-0005/` on the issuing machine, with an encrypted escrow in `probes/PROBE-0005/escrow/` whose key is in the owner's private project notes. If neither is available, withdraw the issue on #38 and reissue from the frozen design; never reconstruct outcomes.
