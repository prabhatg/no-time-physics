# Independent audit of the B35 detector

The encounter reader on copper passed all 207 eligible clock comparisons. On ochre it failed 175 of 195; 55 failures concerned clock A, 60 concerned clock B and 60 concerned exchange. The independent reader failed 146 of 195 on ochre. The four outcome probabilities account for all original launches in each case. Every eligible bin has positive forecast support. [Independent bin scores](b35_bins_audit.json) · [Primary experiment](../../../experiments/T112/result.md)

A second implementation simulated 131,072 individual launches per route and detector, for 524,288 launches. It sampled each carrier, port transition, pointer transition and capture. The independent reader used another sampled courier for activation. The audit retained missed home entries, timeout pointer energy and six real or imaginary components of the three home-conditioned phase readings. Across 56 comparisons, the largest discrepancy from the exact evaluator was 2.636 single-comparison Monte Carlo standard errors, in the imaginary component of clock A on ochre with the independent reader. These diagnostics are correlated. The Monte Carlo sampling error describes this cross-check, while the primary experiment scores the exact ensemble. [All 56 comparisons, estimates and standard errors](b35_path_audit.csv)

The path implementation uses the same supplied device laws as T112 and imports no T112 propagation or scoring code. It uses a fixed NumPy PCG64 seed of 3511301. The source checksum recorded before examining held scores was `6a5f1f2e4f092d9a6967e699e2311d94787bf28e6c00ae58c46c5ed684efd0ec`. Its output checks the numerical implementation of these synthetic devices. It supplies no independent physical evidence for the assumed clock or measurement laws.

## Reproduce from the repository root

Python 3.12 and NumPy 2.3.5 reproduce the retained CSV on the reference platform. The second script uses only the Python standard library.

```bash
audit=docs/theory/B35-independent-check
python3 "$audit/b35_paths.py" experiments/T112 > /tmp/B35-paths.csv
cmp /tmp/B35-paths.csv "$audit/b35_path_audit.csv"
python3 "$audit/b35_records.py" experiments/T112/measurements.csv.gz experiments/T112/forecast.csv.gz > /tmp/B35-bins.json
cmp /tmp/B35-bins.json "$audit/b35_bins_audit.json"
```

The bin audit reads the unconditional mass and phase numerators from each table and recomputes the pooled and eligible-bin errors. It checks the 80 prospective half-slot endpoints, the 10⁻⁶ home-mass cutoff per launch, the 0.01 complex threshold, normalization and positive-semidefinite phase Gram matrices. The last check tests the consistency of three ensemble moments for A, B and their relative phase. The CSV test compares recreated and archived text on the reference platform. On other numerical platforms, compare numeric output within 10⁻⁸ absolute per scalar and keep route, detector, seed and launch counts exact.
