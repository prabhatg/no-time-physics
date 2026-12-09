# G415 · Energy-selective detection and signed flavor quadrature

Can identical incoming line populations predict the measured quadrature when accepted packets have different spectra?

For d=.57 use efficiencies .94 for the higher frequency packet and .41 for the lower. The candidate normalizes by .675 funded readings per issued preparation. The competitor uses the correct incident spectrum and correct total efficiency but overlooks its correlation with energy. Both give the same zero-exposure calibration and same total detection. Measure signed y on detected runs, and report signal per launch.

## Two-packet preparation and readout

Prepare two equal, mutually incoherent momentum packets carrying identical coherent +x initial two-level states. The masses' phase splitting is ω₀±d, with ω₀=1.05 in rad per exposure and E/E₀=ω₀/(ω₀±d). A packet retains its inverse-energy label through every interface. Supply the layer Hamiltonian [xσₓ+(z+ω₀±d)σ_z]/2, its duration and any explicitly driven transverse π pulse. Radians and quadrature axes are fixed by an external phase reference, 2π rad per cycle. The simulator uses conventional evolution, ℏ=1, a synchronized controller and known exposures. This provides a two-flavor analogue. In particular its π flip does not describe an established neutrino beam control.

The instrument has access to the prepared energy distribution, pulse schedule and final ensemble analyzer, and can include the supplied line efficiencies when stated. It has no access to individual internal phases. Forecasts rotate real Bloch vectors; the hidden evaluator exponentiates complex 2×2 Hamiltonians and traces final density matrices. Require agreement of independent propagation and exact subdivision within 1e−9. With no spread, fixed and re-sampled packets give the same readings. [study.py](study.py) and [beam.py](beam.py) specify each schedule, preparation and readout. Score absolute conditional reading errors at 0.01 for each case. Keep the measured expectation per issued launch accounting for detector loss. Each scheduled trajectory completes, there are no recorder failures. This experiment evaluates simulated ensemble expectations with no sampling noise.

## Selection after the preceding public replay

T350 new-material gave 0.44611657 nats per issued launch; the registered competitor gave 0.30448428 (absolute difference 0.141632). Registered checks passed. T351 new-material gave 1 dimensionless per issued launch; the registered competitor gave 0.95023202 (absolute difference 0.049768). Registered checks passed. T352 new-material gave -0.65621761 lever impulse units per issued launch; the registered competitor gave -0.15310242 (absolute difference 0.503115). Registered checks passed. G413 new-material gave 4.6399762 length units per issued launch; the registered competitor gave 4.25 (absolute difference 0.389976). Registered checks passed. G414 new-material gave 1.3130783 nats per issued launch; the registered competitor gave 0.77377505 (absolute difference 0.539303). Registered checks passed.

T341 measured a largest calibrated-competitor error 0.49688201 in its published observable. The gauge-clock sensitivity to an unread meter selects an asymmetric two-interval echo with a retained energy label and separately tagged detection. See [selection record](selection.json) for the verified predecessor commit.
