# G130 · Two-ended ranging with one unknown mirror wait

A reflector sits at site x in a 12-link chain. Both ends run identical D-tick clocks. The wait w is common, unknown and integer. Which x values survive both readings?

## Preparation, units and supplied structure

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

## Frozen comparison

Subtracting the two rounded-free cyclic records gives 4x modulo D after the known chain offset. Enumerate admissible positions and waits independently.

Two independent end readings always identify a unique site.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in number of compatible sites against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 1 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in dial.py.

[Quantum clock models and finite accuracy](https://arxiv.org/abs/1607.04591)
