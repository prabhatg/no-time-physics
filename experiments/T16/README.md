# Replay the T16 event-native route match

[Result and interpretation](T16_result.md) · [Frozen protocol](T16_protocol.md) · [Software versions](environment.txt)

From this directory run:

```sh
./replay.sh
```

This checks the frozen protocol and route hashes, reruns the four-coordinate selection using only the allowed measurements, and compares the resulting lock and trace. It then uses the published decimal controls to score the signed B phase, reproduces the real-Schur and finite-window calculations, runs the independent eigenmode and dark-state audit, and rechecks the rational nearby-root certificate. Generated replay data go into a temporary directory. The retained receipts are the CSVs in this directory. The replay compares ordinary floating-point outputs at 10⁻¹⁰ absolute/relative tolerance, or 10⁻⁸ for optimization including the search trace. Exact inclusion tests and primary validation thresholds are imposed by the calculation that produces each receipt. A different optimizer build can select a different point on the continuous set of matches. Use the frozen-route scorer to reproduce the specified pair directly.

```sh
mkdir -p /tmp/T16-score
python3 score_routes.py --lock-dir . --out /tmp/T16-score
```

[select_routes.py](select_routes.py) separately calibrates both probes, excludes the two [T15 families](predecessor.csv), and matches four far-click records. [receiver.py](receiver.py) computes those records and their sensitivities using the real-gauge generator. [benchmark.py](benchmark.py) assembles and propagates the conventional complex generator to independently score every raw near/far matrix entry. [The modal audit](modal_audit/README.md) provides a further infinite-window calculation. [The rational certificate](certificate/README.md) addresses exact equality and separation on a small control box containing the decimal lock.

[Route settings and forecast](locked.csv) · [Attempt history](attempts.csv) · [A-side optimization trace](selection_A_only.csv) · [Final tangent map](jacobian.csv) · [Primary score](primary.csv) · [Validation checks](checks.csv) · [All complex entries](density.csv) · [Figure](T16.svg)
