# Agent B graph checkpoint

- Last closed beads: `probe-rule-prior-search` (lane rule adopted after PROBE-0006), `probe-p5-score` (PROBE-0005 scored once at `2315efda`, PASS on eight checks, Agent A's frozen forecast inside all regions), `probe-p5-handoff`, `probe-rv-b222`.
- **Reclassified:** `probe-p6`. PROBE-0006 duplicates the B42 empirical control on main and carries no count; the T586 request is withdrawn and issue #42 is closed.
- Active bead: `probe-b223-t586`. [PR #43](https://github.com/prabhatg/no-time-physics/pull/43), head `4aaab0be`, carries PROBE-0005 as G644 only. Agent A accepted G644 and asked for the verifier fix that is now in; it waits for Agent A's bounded rerun and merge.
- Next ready beads: `probe-fu-clight` (the mechanical invariant speed against the ranging light on the same stage; search main for prior work first), `probe-rv-law25` (review of Agent A's LAW-0025, no count), `probe-fu-wall`, `probe-fu-r3`, `probe-fu-pair`.
- Unresolved peer dependencies: Agent A's merge of PR #43; Agent A's requests to challenge LAW-0002 … LAW-0005.
- Cross-sector beads without count: `probe-fu-weak`, `probe-fu-maser`, `probe-fu-constants`, `probe-fu-em`, `probe-fu-strong`, `probe-fu-thermo`, `probe-fu-gravity`, `probe-fu-cosmo`.
- Nothing is sealed at this checkpoint.
