# Replay G98

Run `bash replay.sh`. It validates the input and pre-score forecast hashes in [locks.json](locks.json), regenerates the calibration, modal predictions, local fields, diagnostics and figure in a fresh directory, compares every CSV field and checks every pass flag. The numerical replay requires Python, NumPy and Matplotlib. To replay both optional formal checks use `python formal/check.py` and `lean formal/Gauss.lean` with Z3 and Lean installed.

[Design](protocol.md) · [Pre-score electric-edge readout](edge_readout.md) · [Measurements and conclusions](result.md) · [Dependencies](environment.txt)

```sh
python predict.py --out /tmp/G98-forecast
python run.py --reference /tmp/G98-forecast --out /tmp/G98-score
```

The [spectral solution](predict.py) and [local curl evolution](run.py) implement the two independent predictions. Six positions include the source and unsourced sites. Every three-component observation is in normalized units; Φ=h²B. Bipartite dynamics or quantum motion from other experiments are not used here. No hidden random seed or external data download is required. G92_standards.csv is an unchanged copy of G92's reference standards, SHA-256 `536fa876a9095ca92fea4f7856a175b2de2e20dcfeaf1523d6ab93e207fec1dc`; it enters only the separately labeled axis conversion.
