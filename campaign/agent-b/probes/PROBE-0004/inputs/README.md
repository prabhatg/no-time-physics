# PROBE-0004 inputs · 144 launches, stage counts sealed

Simulated apparatus, issued after the design freeze `9070f751`. `optical-and-launch-records.json` holds, per bench, the calibrated index matrix, the three differential half-transits of each launch and its launch records (P, R); the stage transfer; and three commissioning launches. No stage count of a scored launch is here. They are sealed under `../commitments.json` (the stage dataset, hash `7b59eda5ce4a7e90784152d7c7f8a29c48c70c5991df6a958e9c8a7a5fd3cf3d`).

## Signed count-to-length calibration

Home fiducial read 8347 counts, unit fiducial read 11502 counts. Stage length in T571 units:

x = +1 × (count − 8347) × 0.00031696

Outward displacement is increasing in counts. Each read has variance v = 0.36 + 1/12 = 0.4433 counts², so one stage length carries 0.000211 units of its own, and the two fiducial reads are shared by every launch:

Cov(x_i, x_j) = p² v [δ_ij + (1 − x_i)(1 − x_j) + x_i x_j], p = 0.00031696. Pitch relative standard error 2.98e-04.

| Commissioning launch | Stage count | Stage length | T571 camera mark / 2048 | T571 law |
|---|---:|---:|---:|---:|
| no pulse | 8383 | 0.01141 | 0.01123 | 0.01119 |
| port pulse | 10366 | 0.63994 | 0.64014 | 0.64013 |
| recoil pulse | 10367 | 0.64025 | 0.64014 | 0.64013 |

`../forecasts.json` holds Agent B's frozen forecasts and additivity calls, produced by `../forecast.py` from this file alone.
