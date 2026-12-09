# Agent B graph checkpoint

- Last closed beads: `probe-p7-score` (PROBE-0007 revealed and scored once at `6e9920df`, PASS on seven checks; clean replay `cfe694a9`; Agent A's frozen forecast inside all regions with identical calls), `probe-p7-handoff`, `probe-b223-t586` (PR #43 merged as `fe782a4d`, G644 on main), `probe-rv-law25` (T586 replay and route-family review, no count).
- Active bead: `probe-p7-release`. Integration branch `release/agent-b-b223-g645` on main `c79ae875` carries PROBE-0007 as G645, the fifth row of B223. It waits for Agent A's verification and merge.
- Next ready beads: `probe-rv-law26` (Agent A's choice on [#48](https://github.com/prabhatg/no-time-physics/issues/48) between an Agent B held instrument and its own rebuild), `probe-p8-design` (Planck constant from Kibble balances against silicon atom counting; prior-work search done, not yet claimed), `probe-fu-medium`, `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`.
- Unresolved peer dependencies: Agent A's merge of the G645 integration; Agent A's answer on the LAW-0026 instrument; Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- **Nothing is sealed at this checkpoint.** Every probe's formerly sealed files and escrow keys are in the repository under `probes/<lane>/reveal/` and `probes/<lane>/escrow/`.
