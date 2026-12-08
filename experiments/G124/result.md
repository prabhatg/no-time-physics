# G124 · When an endpoint intensity ratio measures extent

A three-cell sample with hopping ratio 0.75 and a six-cell sample with ratio √0.75 had the same far/near intensity ratio of 0.177979. The nominal ruler assigned three cells to both. The adjacent occupied-site intensity ratios, 0.5625 and 0.75, distinguished them.

## What was tested

Measure far/near intensity of the odd-chain zero mode across M unit cells, then repeat with a changed material. Infer M only under a common hopping-ratio calibration r0=0.75. The raw intensity ratio is r^(2M); the nominal inferred extent is log(ratio)/(2 log r0). Tune a 6-cell sample to match a 3-cell reading. Assuming the material was unchanged predicts M for every sample.

The separate forecast and simulated instrument agreed on 5 of 5 frozen cases within 1e-09 inferred cells. The maximum absolute error was 2.66e-15. The largest rival discrepancy was 3.91567 on case 4, where the instrument read 5.08433 and the competing rule gave 9. These are deterministic model comparisons. Hopping ratios, lattice cells and endpoint identification are supplied. A local neighbor measurement can independently calibrate r.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
