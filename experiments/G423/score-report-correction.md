# G423 · Reporting correction after the first scoring attempt

The frozen source and numerical forecast are at commit efc042ddece1dad27e97765dd017bb74c248b8f5. The Fock calculation and the registered comparisons ran and wrote both numerical CSVs. When the report writer attempted to serialize a NumPy Boolean as JSON it raised `TypeError: Object of type bool is not JSON serializable`. The first scoring checkpoint retains those CSVs and their original signed measurements. The next commit casts just the two summary verdicts to the standard Python Boolean type. All numerical comparisons still use the original thresholds and computations. No material, case, evaluator, cutoff, prediction or primary score changed. After rerunning, forecast.csv, paths.csv and scores.csv matched the original byte-for-byte.

First scoring output SHA-256 values:

- forecast.csv  `9f5fdb5b1074558923db99ed827b3a47ac1df17b6f983a2ffcdb53d46cf2cfb3`
- paths.csv  `f30bd548ae05bfd93faf90d0bafa323fd0e0e9e89b36516ed22aec28806a4b2f`
- scores.csv  `1efa42f9694741e3c5a1262c1c49931e42a4fb4d608a2a724cf84e9d2a17700f`
