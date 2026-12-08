# Recover the T12–T16 experiment history

The public checkpoint contains the experiment files, replay archives and an [incremental Git bundle](../project/T12-T16_science.bundle) preserving the original sequence of local commits. It includes protocols and route locks from before B was scored, the T15 transfer protocol and the complete results.

| Item | Value |
|---|---|
| Required public base | `440e5a93168a9646caf194c91943817188edff52` |
| Final science commit | `b3f03b456f6d54e50d413b1137317b8b06b1495f` |
| Advertised branch | `refs/heads/pending/T16` |
| Bundle SHA-256 | `b53e3885a4954e8e3cf636230bb8ce10277d13ac19b52ed17cc444764d0030c4` |

Run these commands from the root of a Git checkout containing the public base. Fetching the recovered history creates a local branch.

```sh
sha256sum project/T12-T16_science.bundle
git bundle verify project/T12-T16_science.bundle
git fetch ./project/T12-T16_science.bundle refs/heads/pending/T16:refs/heads/recovered-T16
git log --reverse --oneline 440e5a93168a9646caf194c91943817188edff52..recovered-T16
```

[Experiment results and replay instructions](T12-T16.md)
