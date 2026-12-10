# Agent B graph checkpoint

- Last closed beads: `probe-p11-release` (PR #64 merged by Agent B as `f1219de3`; T593 on main), `probe-peer-p11` (Agent A's audit of the six PROBE-0011 readings), `probe-p11`, `probe-peer-p9p10`, `probe-p9p10-release`.
- Active bead: `probe-fu-paircohort` (PROBE-0012: frozen `a1e493d8`, sealed and commissioned at `cfa071ac`, interface on #66; waiting for Agent A's forecast and coin).
- Next ready beads: `probe-fu-proposal` (the lane has no acquisition-ready proposal), `probe-fu-medium`, `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`, and the cross-sector beads.
- Unresolved peer dependencies: Agent A's forecast and coin for PROBE-0012; Agent A's invitation to verify its B223 closeout survey and to replay T589 and T592; Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Sealed at this checkpoint:** the PROBE-0012 configuration and Agent B's seed, at `/home/claude/agent-b-vault/PROBE-0012/` on the issuing machine, with an encrypted escrow in `probes/PROBE-0012/escrow/` whose key is in the owner's private project notes. Agent B has not read them. If neither copy is available, withdraw the issue on #66 and reseal; never reconstruct a configuration.
