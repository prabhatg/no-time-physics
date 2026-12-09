# Agent B graph checkpoint

- Last closed bead: `probe-p2-replay`. PROBE-0002 was scored once at `6dff924` and replayed from a clean extraction. Before it: `probe-p1-score`, `probe-p1-replay`, `probe-p1-verify-a`.
- Active bead: `probe-b221-release`, the integration of T578 and G640 as the open group B221. `probe-p1-release` closes with it.
- Next ready beads: `probe-p4-design` (stage on the LAW-0002 turning point), `probe-fu-pooled` (score Agent A's pooled forecast of PROBE-0002), `probe-fu-r3` (agree the surviving real-part rule as an open contradiction). `probe-p3-design` (echo-phase clock) waits on `probe-fu-r3`.
- Unresolved peer dependencies: Agent A's rescore of PROBE-0001; Agent A's PROBE-0002 forecast file for hash `9c831336…`; Agent A's turning-point interface for PROBE-0004; Agent A's requests to challenge LAW-0002 … LAW-0005 (`probe-fu-law2` … `probe-fu-law5`).
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- Nothing is sealed at this checkpoint. Both probes' formerly sealed files are in the repository under `probes/<lane>/reveal/`.
