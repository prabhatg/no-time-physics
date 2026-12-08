# G116 · Two source-paid packets interacting with a finite mirror

Finite-mass recoil, local and boundary stamps, directional energy and memory delays. These are simulated apparatus measurements. Start with result.md for the quantitative outcome and supplied laws. protocol.md is the prescoring design. The numerical acceptance table contains 397 passing rows.

## Files and reproduction

- Calibration and input data are in T52_emissions.csv, G113_wire.csv and G101_calibration.csv and inputs.json.
- predict.py generates forecast.csv. The separate measure.py produces stamps.csv, branch_yields.csv, filter_bins.csv and polarization.csv, observations.csv, checks.csv and figure.svg. A value of one in the passed column denotes a satisfied registered comparison or control.
- locks.json identifies the original prescoring Git commit and its frozen-file hashes. forecast.bundle contains that commit and all its objects.
- formal/README.md describes the exact supplemental identities and their reach. environment.txt records the tested runtime.

Run `bash replay.sh` in this directory. It restores and checks the original forecast Git tree, regenerates the simulated measurements, compares predictions and output files, and runs Z3. With Lean 4.19.0 in PATH it also performs the kernel replay. The SVG, case identifiers, column layout, and counts are compared directly. Numerical CSV fields may differ by at most 5×10⁻¹² absolute or 2×10⁻¹² relative in the cross-platform replay. The scientific thresholds for comparing predictions and measurements are in the protocol and checks.csv.
