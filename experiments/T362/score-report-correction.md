# T362 · Reporting correction after the first scoring attempt

The frozen source and numerical forecast are at commit 3aa670a79b581e720206dae69808d6b4f7e25125. The Fock calculation and the registered comparisons ran and wrote both numerical CSVs. When the report writer attempted to serialize a NumPy Boolean as JSON it raised `TypeError: Object of type bool is not JSON serializable`. The first scoring checkpoint retains those CSVs and their original signed measurements. The next commit casts just the two summary verdicts to the standard Python Boolean type. All numerical comparisons still use the original thresholds and computations. No material, case, evaluator, cutoff, prediction or primary score changed. After rerunning, forecast.csv, paths.csv and scores.csv matched the original byte-for-byte.

First scoring output SHA-256 values:

- forecast.csv  `a1b7380d1345ca2742e22a36074277532e684eb68bebaba2b2c732f06c769a09`
- paths.csv  `f30bd548ae05bfd93faf90d0bafa323fd0e0e9e89b36516ed22aec28806a4b2f`
- scores.csv  `9bf99d2149eed7cbcee50329531c2231259a589db40d1fbbd3f2e4dd36cf700c`
