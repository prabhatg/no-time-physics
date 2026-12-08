# T181 · Stored action from sign reversal of a matter-wave tag

All 48 metered predictions passed across three tag signs, two widths and two boundaries. A model consistent with only the old short phase product passed 11/48. Dropping the carriage winding count passed 24/48.

| Width | Boundary | Tag −1 (rad) | Tag 0 (rad) | Tag +1 (rad) |
|---|---|---|---|---|
| short | insulated | 0.554747 | 0.204308 | -0.146132 |
| short | vented | 0.518356 | 0.193485 | -0.131387 |
| wide | insulated | 4.413897 | 3.004715 | 1.595534 |
| wide | vented | 3.247341 | 2.187771 | 1.128200 |

## Frozen comparisons

| Candidate | Passed | Largest error / criterion | Reading |
|---|---|---|---|
| metered | 48 / 48 | 0.51219 | phase-1 |
| old_product | 11 / 48 | 35.83218 | phase1 |
| osc_only | 24 / 48 | 385.95252 | phase-1 |

Tag reversal on the wide insulated path separated the phases 4.413897 and 1.595534 radians around the untagged value 3.004715. This difference reads the stored-energy action without requiring that uniform acceleration alone measure χ. The equal-halves trajectory construction makes the untagged acceleration contribution recoil-independent for a fixed force history. The old-product model can still change it indirectly because its stored-energy and heat histories differ. The raw table preserves branch actions and the final laser and separation terms. The reported unwrapped phase assumes the correct branch, and the complex-modulus criterion separately tests the directly comparable fringe.

Diffraction of the third material gave χ = 1.059283 ± 0.001075 radians per reference action unit, independent of work-to-gap conversion. The weak-pulse calorimeter stored 0.718827 ± 0.001132 of offered work and measured a heat fraction of 0.279413. Combining the third-material response with B58’s short phase product yields a conditional reference conversion of 0.892734 ± 0.002077. The stated uncertainties are for those pilot coefficients; the fixed acceptance scores use their central values. This cross-material decomposition requires the same χ in the material sectors and de Broglie recoil. [Pilot data](pilot.csv) · [Calibration](calibration.json) · [Original B58 reading](B58-source.json).

[Assumed laws and units](protocol.md) · [Raw instrument records](raw.csv) · [Frozen predictions](predictions.csv) · [All scored differences](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration and code freeze was `14ff25de10a618ecd72b0eba9bdde39f2acf1bc7`. The numerical forecast commit was `aa568124de273ff058b339abee10144ff37a3422`.
