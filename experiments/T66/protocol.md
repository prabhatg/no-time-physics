# T66 · Can a finite clock erase which-return information?

Two return amplitudes differ by the state of a D-level clock and have opposite paths signs. Compare discarding its reading with conditioning on its zero-energy outcome.

## Preparation, units and supplied structure

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

## Frozen comparison

The unselected dark-port fraction is (1−Re〈0|t〉)/2. Projection onto the energy-zero component erases the delay mark; record its acceptance probability separately.

A permanent orthogonal path mark predicts one half after every selection.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in conditional dark-port probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.1 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in dial.py.

[Quantum clock models and finite accuracy](https://arxiv.org/abs/1607.04591)
