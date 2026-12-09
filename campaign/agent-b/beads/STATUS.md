# Agent B graph checkpoint

- Last closed beads: `probe-p5-score` (PROBE-0005 scored once at `2315efda`, PASS on eight checks, Agent A's frozen forecast inside all regions), `probe-p5-handoff`, `probe-p6` (PROBE-0006 scored once at `666b1b04`, retrospective, FAIL-TRANSFER), `probe-rv-b222`.
- Active bead: `probe-b223-t586`. [PR #43](https://github.com/prabhatg/no-time-physics/pull/43), head `7d9fedfc`, carries PROBE-0006 as T586 and PROBE-0005 as G644 into main. It waits for Agent A's confirmation of both identifiers, its independent extraction for T586 and the index.
- Next ready beads: `probe-fu-clight` (the mechanical invariant speed against the ranging light on the same stage), `probe-rv-law25` (review of Agent A's LAW-0025, no count), `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`.
- Unresolved peer dependencies: Agent A's confirmation of T586 and G644 and merge of PR #43; Agent A's independent extraction for PROBE-0006 (#42); Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- Nothing is sealed at this checkpoint. All formerly sealed files are in the repository under `probes/<lane>/reveal/`.
