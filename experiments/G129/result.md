# G129 · Optimal discrimination between two return times

On a nine-level hand, equal-prior delays zero and one quarter tick could be distinguished with optimal success 0.716431. Measuring the tick face gave 0.593685. These are single-copy probabilities for known hypotheses under ideal measurements.

## Comparison

Discriminate equal-prior delays 0 and d. Compare a coherent binary measurement with reading the tick face. Use the trace distance of the two pure pointer states. Check it independently by diagonalizing the difference of the two density matrices.

The face decision labels tick zero as the zero-delay pulse and all other ticks as delayed. The maximum absolute forecast error across 10 registered cases was 2.22e-16 success probability. The largest rival error was 0.122746 in case 7, with observed 0.716431 and rival 0.593685.

## Interpretation

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
