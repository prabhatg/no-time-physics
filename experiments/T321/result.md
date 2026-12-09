# T321 · Clock parity under material-axis reversal

Signed x reversed and y,z were even on every funded path; largest noisy parity residual was 1.852 SE. The identical paid records retained a spin-z split of 0.165428521206.

| Witness | Probability | Count/mark | Incoming occupations | Route | z(+0.45) |
|---|---|---|---|---|---|
| 0000000010100 | 0.019116444946682 | 13.2.1.9/5 | 0110101101111 | 1/2/3/4/5/4/3/2/1/2/3/2/1/0 | -0.19558608015285 |
| 0001010000000 | 0.019116444946682 | 13.2.1.9/5 | 0110111111100 | 1/2/3/4/3/2/3/4/5/4/3/2/1/0 | -0.03015755894732 |

The common rotor gives z=cos(4.55) on both paths. Nine occupied writes plus one terminal read exhaust the ten allocated tokens exactly. The separate diagnostic path tag costs fourteen tokens per witnessed run. The fitted x,y,z channels and finite independent-ensemble parity residuals appear in calibration.csv and analyzer_checks.csv. The symmetry follows from conjugation of the finite rotations by diag(−1,1,1) when axes are in xz and the initial +z state is invariant under reflection.

## Issued and conditional readings

The mean and signal columns refer to x at −0.45 rad (joint guarantee uses all six components). A blank outcome in paths.csv.gz indicates a miss or an unfunded read. Coverage in the last two probability columns requires a paid count whose whole compatible interval meets the 0.01 individual target on the endpoint described in the protocol.

| Case | Motion miss | Exhausted at return | Funded | Detector losses / issued | 0.01 coverage / funded | Delivered guarantee / issued | Mean / funded | Signal / issued |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.1395463 | 0.0000000 | 0.8604537 | 0.0516272 | 0.8615381 | 0.6968348 | -0.3295068 | -0.2665138 |
| 1 | 0.2184334 | 0.0000000 | 0.7815666 | 0.0468940 | 0.8815597 | 0.6476578 | -0.1611536 | -0.1183951 |
| 2 | 0.3375265 | 0.0693510 | 0.5931226 | 0.0355874 | 1.0000000 | 0.5575352 | -0.1018413 | -0.0567801 |

## Scope

symmetry derivation tested on held-out paths and finite-shot controls. This comparison used synthetic material and analyzer dynamics. The simulator supplied event order, finite guide adjacency, marker scale, update angles, quantum readout law, classical constitutive coefficients for the spatial probes and the separate energy-token budgets. It did not infer a universal proper time or an absolute distance scale.
