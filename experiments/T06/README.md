# Replay T06

Use Python with NumPy, SciPy and Matplotlib. The tested versions are in environment.txt. From a clean copy of this directory run:

```sh
bash replay.sh
```

The replay checks the frozen protocol and the saved artifact manifest first. It executes both solvers and renders the figure in a temporary directory. It compares each output table to the published one by case and column, including all pass/fail flags. Numerical tolerance is 1e-9 absolute and relative. The figure is regenerated from the scored data. Its binary hash can depend on fonts and Matplotlib. Source and reference tables stay intact.

- T06_protocol.md defines the hypotheses, signed readings, controls and thresholds.
- run.py implements the balance equation and independently assembled conventional propagation. A miss is retained in checks.csv.
- readings.csv gives both populations and signed phases by geometry. density.csv contains absolute complex matrices in the order source, A, B before conditioning.
- windows.csv gives the conventional detector gate comparison. checks.csv gives the individual tolerances.
- T06_result.md interprets the readings and sets out the remaining physical assumptions.
