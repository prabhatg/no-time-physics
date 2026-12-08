# T65 · Resolving a fractional tick on a finite hand

Read the nearest face mark after a fractional delay. At a half tick select the upper mark. Test two sizes including the wrap point.

## Preparation, units and supplied structure

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

## Frozen comparison

The Fourier amplitude is a finite geometric sum. Its squared modulus gives the selected-bin probability even when adjacent bins are equally likely.

A classical pointer splits only between its two neighboring ticks by linear interpolation.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in chosen tick probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.03 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in dial.py.

[Quantum clock models and finite accuracy](https://arxiv.org/abs/1607.04591)
