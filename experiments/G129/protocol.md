# G129 · Optimal discrimination between two return times

Discriminate equal-prior delays 0 and d. Compare a coherent binary measurement with reading the tick face.

## Preparation, units and supplied structure

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

## Frozen comparison

Use the trace distance of the two pure pointer states. Check it independently by diagonalizing the difference of the two density matrices.

The face decision labels tick zero as the zero-delay pulse and all other ticks as delayed.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in success probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.03 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in dial.py.

[Quantum clock models and finite accuracy](https://arxiv.org/abs/1607.04591)
