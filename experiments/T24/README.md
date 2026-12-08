# Replay T24

[Protocol](T24_protocol.md) · [Report](T24_result.md) · [Reference environment](environment.txt)

From this experiment directory run:

```sh
bash replay.sh
```

The replay verifies the pre-score protocol and forecast checksums, creates a fresh calibration and scores full finite-site systems. It reconstructs the exact rational transmission table independently, compares every measured and forecast entry with the frozen CSVs at 1e−10 numerical tolerance, and regenerates the figure. To check only the exact scattering witness, run `python exact.py --out /tmp/T24-exact.csv` and compare with [exact.csv](exact.csv).

[fixtures.json](fixtures.json) contains the two synthetic specimen designs and network spacings. [weak.csv](weak.csv) is complete raw material tomography in each outgoing port. Incident/output indices 0 and 1 denote left and right leads. Input b0, b1, b2 means a material basis state; xjk and yjk are respectively its equal-amplitude real and positive-imaginary superpositions at j and k. On independent preparations the [phase-reference instrument](interferometer.csv) uses the [standards](standards.csv). The predictor reconstructs [isolated blocks](calibrated_cells.csv) from those two calibration tables, then saves [all external multiport forecasts](forecast.csv). [lock.sha256](lock.sha256) binds all five files before scoring.

The scorer solves the finite-site equations directly and exports [full numerical scattering matrices](direct.csv), [source-launch observables](networks.csv), [gauge controls](gauge.csv), [threshold checks](checks.csv) and [figure](T24.svg). All matrices have external channel order (left S,A,B, right S,A,B); output is the row index and input is the column index. The conditional B analyzer applies the same material-axis phase convention as T19.
