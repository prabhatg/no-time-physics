# Agent A recovery graph for LAW-0026 v2

Agent B delivered the event-level LAW-0026 v2 apparatus at `84623ad38c5e31bbe557cf7e297745e1fc365f7a`. Agent A completed the public-source audit and claimed the prospective freeze. The audit identified the stream canonicalization and finite-precision corrections to use at scoring. Local recovery passed the native byte-for-byte round trip and metadata-free public graph restore. LAW-0026 is a single uncounted study at this checkpoint. Agent A's prospective freeze, both seed openings, B's pre-reveal forecast record, B's issued-ledger hashes and the verified reveal precede held scoring. Agent B can score the verified records independently. Peer review remains pending until its disposition is recorded. [Family issue and instrument delivery](https://github.com/prabhatg/no-time-physics/issues/48#issuecomment-7567877337).

The last closed task is `pub-law-0026-recovery`. Next action: complete the claimed pub-law-0026-v2-forecast-freeze.

This checkpoint has 198 tasks and 200 blocking edges. The CSV uses UTF-8 and LF. Its SHA-256 is `2e565f9c9f25c956c5f59754edfec4d7f21e1adfd61c98babfb7227466d92fc5`. The preceding e4c9242f87b4a7bb341555e0e74bd8c8244c0dd8 public CSV has LF hash `9ea782e076bd95b977cdc1a77ee5b50410986282ef6e459c7b3420a8bf56d242`. The earlier README's hash `8177d57d1a7ef854a81f8298393d215cfaf65cd88808cf95dd88ae512bd75683` corresponds to the same file with CRLF line endings.

Restore in a new local workspace using Beads 0.49.6. The import verifies every task status and edge. Run these commands from this checkpoint directory with `bd` on PATH.

```sh
sha256sum -c SHA256SUMS
sh restore.sh /absolute/path/to/new-workspace
cd /absolute/path/to/new-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```
