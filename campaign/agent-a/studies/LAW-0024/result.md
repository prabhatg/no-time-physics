# LAW-0024 · Wall-return timing and held spin filters

**Executed simulation with independent position and timing surveys.** The spin-insensitive timer assigned fraction 0.44235 ± 0.00366 of the opaque population to route I. The sealed generator later revealed 0.437813. The ordered-flight model predicted signed spin X -0.0362 and +0.8418 per issued particle at the fundamental and second harmonic. The independent simulated spin instrument gave -0.0396 and +0.8458. [Score and all coordinates](score.json) · [Public forecast](https://github.com/prabhatg/no-time-physics/commit/d934444874304c4f1a3262ed95c02ad3d78be80f)

| Model | Joint M-filter Q | 99% region (2 coordinates) | Whole-apparatus Q | 99% region (51 coordinates) |
|---|---:|---|---:|---|
| Ordered ballistic histories | 0.733 | inside | 54.766 | inside |
| Gaussian with pooled phase variance | 931.363 | outside | 2791.030 | outside |
| Gaussian conditional on each route | 1072.645 | outside | 2922.660 | outside |

The frozen cutoffs were 9.210 and 77.386. All channels retain misses in their issued denominator. The externally surveyed endpoints had identical nominal position, 2.95089148 m. The ruler recorded all-issued in-gate fractions 0.9285, 0.9214, 0.9226 for I, II and M, respectively. Its registered matched-span control **passed**. The I–II signed spin difference at the fundamental was +0.2729 (pooled z=27.58, cutoff 2.576). An endpoint-only predictor with a free common contrast fails that test.

| Route | Recurrent X₁ | Measured X₁ | Gaussian X₁ | Recurrent X₂ | Measured X₂ | Gaussian X₂ |
|---|---:|---:|---:|---:|---:|---:|
| I | +0.1252 | +0.1175 | +0.2796 | +0.8771 | +0.8731 | +0.8771 |
| II | -0.1643 | -0.1554 | +0.1237 | +0.8138 | +0.8214 | +0.8151 |
| M | -0.0362 | -0.0396 | +0.1775 | +0.8418 | +0.8458 | +0.8420 |

The pooled Gaussian rows use the exact route or mixture phase variance. The route-conditioned Gaussian predicts +0.1927 and +0.8426 for M. A weak separation at the second harmonic is expected. The Gaussian second-harmonic marginal residuals in target standard errors were -0.79, +1.15, +0.70 for I, II and M. The zero-field X controls were +0.8853, +0.8815, +0.8770 and the largest absolute signed Y across nine cells was 0.0176. Out of 360,000 spin, 30,000 held floor and 30,000 held ruler shots, the respective missed totals were 7,095, 878 and 866. The independent 20,000-shot mechanical commissioning run had 607 misses and 928 detected outside both gates. Each destructive channel sampled different particles. [All issued counts](measurement.json) · [Commissioning](calibrate.json)

![Two calibrated spin filters with observed counts and rival predictions](figure.svg)

## Mechanism and limits

Two eight-flight schedules share every duration as a multiset, their initial and terminal velocity, complete span, total flight time and time-averaged spatial occupancy. The order changes the phase accumulated against the rotating field. The externally timed fourth return identified the mixture weight among the two supplied schedules before spin measurements. The rival with the same phase variance loses the higher phase moments needed to predict signed interference at the fundamental. The second harmonic primarily checks transfer of the shared field and ballistic calibration.

The local wall impulses redistribute directed kinetic energy without changing the ideal floor speed. The seven-contact ledger records signed momentum and work per unit neutron mass; finite wall recoil, loss energy, drive work and record reset are unmeasured. A third schedule with long flights at contacts 2,3,7 can preserve the fourth-return time and total span of route II and still change its fundamental spin. An independent third return or a sequence of timed gates offers the next falsifier. [Wall ledger](wall-ledger.json) · [Protocol](protocol.md)

The apparatus supplies the flight rule, g, reference period, ideal axial field, gyromagnetic ratio, spin analyzer, clock and spatial ruler. The result tests transfer from a measured mixture to two filters of one simulated spin species. It introduces no independent second clock, emergent length or inferred ℏ, c or Newton's G. A real implementation requires wall-transfer calibration and validated field geometry. [Independent apparatus](apparatus.md) · [Full replay](replay.py)
