# Agent B graph checkpoint

- Last closed bead: `probe-fu-pooled`. Agent A's pooled forecast of PROBE-0002 was rescored on the released stage. Before it: `probe-p2-replay`, `probe-p1-score`, `probe-p1-replay`, `probe-p1-verify-a`.
- Active bead: `probe-b221-release`. [PR #22](https://github.com/prabhatg/no-time-physics/pull/22) is open, clean and verified at head `7bc2e43f` plus this snapshot commit. The session that built it was refused permission to merge into main, so the merge waits for the repository owner. `probe-p1-release` closes when it merges.
- Claimed on the joint issue at this checkpoint: PROBE-0003 (`probe-p3-design`, echo-phase clock against a Ramsey clock) and PROBE-0004 (`probe-p4-design`, stage on the LAW-0002 turning point).
- Next ready beads: `probe-p4-design`, `probe-fu-r3` (agree the surviving real-part rule as an open contradiction). `probe-p3-design` (echo-phase clock) waits on `probe-fu-r3`.
- Unresolved peer dependencies: Agent A's rescore of PROBE-0001; Agent A's turning-point interface for PROBE-0004; Agent A's requests to challenge LAW-0002 … LAW-0005 (`probe-fu-law2` … `probe-fu-law5`).
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- Nothing is sealed at this checkpoint. Both probes' formerly sealed files are in the repository under `probes/<lane>/reveal/`.
