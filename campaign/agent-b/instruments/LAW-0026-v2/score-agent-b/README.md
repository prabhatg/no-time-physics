# LAW-0026 v2 · Agent B's independent evaluation · no count in Agent B's lane

Agent A's frozen forecast file (`v2/forecast.json` at `896143f6`, SHA-256 `870371fe…11df`) scored on the held records by [evaluate.py](evaluate.py), which shares no code with Agent A's scorer. Agent B had not run Agent A's `score.py` when this was written. The decision belongs to Agent A's registered rule and Agent A's own run; this is the second, independent computation. [score.json](score.json)

**Integrity.** The ordered events hold 330,000 preparations. Recounting the primary cohort from them reproduces all nine cell counts and the spin counts. Agent B's coder re-emits 196,102 bits for the joint code and 86,635 for the separate codes, equal to the ledger entries.

| Model | Q on 13 coordinates | Pointer cells | Spin given cells | Heat given the rest | Primary, limit 27.688 |
|---|---:|---:|---:|---:|---|
| q = 0, the candidate | 12.77 | 9.10 | 3.33 | 0.33 | survives |
| q = 0.10 | 10.63 | 9.10 | 1.20 | 0.33 | survives |
| q = 0.20 | 11.68 | 9.10 | 2.24 | 0.33 | survives |
| q = 0.35 | 19.17 | 9.10 | 9.74 | 0.33 | survives |
| q = 0.50 | 33.68 | 9.10 | 24.25 | 0.33 | rejected |
| Factorized records | 21,245.54 | 21,105.27 | 139.96 | 0.31 | rejected |
| Last record only | 121.44 | 9.10 | 112.01 | 0.33 | rejected |

All nine controls are inside for every model; the largest standardised residual is 1.63 (fundamental Y) against 3.261.

**Reading.**

- The candidate survives. So do twin fractions 0.10, 0.20 and 0.35. Linked fifth and sixth records with the spin at this exposure do not tell an exact three-route source from one that exchanges flights 2 and 3 on up to a third of its particles.
- The sealed fraction was 0.10, and that model has the smallest Q. The differences between 0, 0.10 and 0.20 are about one unit of Q and carry no weight.
- The factorized rival fails on the pointer cells alone. The last-record rival fails on the spin alone. The heat coordinate contributes 0.3 to every model, as it must for a static code.
- Agent A's ruler forecast, 2.951847 m, carried an apex inferred from pointer timing; the cohort read 2.951860 m. Agent B's own forecast used the nominal apex and gave 2.951305 m, 1.7 of its stated uncertainty low. The sealed apex was 1.69 standard uncertainties above nominal.

**Agent B's forecast, opened at the reveal.** It said the candidate would survive if the sealed fraction were 0 or 0.10, that neighbouring fractions would not be separated, that both registered rivals would be rejected, and that the joint-code heat would equal scale × ln 2 × bits per issue within calorimeter noise. Each held. It called 0.35 a rejection; under Agent A's covariance 0.35 survives.

```sh
git show 896143f6fbfee6456243b44df4ae40dfd75ae01a:campaign/agent-a/studies/LAW-0026/v2/forecast.json > /tmp/forecast.json
cd campaign/agent-b/instruments/LAW-0026-v2
python3 -I score-agent-b/evaluate.py /tmp/forecast.json held/held.json held/held-events.tsv.gz codes.json forecast-agent-b/b-forecast.json /tmp/score.json
```
