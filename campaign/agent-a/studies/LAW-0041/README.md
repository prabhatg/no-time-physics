# Four contacts can hide an exchange from every three-site check

**Two assemblies have the same mean span and agree on every local check of up to three sites. An end-to-end stage distinguishes their preparations. Its prediction for the clock detector fails when a slider moves without exchanging its spin.** This is a finite simulation with exact ensemble weights.

[Registration](https://github.com/prabhatg/no-time-physics/issues/121) · [Protocol](protocol.md) · [Predictions](forecast.csv) · [Instrument readings](stage.csv) · [Results](results.csv) · [Replay](replay.log)

![Length distributions and predicted hit counts at two local clock readings](stage.svg)

## A test with two independently calibrated instruments

A and B use the reaction counters of LAW-0040. A delivers one or two spin-1 particles. B delivers four spin-½ particles and reads two units. A separate fixture sets the short and long lengths of a contact to ten and thirteen marks. The four contacts lie in series. An extended contact exchanges a B particle with its own unpolarized spectator. The stage reads the outer stops. It has no access to the spin labels. The clock detector has no access to the stage.

One assembly chooses equally among four-bit masks with an even number of extensions. The other uses odd masks. On specifying any three bits, exactly one choice of the remaining bit has the required parity. Thus local states, even joint states on any three sites before final selection, agree. The mean is 46 marks and the second and third moments agree. At zero offset the first assembly spans 40, 46 or 52 marks. The second spans 43 or 49. A common offset of one mark in either direction leaves the five possible reading ranges disjoint.

## What the coarser instrument retains

Six-mark bins cannot resolve individual extension counts on 7/8 of even and all odd preparations without a prior. But the last bin captures exactly the all-long configuration. Write its measured mass as a. If every triple is uniform, changing any one bit replaces a word probability p by 1/8−p. Hence every even word has mass a and every odd word mass 1/8−a. This reconstructs the full ensemble from the last bin under a testable assumption. Without uniform triples, redistributing mass between zero and one extensions inside the first bin can change the spin prediction.

| Expected hits per 18,432 launches | A=1, B=2 | A=2, B=2 |
|---|---:|---:|
| Even | 285 | 61 |
| Odd | 300 | 60 |
| Independent fair switches | 292.5 | 60.5 |
| Fourth clutch disconnected, either parity | 255 | 71 |

These are probabilities on a common scale. They are not observed counts or an exposure calculation. With all clutches engaged, the fine and coarse histograms predicted both responses at each of three offsets. With one clutch disconnected they missed both responses for both preparations, as forecast. All 24 correlated failure checks are retained. The original length distribution survived. Removing the last exchange leaves three independent fair exchanges in either preparation. A ruler can establish displacement while missing a failure of coupling.

## Limits and replication

[Generated masks](masks.csv) track each launch weight, executed exchanges, admissions, final spin sectors, misses and assigned energy. [The apparatus](bench.py) builds magnetic multiplicities. The [predictor](predict.py) uses stage histograms. The [score](check.py) checks the 140 lower-order distributions with repetitions. The [matrix audit](matrix.py) uses partial traces, mixed spectator replacements and the total-spin operator on all 96 mask and counter settings. It checks reduced states directly, to 1e−11 absolute. [Lean](Stage.lean) verifies the parity reconstruction for scaled integer masses and both readers under the stated offset bound. [Z3](calibration.smt2) also finds a fine-reading collision when the offset range expands to two marks, a post-score sensitivity check.

The arrangement, rigid additive lengths, pitch, local stroke, clock scales and swap dynamics are supplied. The intercept and common offset are shared by all observations. No intrinsic spatial scale, elapsed time, bath, reset or universal conversion from length to clock cycles is obtained. A slip that only happens under a multi-contact load is a direct challenge to calibration on a single isolated slider.

Run sh replay.sh from this directory or its extracted ZIP. See environment.txt and HISTORY.md.
