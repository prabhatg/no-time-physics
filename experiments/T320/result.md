# T320 · A signed tilt reveals the hidden third clock component

Signed x slopes were 0.32830 ± 0.01681 and 1.12884 ± 0.01679 per radian (1 SE); finite-angle x at +0.45 rad was 0.173427 and 0.474620 for the two equal-record histories.

The 18 witnessed x means met 0.01 separately (largest error 0.0015121). At both signed endpoints the 3.5 SE intervals exclude zero with opposite signs. The count-only reader cannot distinguish the witnesses; its x minimax error is at least 0.15059657 even with a furthest-mark reading. Each witnessed issued launch produced a detected terminal result with probability 0.01911644494668 × 0.94 = 0.017969458250. The exact finite-angle expectations above distinguish the common rotor (+0, +0).

| Word | Frozen slope / rad | Estimated slope / rad | 3.5 SE half-width / rad | Inside bound |
|---|---|---|---|---|
| 0000000010100 | 0.328194624 | 0.32829895 | 0.058833 | True |
| 0001010000000 | 1.1302125585 | 1.12884141 | 0.058759 | True |

The 3.5 SE widths are separately below the registered 0.12 slope ceiling. slopes.csv lists all three central differences. The analytic derivative and the Monte Carlo estimates quantify different sources of error. The complete terminal means are sampled on identical preparations with independently funded audit tagging.

## Issued and conditional readings

The mean and signal columns refer to x at +0.45 rad. A blank outcome in paths.csv.gz indicates a miss or an unfunded read. Coverage in the last two probability columns requires a paid count whose whole compatible interval meets the 0.01 individual target on the endpoint described in the protocol.

| Case | Motion miss | Exhausted at return | Funded | Detector losses / issued | 0.01 coverage / funded | Delivered guarantee / issued | Mean / funded | Signal / issued |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.1395463 | 0.0000000 | 0.8604537 | 0.0516272 | 0.8615381 | 0.6968348 | 0.3295068 | 0.2665138 |
| 1 | 0.2184334 | 0.0000000 | 0.7815666 | 0.0468940 | 0.8815597 | 0.6476578 | 0.1611536 | 0.1183951 |
| 2 | 0.3375265 | 0.0693510 | 0.5931226 | 0.0355874 | 1.0000000 | 0.5575352 | 0.1018413 | 0.0567801 |

## Scope

held-out path expectations from independent analyzer calibration. This comparison used synthetic material and analyzer dynamics. The simulator supplied event order, finite guide adjacency, marker scale, update angles, quantum readout law, classical constitutive coefficients for the spatial probes and the separate energy-token budgets. It did not infer a universal proper time or an absolute distance scale.
