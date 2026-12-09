# Frozen forecasts and subsequent edits in B178–B197

All 100 original ZIPs match their batch SHA-256 entries. Inside every ZIP, all members match its manifest, and the files tracked in its scoped Git bundle match the archived checkout. Each scoped history starts with its declared freeze commit, including the numeric forecasts, cases and protocol. The first commit containing the primary score descends from that freeze. The primary protocol, cases and forecasts have no intervening edits in these histories. Each primary score table retained the bytes of its first committed version. [Archive inventory with all commit and content hashes](../supplements/B197-archive-audit/inventory.jsonl)

Across the primary score tables, all 1,123 candidate–rival pairs have the same labels as their frozen settings and channels. The largest absolute difference between a frozen forecast and its transcription into a score table was 4.944 × 10⁻¹³ (T496). The audit enforces an error below 10⁻¹⁰ after scaling by the larger of one and the magnitudes compared. This comparison checks transcription. The scientific residual between a forecast and its observed reading is a separate column in the experiment’s results. The [acquisition report](B178-B197-denominators.md) identifies missing readings and the unit of every denominator.

## Implementation changes

The 100 scoped histories contain 210 commits. Ninety-two studies have two commits, seven have three and G570 has five. Files present at the freeze with extensions JSON, CSV, TSV, Markdown, SMT2 and Lean agree byte-for-byte with the final archived version in all studies. Seven studies changed a pre-existing implementation or replay file. A separate study, G558, added a formal follow-up without changing a frozen file.

| Study | What followed the primary acquisition | What a reader can verify |
|---|---|---|
| [T470](../experiments/T470/reporting-note.md) | The reporting code could not JSON-serialize a NumPy pass count. A first acquisition commit preserved the raw records, joint statistics and scores. A later commit converted the summary counts to native integers and generated the summary, report and figure. | The frozen-code change is in `score.py`. Compare scoped commits `4cfcde878b63` and `9793a965102f`. |
| [T490](../experiments/T490/cutoff.csv), [T491](../experiments/T491/cutoff.csv), [T492](../experiments/T492/cutoff.csv), [G553](../experiments/G553/cutoff.csv) | A post-score cutoff sweep tested how finite-flux predictions vary as the truncation increases. | The additions include the new script and data. The replay command and target list were extended. The primary score table retains the registered cutoff. |
| [T493](../experiments/T493/twist-check.txt) | A post-score algebraic check tested whether a statistical boundary sign can be imitated by a flux twist. | The check and its output are separate from the primary scores. The replay command and file list were extended. |
| [G558](../experiments/G558/shared-edge.md) | A post-score Lean check addressed the shared-edge cancellation identity. | The supplement added two files without modifying an initial file. |
| [G570](../experiments/G570/closure/result.md) | After the primary score, a new freeze registered the exact two-hop experiment. A later commit recorded four readings on each of three preparations. A final edit changed the conditional display at zero returned mass to “undefined (no return)”. | The extension’s freeze is `d7f8b16d5bcc`; its score commit is `4add853eb4d1`. The final edit touched the extension’s reporting code and prose. Its scored table, cases, forecasts and protocol remained intact. The primary replay command and target list gained the extension. |

The audit checks ancestry and content as represented in the recovered bundles. These histories establish the order of committed artifacts. Public publication of the recovered archives occurred later, so their commit metadata cannot independently attest when someone first inspected the data. A retrospective comparison with an already-published measurement has a different evidentiary status from a held-out simulation. The batch reports identify model assumptions, negative results and the measurements whose values were already available. [Acquisition denominators and reuse](B178-B197-denominators.md)

## Repeat the archive audit

From a checkout containing all 100 original ZIPs, run the following commands with Python 3.10 or later and Git. The program extracts into temporary directories and compares the original archives and scoped histories. It reads simulation results already present in those archives. Each experiment also supplies its own simulation replay, and the individual batch pages link those logs.

```sh
python3 supplements/B197-archive-audit/audit.py . --output /tmp/B178-B197-inventory.jsonl
cmp /tmp/B178-B197-inventory.jsonl supplements/B197-archive-audit/inventory.jsonl
```

The full recovery audit reproduced the previous session’s inventory byte-for-byte. Its SHA-256 is `90a7da20f43a78e3f3611085a1b4eba1f4fbfdde840683a81968a761897083ea`. [Audit source](../supplements/B197-archive-audit/audit.py) · [One JSON record per original archive](../supplements/B197-archive-audit/inventory.jsonl)
