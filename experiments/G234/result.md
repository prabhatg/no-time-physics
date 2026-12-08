# G234 · A finite resonant receiver can release heat

With matched action response, all fourteen drive, heat, probability and residual-energy comparisons passed in each material world. On the shared light fixture the receiver gained energy. The shared heavy receiver, initially excited with probability 0.72, gave energy back to the driven oscillators.

| Fixture | World | Drive work | Absorb probability | Emit probability | Receiver heat | Material gain |
|---|---|---|---|---|---|---|
| light | shared | 1.878761 | 0.107827 | 0.064029 | 0.035521 | 1.843240 |
| light | material_shift | 1.878761 | 0.133403 | 0.064511 | 0.049886 | 1.828875 |
| heavy | shared | 0.446178 | 0.030555 | 0.574935 | -0.477353 | 0.923532 |
| heavy | material_shift | 0.446178 | 0.037897 | 0.579157 | -0.423766 | 0.869944 |

## Frozen numerical comparisons

| Device world | Forecast | Within criterion | Largest error / threshold | Reading |
|---|---|---|---|---|
| material_shift | material_shift | 14 / 14 | 0.01618 | calorimeter_heat |
| material_shift | saturated | 6 / 14 | 17.42660 | residual_material |
| material_shift | shared | 6 / 14 | 5.37677 | residual_material |
| shared | material_shift | 6 / 14 | 5.34256 | calorimeter_heat |
| shared | saturated | 5 / 14 | 14.50653 | emission |
| shared | shared | 14 / 14 | 0.01802 | residual_material |

The heavy shared system received drive work 0.446178 energy units. The calorimeter supplied an additional 0.477353, giving a final material-energy increase of 0.923532. A detector that always exchanged a full quantum whenever it could passed five of fourteen comparisons in the shared world and six in the shifted one. The finite-capacity receiver and the specified coupling time enter separately from the number of available oscillator excitations. A complete physical ledger for preparing the initial states, dephasing and resetting the readout is outside the measured stroke.

The reference slope was 0.9456583 ± 0.0019799 radians per 10⁻³⁴ J s of independently metered action. The reference phase and common mechanical action-scale contributions to its standard uncertainty were 0.0013813 and 0.0014185. The assumed work-to-internal-energy conversion and the shared duration and force standards limit what this synthetic transfer says about a universal action scale. The pulse scheduling and quantum evolution were supplied. [Meter records](reference.csv) · [Calibration and uncertainty](calibration.json).

[Physical assumptions and registered tests](protocol.md) · [Raw instrument readings](raw.csv) · [Numerical forecasts](predictions.csv) · [All scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The protocol/code freeze was `21367e7af72c325ff7c01fc974359be489a1b217` and the numerical forecast commit was `1528e2c05c54dc29f6690a4f812248e1ca622c39`.
