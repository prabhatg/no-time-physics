# Independent recalculation of the five B137 comparisons

These programs use published measurement summaries and the models described in the surviving B137 handoff. Their inputs and code were assembled after the reported results were known. They let a reader reproduce the signed comparisons and inspect the sensitivity to calibration, covariance and numerical integration. [Clock gradient, supernovae and the S2 orbit](clocks/README.md) · [Acoustic distances](bao/README.md)

From this directory, using Python 3.12 for the recorded numeric text, run

```sh
python3 clocks/check.py | diff -u clocks/scores.csv -
python3 bao/reproduce.py | diff -u bao/results.json -
python3 plot.py | diff -u residuals.svg -
```

The two calculators validate against the precision in the handoff. Other math-library versions can change the last digits of the acoustic integration diagnostics. All scripts use the Python standard library. The optical and astronomical data used here are fitted quantities or published summaries. Observational data acquisition and the original B137 scoring pipeline have separate provenance. [Residual figure](residuals.svg) · [Historical fingerprints and source record](../../docs/B137-publication-recovery.md)
