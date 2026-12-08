# G130 · Two-ended ranging with one unknown mirror wait

With eight-tick hands, a reflector at site two and a three-tick common wait left seven compatible positions among sites 0–12. With 13-tick hands the same setup uniquely identified site two. Subtracting the end records removes the shared wait but leaves a modular constraint.

## Comparison

A reflector sits at site x in a 12-link chain. Both ends run identical D-tick clocks. The wait w is common, unknown and integer. Which x values survive both readings? Subtracting the two rounded-free cyclic records gives 4x modulo D after the known chain offset. Enumerate admissible positions and waits independently.

Two independent end readings always identify a unique site. The maximum absolute forecast error across 18 registered cases was 0 number of compatible sites. The largest rival error was 6 in case 1, with observed 7 and rival 1.

## Interpretation

A finite D-level quantum hand has equally spaced energies 2πn/D in units with ħ=1, n from 0 to D−1. It begins in an equal coherent superposition. A tick measurement projects it onto the discrete Fourier basis. A prescribed delay t advances the hand by exp(−2πint/D). Propagation, clock spectra, common tick units, coherent preparation, readout and any mirror wait are inputs. The readout has a finite Hilbert space even when delays are fractional. Probabilities are exact ensemble predictions, with no sampling noise.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
