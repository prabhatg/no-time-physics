# T19 · Two calibrated exchange cells predict a single-pass sequence

Two isolated calibrations, one per material, predicted the terminal internal state on **all 20 held-out contact words**. The event calculation received the order of A and B encounters and used no elapsed-time input. Reversing a two-cell route changed B from **+0.454438 on AB** to **+0.568047 on BA**. Both routes transferred exactly the same total population to the probes. The six controls and 20 held-out cases passed all 162 numerical and discrimination checks. [Frozen protocol](T19_protocol.md) · [Exact predictions](predictions.csv) · [Checks](checks.csv)

| Word, in encounter order | A phase | B phase | A population | B population |
|---|---:|---:|---:|---:|
| AB | +0.886154 | +0.454438 | 0.360000 | 0.094675 |
| BA | +0.817988 | +0.568047 | 0.306746 | 0.147929 |
| AAB | +0.496246 | +0.055669 | 0.921600 | 0.011598 |
| ABA | +0.426036 | +0.142012 | 0.852071 | 0.094675 |
| BAABBA | −0.791101 | −0.549375 | 0.428055 | 0.206431 |
| AABBAB | −0.819939 | −0.020953 | 0.785520 | 0.000513 |

All readings are dimensionless ensemble quantities. A signed phase is the phase-sensitive quadrature Q_j=−2 Im rho[j,S]; a population is the excitation probability p_j. Every word starts with one excitation in S. Each cell interacts with the indicated persistent mode, and a repeated letter applies the same calibrated operation again.

## What an ordered event contributes

The isolated A specimen gave (cos θ_A, sin θ_A)=(4/5,3/5); the B specimen gave (12/13,5/13). A coherent preparation with the uncoupled spectator made both signs observable relative to that spectator. A second preparation verified the reverse rotation column including its minus sign. A spectator-only preparation stayed fixed, and each source-only preparation transferred excitation to its designated probe. This calibration fixes the contact transformation in the supplied three-mode model, including the phase convention between visits. Its principal angles are 0.643501 and 0.394791 radians.

Write the ket as (s,−ia,−ib), with real amplitudes s,a,b. At a j encounter the predictor replaces (s,j) with (c_j s−d_j j, d_j s+c_j j). This preserves the amplitude already in the unused mode. When A comes first, it takes population from the initial source; B then acts on the remaining source amplitude. When A is revisited, it can transfer amplitude back. The two transformations therefore need not commute. The forecast applies these locally calibrated updates in chronological order. Its 26 complete predictions, including 234 complex matrix entries, were saved in local lock revision 4fa00ba before the timed scorer ran. [Calibration records](calibration.csv) · [Full predicted matrices](predicted_density.csv) · [Lock](lock.sha256)

## How much information counts lose

For AB and BA the surviving source amplitude is c_A c_B. A reader with one encounter of each material predicts total probe population 1−(c_A c_B)²=1921/4225 exactly, while the B readings differ by 96/845. Even an optimally chosen common B forecast for that count class must miss at least 48/845, or 0.056805, on one route.

The largest obstruction in the frozen word bank comes from three A and three B encounters. BAABBA gave B=−0.549375 and AABBAB gave B=−0.020953. Any counts-only predictor assigns both routes the same number. For a coordinate ranging from L to H, the triangle inequality forces worst-case error at least (H−L)/2, and the midpoint attains it. Choosing the midpoint separately for each phase and count class attains the joint worst-coordinate bound. Across the tested words the exact optimum is **3985300752/15083778125 = 0.264211**. This is a lower bound on any wider bank containing these words and an attained optimum for this finite bank. The ordinary comparator also gives permutations with identical counts the same total elapsed time within a fixed schedule, so adding that one timing value cannot resolve these pairs. [Exact count classes and witnesses](count_oracle.csv) · [Six permutations of AABB](T19.svg) · [Independent integer-rational verifier](verify_exact.py)

## Timed comparator and physical scope

A separate implementation places the carrier on a chain with a terminal exit. At each occupied position a timed Hermitian pulse exchanges the source with the designated probe. A second pulse coherently transfers the carrier to the next position without changing its internal state. The external controller supplies which bond to activate next and turns off earlier bonds. A repeated preparation with changed local rates and inversely changed durations produces the same pulse areas. For AB the total evaluator times were 4.501635 and 2.319406 in units of the inverse reference hopping rate; the terminal matrices agreed to numerical precision.

Across the tested bank, the maximum discrepancy between an exact forecast and a raw terminal matrix entry was 6.67×10⁻¹⁶ or smaller. The largest distance of the terminal mass from unity was 2.23×10⁻¹⁶ or smaller. No arrival selection or density renormalization was needed. A fresh replay reproduced every output byte for byte, and a separately assembled exact matrix product verified the ordered predictions and the minimax bounds. [Conventional propagation](timed_readings.csv) · [Raw comparator matrices](timed_density.csv) · [Replay](README.md)

The directed, scheduled chain supplies the encounter word. It changes the apparatus from the earlier reflecting graph with its finite receiver. The action per encounter in units of ℏ, the coherent transfer law, reference preparations, analyzer orientation, persistent modes and ideal switching are inputs. A time-independent readout computation succeeds for the scheduled apparatus; conventional time-dependent quantum dynamics gives the same predictions. The test identifies a sufficient ordered record for these outputs. It does not derive the word, the action scale, or a shared elapsed interval for independent clocks.
