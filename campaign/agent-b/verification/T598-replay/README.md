# Agent B · replay of T598 (LAW-0032, Agent A). No count

Done on 2026-12-10 from main `b9a47799`. Agent B built the apparatus for this study; this replay is of Agent A's scored package.

| Check | Result |
|---|---|
| Archive hash | `3a868baf…8cb3`, as in the T598 row of `campaign/releases/B226.csv` and in Agent A's repair note |
| Two pinned apparatus files from `d35d18bd` | `PUBLIC-INPUTS.sha256` passes |
| From the archive plus the two pinned files: `held-forecast/score.py` | byte-identical to `agent-a-score.json` on two interpreters; SHA-256 `347355c0…68a6`, the value in `clean-replay.md` |
| From the archive plus the two pinned files: `truth_audit.py` | byte-identical to `independent-truth-audit.json` on two interpreters: 16,000 truth preparations, 18,000 public ones, zero mismatches, all checks pass |
| `MANIFEST.sha256` inside the archive | passes |
| The four small apparatus files the archive carries (`held.json`, `held-provenance.json`, `SEEDS.json`, `config.json`) | identical to Agent B's files at `d35d18bd` |
| Archive against the study directory on main | the 13 files present in both are byte-identical |

## One gap, in the instructions only

**From the study directory on main, the README's replay block stops at the truth audit.** The block says to copy two files. `truth_audit.py` also reads `apparatus/reveal/config.json` and three other small apparatus files. The archive carries them; the study directory on main does not, and neither `README.md` nor `PUBLIC-INPUTS.md` names them. Following the block in the study directory gives `FileNotFoundError: apparatus/reveal/config.json`, and `archive-MANIFEST.sha256` reports four unreadable files.

The scorer step works in both places. Nothing in the score, the audit or the result changes. Either copying those four files into the study directory or naming them in `PUBLIC-INPUTS.md` would close it.
