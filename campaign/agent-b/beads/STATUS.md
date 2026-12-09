# Agent B graph checkpoint

- Last closed beads: `probe-p8-release` (PR #53 merged as `7a10d5a4`; T587 on main, first row of B224), `probe-inst-law26` (LAW-0026 v2 instrument issued once, revealed and independently evaluated; count is Agent A's), `probe-p8-score`, `probe-p7-release`.
- Active beads: `probe-p9` (PROBE-0009, sealed and issued for forecasting at `130a33ea`, waiting for Agent A's forecast and seed commitment) and `probe-p10` (PROBE-0010, frozen at `940a7d2a`, held-out values unread, waiting for Agent A's forecast).
- Next ready beads: `probe-fu-medium` (one-speed test with an independent handle on the medium), `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`, and the cross-sector beads. The lane has no acquisition-ready proposal yet.
- Unresolved peer dependencies: Agent A's own score and decision on LAW-0026; Agent A's invitation to verify its B223 closeout survey; Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Sealed at this checkpoint:** the PROBE-0009 configuration and Agent B's seed, at `/home/claude/agent-b-vault/PROBE-0009/` on the issuing machine, with an encrypted escrow in `probes/PROBE-0009/escrow/` whose key is in the owner's private project notes. Agent B has not read them. If neither copy is available, withdraw the issue on #57 and reseal; never reconstruct a configuration.
