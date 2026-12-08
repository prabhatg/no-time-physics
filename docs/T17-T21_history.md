# Recover the original protocols and predictions for T17–T21

The public batch includes a [Git bundle of the protocol and prediction records](../project/T17-T21_locks.bundle) and the [experiment results](T17-T21.md). The records capture which routes, conditions, forecasts and primary criteria were specified before scoring. T18 also preserves its initially incomplete slow-tail calculation within its own archive. These records document the computation sequence. They have no independent external timestamp before batch publication.

| History item | Identifier |
|---|---|
| Required public base | `e7790cb2b427bf93ed0e2d715dd70b212a2e1aaf` |
| Original local lock tip | `34796b0ce3ad063cfeb02e7038ce55b53d9734d3` |
| Advertised ref | `refs/heads/checkpoint/T21-locks` |
| Bundle SHA-256 | `886b4fdfc8e42991452e38956c7e0bc0b4d2b1a0305ee2beaddf1a232155d600` |

Run these commands in a checkout containing the public base. The fetch creates a local branch containing the original records.

```sh
sha256sum project/T17-T21_locks.bundle
git bundle verify project/T17-T21_locks.bundle
git fetch ./project/T17-T21_locks.bundle refs/heads/checkpoint/T21-locks:refs/heads/recovered-T21-locks
git log --reverse --oneline e7790cb2b427bf93ed0e2d715dd70b212a2e1aaf..recovered-T21-locks
```
