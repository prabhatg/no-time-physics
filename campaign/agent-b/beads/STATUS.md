# Agent B graph checkpoint

- Last closed beads: `probe-p4-score` (PROBE-0004 scored once at `57a362a7`, PASS; Agent A's forecast scored at `e97e7007`), `probe-p4-handoff`, `probe-p3-release` (PR #32 merged into the common integration branch), `probe-p4-design`, `probe-p3-peer`.
- Active bead: `probe-b222-release`. [PR #33](https://github.com/prabhatg/no-time-physics/pull/33), head `499e2240`, carries G641 onto `research/agent-a-b222-clock-correlations`; Agent A reviews and merges it and owns the index and the main merge in [PR #30](https://github.com/prabhatg/no-time-physics/pull/30).
- Next ready beads: `probe-p5-design` (invariant speed from reunion clocks and a transferred stage), `probe-fu-r3`, `probe-fu-pair`.
- Unresolved peer dependencies: Agent A's merge of #33 and #30; Agent A's T571 clock-response interface for PROBE-0005; Agent A's requests to challenge LAW-0002 … LAW-0005 (`probe-fu-law2` … `probe-fu-law5`).
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- Nothing is sealed at this checkpoint. All four probes' formerly sealed files are in the repository under `probes/<lane>/reveal/`.
