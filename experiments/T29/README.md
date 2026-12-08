# Reproduce the T29 Ramsey beat

[Experiment report](T29_result.md) · [Protocol](T29_protocol.md) · [Software environment](environment.txt)

Run `./replay.sh` from this directory. It checks the actual T28 calibration and protocol digests, the T29 rest fixture and the locked predictions. It then regenerates all derived CSVs and the figure in a fresh directory. Numeric output comparison uses 10⁻⁹ absolute and relative tolerance. The science criteria and numerical comparisons in the score remain as registered.

```sh
python3 forecast.py --out /tmp/T29-pred
python3 score.py --lock-dir /tmp/T29-pred --out /tmp/T29-score
python3 figure.py --lock-dir /tmp/T29-pred --data /tmp/T29-score --out /tmp/T29-score/T29.svg
```

For another experiment to reuse the instrument, [rest_fixture.csv](rest_fixture.csv) contains actual rest plus/minus probabilities at both analyzer phases and the inferred beat δ. The raw complex cross term is C=2 Σ B conj(A); X reports Re C/m and Y reports −Im C/m on the chosen set of sites. Sum raw outcomes over sites **before** dividing by m. An unread orthogonal record of the material label removes the cross-species fringe. Keep the two A/B mode preparations, source-phase choice and analyzer convention explicit. [T28 calibration](T28_calibration.csv) · [Underlying reference-interference counts](T28_bench.csv)

[forecast.py](forecast.py) carries all Fourier modes. [events.py](events.py) uses a separate positive-branch preparation by matrix diagonalization, updates the local rail states and measures the four analyzer probabilities. [shared.py](shared.py) specifies the bank and trajectory correction. [readout.csv](readout.csv) retains every raw and conditional local/global read for all material settings, including the which-material control. [results.csv](results.csv) retains the rate and visibility summaries for each case.
