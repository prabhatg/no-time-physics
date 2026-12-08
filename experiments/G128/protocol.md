# G128 · What two cyclic clocks can resolve about distance

Send an echo across L links at one link per tick. Two independently sized cyclic hands read the round trip. What is the shortest compatible nonnegative route?

## Preparation, units and supplied structure

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

## Frozen comparison

With face sizes a and b the ambiguity period in span is lcm(a,b)/gcd(2,lcm(a,b)). Compare a direct search of the measured ticks.

An unwrapped range meter always reports L.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in smallest compatible span in links against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 2 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in dial.py.

[Quantum clock models and finite accuracy](https://arxiv.org/abs/1607.04591)
