# Independent checks on numerical forecasts and instrument readings

All twenty public experiment ZIPs contain an experiment-specific Git history. In each history the numerical forecast already existed in a commit without the held observation table. Comparing those earlier forecast bytes with the released forecasts checks that the tables stayed frozen. The final data bytes also agree with the corresponding file at the history tip. This tests internal version ordering. It supplies no independent external timestamp. [Forecast commits](forecasts.txt) · [Verifier](frozen_forecasts.py)

An independent instrument audit checks four aspects of the recorded data.

- Every layer of all five B44 experiments balances live carrier probability against the two exits and two absorption channels, using the original launch denominator.
- For all 180 G201 state rows, bath multiplicities give the stationary probabilities and uniform spring tension gives the two rod marks. The largest endpoint discrepancy was 1.78×10⁻¹⁵. They reproduce the 24 case-level equilibrium and compliance readings.
- For a uniform-density relativistic fluid G203's analytic radial proper length follows from the difference of arcsines divided by √(2M/R). The optical integral uses the analytic interior lapse. Both compactnesses and both depths reproduced all eight quantized rod and return-radar readings.
- For T140 the same analytic lapse and pressure reproduce all sixteen uniform-source spring and doublet readings, including the pressure-sensitive material.

These checks do not require the experiment simulators. The independent calculations use the published apparatus constants, corrections and quantization rules. The full primary archive replays also check the fields, control cases and instruments outside the scope of these comparisons. [Calculations](instruments.py) · [Output](instruments.txt)

Run `bash replay.sh` in this directory of the released repository. It requires Git, Python 3, NumPy and SciPy. It clones all twenty archived histories to temporary directories and compares the two audit summaries with the bundled records.
