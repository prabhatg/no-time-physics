# G97 · A signed interference signal survives a change of link phases

One positive-flux specimen fixed the conversion factor at **0.800000 radians per unit-charge flux**. Reversing one unit of flux changed the signed-analyzer bright-port probability from **0.858678 to 0.141322**. Redistributing the link phases by a position-dependent phase convention left every closed-loop reading unchanged. A calculation treating just the first arm as a physical phase reference changed a claimed probability by as much as **0.841112** under that same relabeling. [Measured port probabilities and individual arm amplitudes](observations.csv)

| Physical flux in the cells | Bright probability, cosine analyzer | Bright probability, sine analyzer |
|---|---:|---:|
| 0 | 1.000000 | 0.500000 |
| +1 | 0.848353 | 0.858678 |
| −1 | 0.848353 | 0.141322 |
| +0.75 and +0.75 | 0.681179 | 0.966020 |
| +1 and −1 | 1.000000 | 0.500000 |

The splitter and inverse recombiner use the complex amplitude convention calibrated on T28's H material. A charged amplitude multiplies by exp(iκa) at each oriented edge. Both arms end at the same port, so changing the local phase reference at any vertex telescopes to the same endpoint factor on both open arms. It cancels from their relative phase. The quadrature analyzer recovers the sign that the cosine analyzer discards. Opposite fluxes on adjacent cells cancel exactly in this outer loop: the single outer readout cannot resolve their individual distribution. [Inherited splitter](T28_calibration.csv) · [Single-specimen fit](material_calibration.csv) · [Figure](figure.svg)

The closed-loop forecast was frozen before scoring; a separate calculation passed each arm's complex amplitude along the actual local edges and recombined with the measured splitter. The flux-sign-insensitive competitor fit the positive calibration and missed the reversed sine-analyzer probability by 0.717356. All 66 checks passed. This tests gauge covariance of a *prescribed static background* and a specified compact charge transport law. Link phases, external flux and analyzer mode references are provided. κ contains the conversion from charge times flux to phase in radians, normally involving ℏ. Neither the flux scale nor ℏ is derived. [Frozen protocol](protocol.md) · [Scores](checks.csv)
