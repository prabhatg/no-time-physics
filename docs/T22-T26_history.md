# Recover the T22–T26 protocol and prediction history

The [archived Git history](../project/T22-T26_locks.bundle) includes each experiment’s protocol and its predictions before comparison against the independent evaluation. The [batch report](T22-T26.md) gives the outcomes. The bundle preserves the sequence of local records, which were first published together with the completed batch.

| History item | Identifier |
|---|---|
| Required public base | `ca23531cf1685a03962bf9aa7450ae15773caf9a` |
| Original lock tip | `cf25b1d35259b9378205107ec8b2c7b9985d2bea` |
| Advertised ref | `refs/heads/checkpoint/T26-locks` |
| Bundle SHA-256 | `feee66451d8c63706876e88a24efe8a04e3502f7b5a7acc813b378f16dd98ed8` |

Run these commands from a checkout containing the public base to create a local branch with the historical records.

```sh
sha256sum project/T22-T26_locks.bundle
git bundle verify project/T22-T26_locks.bundle
git fetch ./project/T22-T26_locks.bundle refs/heads/checkpoint/T26-locks:refs/heads/recovered-T26-locks
git log --reverse --oneline ca23531cf1685a03962bf9aa7450ae15773caf9a..recovered-T26-locks
```
