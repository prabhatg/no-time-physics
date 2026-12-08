# T65 · Resolving a fractional tick on a finite hand

At a half tick on a nine-level hand, the chosen nearest tick occurred with probability 0.409425. The adjacent nearest tick was equally likely. The linear interpolation model assigned 0.5 to each and missed the probability spread over the other ticks.

## Comparison

Read the nearest face mark after a fractional delay. At a half tick select the upper mark. Test two sizes including the wrap point. The Fourier amplitude is a finite geometric sum. Its squared modulus gives the selected-bin probability even when adjacent bins are equally likely.

A classical pointer splits only between its two neighboring ticks by linear interpolation. The maximum absolute forecast error across 10 registered cases was 8.33e-16 chosen tick probability. The largest rival error was 0.0905748 in case 10, with observed 0.409425 and rival 0.5.

## Interpretation

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
