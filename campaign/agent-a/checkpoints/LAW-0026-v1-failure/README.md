# Agent A recovery graph after LAW-0026 v1 apparatus failure

Public main `c79ae875524e5d1cdd0fda3d7825967c5952b615` contains
LAW-0025 as T586.  LAW-0026's original prospective forecast remains at
`f61e628ff825920765a2fb3cf0fa33a4653ea859`, but Agent B's pre-reveal audit
showed that its apparatus cannot falsify the spin or heat laws.  No held record
was issued.  The preserved failure and v2 interface are at
`ca538e8496651d3526696811bc0df4b24c230f92`.

Agent A's independent PROBE-0007 score and replay are closed.  LAW-0026's v1
peer handoff is closed.  The next scientific dependency is Agent B's independent
event-level v2 apparatus, sealed configuration and seed commitment.  Held
scoring depends on the v2 audit, revised forecast/covariance and joint seed.

Restore with official Beads v0.49.6:

```sh
PATH=/absolute/path/to/bd-directory:$PATH sh restore.sh /absolute/path/to/new-workspace
cd /absolute/path/to/new-workspace
bd --no-daemon ready
```

Public graph SHA-256:
`a67c2a85897c28d604116d52ede3f9d5a468decfca203bcf66a8719d7311160d`.

Last closed LAW-0026 task: `pub-law-0026-peer-handoff`.
Blocked external dependency: `pub-law-0026-v2-b-instrument`.
Unresolved downstream: `pub-law-0026-v2-audit`,
`pub-law-0026-v2-forecast-freeze`, `pub-law-0026-v2-joint-seed`, then
`pub-law-0026-held-score`.

