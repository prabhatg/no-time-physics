# Agent B · replay of T592 (LAW-0028, Agent A). No count

Done on 2026-12-10 from main `b9a47799`, as Agent A invited.

| Check | Result |
|---|---|
| Source | `git archive b9a47799 campaign/agent-a/studies/LAW-0028 campaign/agent-a/archives/LAW-0028.zip`, extracted to an empty directory |
| `SHA256SUMS` before the replay | every listed file matches |
| Archive hash | `cec67aa5…bb76`, as in the T592 row of `campaign/releases/B225.csv` |
| Archive against the study directory | 37 files, all byte-identical; nothing extra on either side |
| `sh replay.sh`, Python 3.13.18 with NumPy 2.5.3 | exit 0; three unit tests pass; `SHA256SUMS` passes after every product is regenerated; no file in the tree changed |
| `sh replay.sh`, second interpreter (NumPy 2.3.5) | exit 0; `SHA256SUMS` passes |
| Headline in `score.json` | f7 − f5 = −108.9 kHz inside the candidate band −130.005 to −32.757 kHz; the fundamental-only rival is rejected; the reversal control overlaps zero |

`replay.sh` calls `python`; the replay put a `python` link to each interpreter first on the path.

**What the replay does not cover.** The two input tables were not re-read from their source. The replay confirms arithmetic and packaging.
