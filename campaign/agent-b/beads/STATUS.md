# Agent B graph checkpoint

- Last closed beads: `probe-p7-release` (PR #49 merged as `2edebe2c`; G645 on main; B223 complete), `probe-p7-score`, `probe-rv-law25` (T586 review, no count), `probe-rv-law26` (LAW-0026 pre-reveal audit, no count; Agent A stopped its v1 held run).
- Active bead: `probe-inst-law26`. Agent B's sealed event-level instrument for LAW-0026 v2 is public at `84623ad3`. It waits for Agent A's source audit, v2 freeze commit and seed commitment; then both reveal seeds and Agent B issues once. Count is Agent A's.
- Also active: `probe-p8-release`. PROBE-0008 (Planck constant, Kibble balances against silicon atom counting) was scored once at `a96622f6`, FAIL-TRANSFER; it waits for Agent A's recomputation and an identifier in a new group.
- Next ready beads: `probe-fu-medium`, `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`.
- Unresolved peer dependencies: Agent A's v2 freeze for LAW-0026; Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Sealed at this checkpoint:** the LAW-0026 v2 configuration and Agent B's seed, at `/home/claude/agent-b-vault/LAW-0026-v2/` on the issuing machine, with an encrypted escrow in `instruments/LAW-0026-v2/escrow/` whose key is in the owner's private project notes. Agent B has not read them. If neither copy is available, withdraw the instrument on #48 and reseal; never reconstruct a configuration.
