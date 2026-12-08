# G217 · Independent short source strength, local curvature, support and energy

The third geometry’s 64 paired force/rod records gave a mean change in finite supported-frame acceleration gradient of −0.03415869 c²/R₀² with standard error 0.0001875. The converted proper energy per work quantum was 0.005711260 c⁴R₀/G with prespecified 95% interval [0.005649780, 0.005772740]. Zero and twice this fitted strength disagree with the short-meter contrast by +182.18 and −182.06 specified standard errors. The simulator injected 0.005720, which the forecast code never accessed. The complete raw generator also yields nearly exact arm lengths and exact cancellation of common-mode bias in the before/after high-radius force. The interval describes the registered difference-of-gradients estimator and is not the precision limit of the full raw record. [Paired raw forces and rod lengths](meter-raw.csv) · [Machine-readable fit, units and provenance](source-meter.json)

All 30 registered field, calorimeter and support outputs passed for the calibrated closed source. Zero and doubled conversions each passed 12/30, including the exterior and fixed-area nulls. A delayed pulse with identical pre/post source strengths passed 22/30. A receiver that thermalized half its newly formed bond passed 26/30 and failed exactly the four bond/heat readings. Neither timing nor the final split between heat and retained bond energy can be selected by the third-geometry force reading alone.

| Held measurement | Pearl (4 quanta) | Amber (8 quanta) |
| --- | ---: | ---: |
| Proper emitter release | 0.022880 | 0.045760 |
| Positive annular field flux | 0.018996 | 0.036393 |
| Receiver heat | 0.005082 | 0.009687 |
| Receiver bond energy | 0.015245 | 0.029062 |
| Change of outer support pressure at 18% of pulse | −0.000498 | −0.001205 |
| Final change in interior angular sectional curvature | −0.010202 | −0.012906 |

Energy entries use c⁴R₀/G, shell surface pressure uses c⁴/(G R₀), and angular sectional curvature uses R₀⁻². If expressed as an acceleration gradient multiply by c². Actual exterior mass reconstructed from the absorber's local proper uptake changed by at most 2.84×10⁻¹⁴ R₀. The exterior spherical curvature stayed fixed while the selected interior sectional curvature responded. Fixed-area support does zero pressure-area work despite changing stress. The experiment supplies a null-fluid stress tensor, the pulse schedules and how each receiver partitions its local (redshifted) input. It does not determine what stress-energy a microscopic latch creates from the short meter alone.

The two held source layouts, material rates, receiver boundaries and Lorentzian field equations are given in the protocol. The calculator isolates the short meter and uses a frozen numerical forecast. The independent apparatus then runs the held dynamics. All registered closure and zero-release controls passed. The same branch weights enter several reported quantities, so these row counts are not independent statistical confirmations. [Protocol and supplied physics](protocol.md) · [All frozen forecasts](predictions.csv) · [Short-meter uncertainty propagation](sensitivity.csv) · [On and zero instruments](instrument.csv) · [All signed predictions and scores](observations.csv) · [Numerical checks](checks.csv)

![Held model comparisons](figure.svg)
