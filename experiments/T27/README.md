# Reproduce the T27 two-detector packet test

[Results](T27_result.md) · [Frozen protocol](T27_protocol.md) · [Software versions](environment.txt)

Run `./replay.sh` from this directory. It validates both frozen hashes, independently fits the two rest specimens, rebuilds the unclocked predictions, computes both detector responses over their complete finite bands, repeats the coherent Fourier reconstruction, and compares every regenerated CSV in a fresh directory. Replay tolerances are 2×10⁻⁹ absolute and 10⁻⁹ relative on numeric CSV fields; the underlying physics checks retain their own frozen thresholds. Empty reflected conditional fields indicate a dark reference port.

```sh
python3 predict.py --out /tmp/T27-predictions
python3 score.py --lock-dir /tmp/T27-predictions --out /tmp/T27-score
python3 figure.py --data /tmp/T27-score --out /tmp/T27-score/T27.svg
```

[Packet definitions](common.py) · [Unperturbed direct solver](lattice.py) · [Independent recurrence and detector records](transport.py) · [Coherent time reconstruction](packet_time.py) · [All finite strengths](strengths.csv) · [Fitted weak limits](weak_limits.csv) · [Checks](checks.csv)
