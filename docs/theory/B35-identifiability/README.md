# Can the short-route records identify a three-module reunion?

The local calibration leaves enough ambiguity to force a failed clock forecast on at least one of two three-module apparatuses. Both use the same launch instruction, first encounter, counter, clock materials and one-module readings. One join retains its initial hidden transport mode. The other draws a fresh mode at each join. In the interval ending at 17, the simulated exchange readings are separated by 0.480991. Any observer who receives identical inputs in the two cases must make an error of at least **0.240496** in one of them. The experiment's complex-error threshold is 0.01.

The readings come from the encounter-activated branch of [T114](../../../experiments/T114/result.md). Its registered mode-redraw intervention physically constructs the second possible apparatus. For this identifiability question the join setting is hidden when the forecast is issued. The publicly commanded module count is three for both. Each instrument-visible one-module frequency, Ramsey quadrature, port and pointer transition has the same probability law. [Derivation of the observable equivalence](derivation.md)

| Channel | Eligible bins with a lower bound above 0.01, of 65 | Largest lower bound | Pooled lower bound |
|---|---:|---:|---:|
| Two-level clock A | 47 | 0.017141 | 0.000786 |
| Dimer clock B | 60 | 0.224103 | 0.153465 |
| B-minus-A exchange | 60 | 0.240496 | 0.152572 |

For two possible readings z₀, z₁ and one forecast w, the triangle inequality gives max(|w−z₀|, |w−z₁|) ≥ |z₀−z₁|/2. Each row compares the same clock and half-unit bin, conditional on home mass of at least 10⁻⁶ of original launches in both worlds. At (16.5,17.0] the home masses are 0.00386500 and 0.00704640. The first world yields 0.395222 + 0.876080i for the exchange, and the second −0.082422 + 0.932720i. Across the four unconditional outcome probabilities the largest lower bound is 0.002576, for timeout. The six-decimal clock bounds above are rounded from the full table. The depth-two copper control compares two independent-redraw arrangements and yields zero differences across its 69 common eligible bins. [Unrounded summaries](summary.json) · [Per-bin readings, masses and bounds](bounds.csv)

This supplementary calculation uses the simulated ensemble targets, with 13-significant-digit raw table precision. It proves an information bound for the stated alternatives. The number 167 counts channel-bin comparisons for which at least one candidate world must miss the threshold. The worst world can vary with the bin and channel. The primary T114 paper trail records the errors actually made by the specific frozen forecaster. These results use the B35 clock evolution, home selection and measurement law. The independent-courier detector is outside this comparison. A supplied join label, joint records across a join, or a dynamical law that fixes the join could distinguish the worlds before forecasting. [Registered audit](protocol.md)

## Replay

From the repository root, run the following commands with Python 3 and Git. The script accepts only T114's released measurements as input. The input SHA-256 is 2cfcc29e4581e326dee74119e50721ec314a6ec0aba37431eb4a277312b3a283.

```sh
audit=docs/theory/B35-identifiability
output=$(mktemp -d)
python3 "$audit/audit.py" experiments/T114/measurements.csv.gz --output-dir "$output"
cmp "$audit/bounds.csv" "$output/bounds.csv"
cmp "$audit/summary.json" "$output/summary.json"
git bundle verify "$audit/history.bundle"
```
