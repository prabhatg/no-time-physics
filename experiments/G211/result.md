# G211 · Independent nonlinear force and work on a loaded rod

Under a 0.7 end load, the finite-strain trimer model predicted extension, support work and tangent compliance on both preparations and in both worlds. It failed all four absolute zero-load and loaded marks in the quartet world. The Hookean extrapolation passed two of twenty comparisons.

| Preparation | World | Unloaded | Loaded | Extension | Support work | Tangent compliance |
|---|---|---|---|---|---|---|
| full_bridge | triple | 9.625045 | 14.626017 | 5.000972 | 1.600951 | 5.447642 |
| full_bridge | quartet | 9.974012 | 14.974984 | 5.000972 | 1.600951 | 5.447642 |
| empty_split | triple | 9.689128 | 14.673424 | 4.984296 | 1.593737 | 5.416756 |
| empty_split | quartet | 10.113678 | 15.097973 | 4.984296 | 1.593737 | 5.416756 |

## Frozen numerical forecasts

| Model | Passed | Worst absolute error | Preparation and reading |
|---|---|---|---|
| Hookean extrapolation | 2 / 20 | 3.333244 | empty_split · tangent_compliance |
| Through trimer | 16 / 20 | 0.423749 | empty_split · rod_loaded |
| Through quartet | 20 / 20 | 0.002363 | empty_split · rod_zero |

The nonlinear held apparatus solved the force-balance equations for all eight free bead coordinates, integrated the local quartic potential to obtain the stored work, and independently differentiated the endpoint load using the stiffness matrix. The quartet calibration restored all twenty predictions. In the split preparation it moved the unloaded mark by 0.424550 while leaving the loaded extension at 4.984296 and support work at 1.593737. Absolute location and response to load tested different material coefficients. The force unit, one-dimensional embedding, anchored mark and reversible loading protocol were supplied.

The common labelled census measured address alignment 0.7985077 ± 0.0015669 and the conditional breakup acceptance 0.5963440 ± 0.0019165 (one binomial standard error each). The held targets are finite synthetic ensemble means. They were computed by explicit address and orientation enumeration. The 0.01 acceptance threshold uses the registered absolute units. The scores share calibration and instrument histories.

[Assumptions and comparator definitions](protocol.md) · [Raw instrument records](raw.csv) · [Numerical forecasts](predictions.csv) · [All comparisons](scores.csv) · [Figure](figure.svg).

The scoped protocol/code commit was `6f4d925395e31d725f292fa8d0a77fd9fa86e5bd` and the numerical forecast commit was `997d0ad60410aa86308d65baec991f501e530c0a`. [Deterministic replay instructions](README.md).
