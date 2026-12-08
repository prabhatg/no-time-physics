# Replay G95

Run `bash replay.sh` from this directory. The replay checks the original protocol and pre-score forecast commits and their files, reconstructs the nonzero-source A calibration, forecasts both clock and radar receipts and reruns all evaluator cases. It compares every CSV exactly and regenerates the figure. [Reference environment](environment.txt)

```sh
python calibrate.py --out /tmp/G95-pred
python forecast.py --calibration /tmp/G95-pred --out /tmp/G95-pred
python run.py --reference /tmp/G95-pred --out /tmp/G95-observations
```

The last command reads the calibration observation and frozen predictions from the same reference directory.

- [Design](G95_protocol.md) and [result](G95_result.md) state the two competing couplings, calibration, field source, scope and passive-medium counterexample.
- [Instrument and difference-equation evaluator](apparatus.py) and [Green-function forecasts](forecast.py) perform independent field and event calculations. The forecast never reads the hidden coupling.
- [Measured clocks/echoes](local_receipts.csv), [per-nonce ledger](nonce_ledger.csv), and [source/support/field accounting](source_ledger.csv) support the result.
- [Actual G92 standards](G92_standards.csv) have SHA-256 `536fa876a9095ca92fea4f7856a175b2de2e20dcfeaf1523d6ab93e207fec1dc`. The physical comparison transfers G92's stationary A/B baseline standards. It uses neither T28 rail phases nor T29 moving Ramsey beats.
- [Original protocol and forecast commits](G95_lock_objects.json) preserves protocol commit 58bbc8ac5afcceb5f438881b03b79c584c567a39 and prediction commit 2ca324ee83b1b231b56ea92250a5188cf1ad4b66. Run `python lock_objects.py verify --manifest G95_lock_objects.json --files . --recover /tmp/G95-freeze.git` to materialize a fresh bare repository.
