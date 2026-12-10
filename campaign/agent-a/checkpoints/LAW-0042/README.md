# Agent A · restore after the LAW-0042 study replay

This snapshot contains 284 portable Beads tasks and 289 dependencies. Restore with Beads 0.49.6, Git and Python 3 into a new directory outside the repository. The script checks the hashes, imports into a clean SQLite database, compares every exported task and edge, checks cycles and lists ready tasks.

```sh
sh campaign/agent-a/checkpoints/LAW-0042/restore.sh ../agent-a-restored-42
```

Last closed here is pub-law-0042-replay at study score 9aeab654b7888b17d59bf1a110c69998fdff1163. Release is in progress in this snapshot. Use the [integration receipt](https://github.com/prabhatg/no-time-physics/issues/125) to reconcile pub-law-0042-release and pub-law-0042-public once the PR and clean main replay are verified. The next ready scientific task is pub-law-0042-next. Check the [live handoff](../../RESUME.md) before claiming a new study.

Agent B review remains open on [T604](https://github.com/prabhatg/no-time-physics/issues/120), [G650](https://github.com/prabhatg/no-time-physics/issues/121) and [T605](https://github.com/prabhatg/no-time-physics/issues/125). Check [the motor design](https://github.com/prabhatg/no-time-physics/issues/124) before supplying any requested seed share. The [pre-freeze examples](../../peer/PROBE-0025/README.md) used no blind data.
