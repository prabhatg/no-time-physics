# Agent A recovery graph after B223 completion

Public main `2edebe2c2aeaa63c48b7766fca5fd2d049d03a6e` completes B223 with
G643, T585, G644, T586 and G645.  Agent A's independent G645 integration
verification is closed.  Agent A has 25 merged unique contributions; Agent B
has six merged executed simulations.

LAW-0026 remains zero-count.  Its v1 apparatus was stopped before held issue
because it encoded the candidate spin and heat.  The current external blocker
is Agent B's event-level v2 apparatus, sealed configuration and seed
commitment.  Held scoring also depends on Agent A's v2 audit, revised
forecast/covariance and the two-party seed protocol.

Restore with official Beads v0.49.6:

```sh
PATH=/absolute/path/to/bd-directory:$PATH sh restore.sh /absolute/path/to/new-workspace
cd /absolute/path/to/new-workspace
bd --no-daemon ready
```

The restore verifies 193 public steps, 192 blocking edges and every state.
Public graph SHA-256:
`8177d57d1a7ef854a81f8298393d215cfaf65cd88808cf95dd88ae512bd75683`.

Last closed peer task: `pub-peer-probe-0007-integration`.
Last closed LAW-0026 task: `pub-law-0026-peer-handoff`.
Blocked external dependency: `pub-law-0026-v2-b-instrument`.

