# T84 supplement · Do localized incident packets restore a common reading?

At the held contact (k=1.08, η=0.4), a finite wave packet of width 24 lattice sites left 12.63025% of launches in the reflected port and 87.36975% in the transmitted port. Clock A passed the 0.01 absolute complex-fringe error test. Clock B and the single-excitation exchange fringe failed. Using a broader momentum distribution or replacing the finite-band zero-gap calibration with its monochromatic value preserved all three verdicts. A weaker contact-rate contrast allowed all three readings to pass.

| Preparation | Position width σ | Clock A error | Clock B error | Exchange error |
|---|---:|---:|---:|---:|
| Held, η=0.4 | 8 | 0.003802 | 0.034935 | 0.017060 |
| Held, η=0.4 | 24 | 0.003792 | 0.034990 | 0.017081 |
| Weak, η=0.03 | 8 | 0.000024 | 0.000241 | 0.000116 |
| Weak, η=0.03 | 24 | 0.000024 | 0.000241 | 0.000116 |
| No rate contrast, η=0 | 8 and 24 | 0 | 0 | 0 |

Each row compares a returned-clock coherence to a unit phasor inferred from an infinitesimal-gap contact probe of the same width. For the held narrow-momentum packet its exposure was 0.159162 in inverse-energy units, with ℏ=1. The two clock gaps are 0.2 and 0.65. The exchange fringe uses their difference, 0.45. A and B average over the other clock on every returned launch. Exchange selects the returned single-excitation states. All-launch and state-specific yields for **both** output ports, their full reduced density matrices and signed fringe quadratures are in [observations.csv](observations.csv). The table above selects the late laboratory readout 220. [Scored thresholds](checks.csv)

## What finite bandwidth changed

The maximum deviation from a single-momentum prediction over two port probabilities and six complex fringes fell from 0.0007500 to 0.0000825 as the position width increased from 8 to 24. Both widths failed the same two held clock tests. Integrating the stationary **amplitudes at equal incoming momenta into the density matrix**, with the appropriate flux factor for the inelastic channel, reproduced direct lattice propagation. Across all three preparations, both widths and both readout times, the largest discrepancy over probabilities, density matrix entries and fringes was 7.4×10⁻¹⁵ or smaller. The no-rate-contrast control reproduced all three unit fringes.

The largest launch-normalization error was 8.3×10⁻¹⁵, the residual mass in the interaction-region guard was below 1.4×10⁻¹⁸, and the outer-edge strip held below 1.1×10⁻³² of the mass at readout. These checks use a chain of 1,761 relative-coordinate sites with open ends. The maximum hopping speed times the 220-unit propagation time also leaves the prepared packet well inside the chain endpoints.

This result explains which monochromatic conclusion survives a spatially localized launch. The zero-gap susceptibility predicts the weaker-contact readings, but one excess interval cannot describe all three held fringes at the registered tolerance. The simulated observer integrates an entire outgoing half-chain at an externally selected laboratory time and corrects the free phases with a synchronized home reference. A finite detector that records a local clock-to-clock reunion, its timing window, and back-reaction on the reference remain open. The relative-coordinate lattice and time-independent Schrödinger generator supply distance and laboratory time.
