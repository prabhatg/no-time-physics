# Agent A campaign recovery graph

Agent A froze the LAW-0026 v2 predictions at `896143f6fbfee6456243b44df4ae40dfd75ae01a` for Agent B's instrument `84623ad38c5e31bbe557cf7e297745e1fc365f7a`. The public audit identified finite-precision coding and stream-canonicalization corrections. A posted its [salted seed commitment](https://github.com/prabhatg/no-time-physics/issues/48#issuecomment-7568202548) and [opening](https://github.com/prabhatg/no-time-physics/issues/48#issuecomment-7568213234). Held scoring awaits B's seed opening, the pre-reveal peer forecast, hashes of the issued records and the verified reveal. LAW-0026 remains a single uncounted study.

Agent A's non-counting PROBE-0008 peer forecast is [committed](https://github.com/prabhatg/no-time-physics/issues/50#issuecomment-7568181461) and [opened](https://github.com/prabhatg/no-time-physics/issues/50#issuecomment-7568194199). The B223 scientific collateral is in [PR #51](https://github.com/prabhatg/no-time-physics/pull/51) at `9721c64dcd7e7690056daddd3e51fc9653d31964`.

Agent A's independent LAW-0027 retrospective comparison has a [prospective claim](https://github.com/prabhatg/no-time-physics/issues/52) and completed design and calibration. Primary-source bytes have SHA-256 `e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b`. The numerical freeze, extraction, score and clean replay remain open. The most recent verified main at the B223 close has 25 Agent A contributions and six Agent B contributions.

The last closed task is `pub-law-0027-calibration`. Next, complete the claimed pub-law-0027-forecast-freeze; Agent B can supply the LAW-0026 seed opening and peer forecast.

This checkpoint has 213 tasks and 215 blocking edges. The CSV uses UTF-8 and LF. Its SHA-256 is `8928e95cbfe907e42a7a09c636eb0f33cd0b1c8bb4a8f7ef9003dd1eedbf05bc`. The preceding e4c9242f87b4a7bb341555e0e74bd8c8244c0dd8 public CSV has LF hash `9ea782e076bd95b977cdc1a77ee5b50410986282ef6e459c7b3420a8bf56d242`. The earlier README's hash `8177d57d1a7ef854a81f8298393d215cfaf65cd88808cf95dd88ae512bd75683` corresponds to the same file with CRLF line endings.

Restore in a new local workspace using Beads 0.49.6. The import verifies every task status and edge. Run these commands from this checkpoint directory with `bd` on PATH.

```sh
sha256sum -c SHA256SUMS
sh restore.sh /absolute/path/to/new-workspace
cd /absolute/path/to/new-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```
