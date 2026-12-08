# G122 · Packet spreading at equal centroid velocity

At the same central speed 0.6 and bandwidth 0.08, the ballistic variance coefficients were 0.029525 and 0.002041 sites²/layer² for angles 0.25 and 0.65. Equal central speed left a factor of about 14.5 between the spreading rates.

## What was tested

Tune two coins to the same central velocity v. Read the ballistic variance coefficient from second differences of spatial variance at layers 0, 16 and 32. Prepare two spectral widths w. The coefficient is Var[v_g(k)] over the prepared pure band. Equal central velocity does not determine spreading. Rigid translation preserves variance and predicts zero.

The separate forecast and simulated instrument agreed on 12 of 12 frozen cases within 1e-07 sites²/layer². The maximum absolute error was 2.56e-11. The largest rival discrepancy was 0.077713 on case 2, where the instrument read 0.077713 and the competing rule gave 0. These are deterministic model comparisons. Packet preparation, position measurement, periodic boundary and an ordered layer count are supplied.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
