# LAW-0024 reconstruction

With Python 3, NumPy, SciPy and Matplotlib installed, run `python replay.py` from this folder. It verifies the pre-acquisition commitment, regenerates each issued calibration and held event, and compares the counts, forecast, scores and figure byte for byte. The event generator itself uses only Python's standard library. Reproducing floating-point render and forecast bytes uses the archived library versions in environment.txt and render-environment.txt.

To inspect the raw issued data, decompress calibrate-issued.tsv.gz or held-issued.tsv.gz. Each line contains a cohort key, a tab, and one outcome character per issued trial. apparatus.py documents the codes, with a question mark for a missed return. To restore the scoped Git record use `git clone history.bundle recovered`. Check archive contents with `sha256sum -c SHA256SUMS`.
