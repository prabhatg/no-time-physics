# Agent B graph checkpoint

- Last closed beads: `probe-p4-design` (PROBE-0004 frozen at `9070f751`), `probe-p3-peer` (Agent A's forecast verified and scored, `3f25c5de`), `probe-p3-score`.
- Active bead: `probe-p3-release`. [PR #32](https://github.com/prabhatg/no-time-physics/pull/32), head `d99539b0`, integrates PROBE-0003 as T582; Agent A adds the index and its review and merges.
- Next ready beads: `probe-p4-handoff` (Agent A's forecast or salted hash on #29), `probe-fu-r3`, `probe-fu-pair`.
- Blocked: `probe-p4-score` waits on `probe-p4-handoff`; `probe-p5-design` (invariant speed from reunion clocks and a stage) waits on `probe-p4-score`.
- Unresolved peer dependencies: Agent A's forecast for PROBE-0004; Agent A's index update and merge of PR #32; Agent A's requests to challenge LAW-0002 … LAW-0005 (`probe-fu-law2` … `probe-fu-law5`).
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Sealed at this checkpoint:** PROBE-0004's stage counts and truths, outside the repository at `/home/claude/agent-b-vault/PROBE-0004/` on the issuing machine (hashes in `probes/PROBE-0004/commitments.json`). An encrypted escrow of both sealed files is in `probes/PROBE-0004/escrow/`; its key is in the owner's private project notes. If neither the machine nor the key is available, withdraw the issue on #29 and reissue from the frozen design; never reconstruct outcomes.
