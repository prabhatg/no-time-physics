# Independent protocols for reversible backreaction and mixed delays

Reconstruction of two pre-score protocols after workspace disconnection. The JavaScript verifier is a post-score replacement. Run node ward-check.js and compare its output with ward-check.log. It uses exact scaled integers for the classical chain, floating arithmetic for the quantum and clock examples, and conservative hand bounds for the previous interval calibration.

## Backreaction

Test diagonal (1,2), mixing g=1/2 or 0 and two free launch phases y₁=±1/2 at x₀=x₁=y₀=0. Match all 65 slices exactly between retarded and joint dynamics. Require exact reversal and energy conservation with interaction. Expect failure on deleting interaction and opposite x₂ despite the same initial energy. Compare variation of a single-history term to the retarded force when a later x is changed. For quantum copies choose ℏ=1, uncoupled x ground state, mean y occupation 0 or 1. Measure variance at slice two and adjacent commutator loss. Require canonical propagation and reversal within 1e−11 through 64 steps. All are synthetic.

## Mixed delays and thermometry

Use positive differences of multiples of π and π√2. Freeze the LAW-0345 four-anchor calibration and its soft and hard rivals. Demand relative error below 1% in X for soft and Y for hard. Expect displacement failure through 10⁵ time units for both and forever for hard at additive error 1e−6. Give the soft test one delay near π/(2w) and 1e−6 timing precision. Give the hard test an independent acceleration meter and the first Pell difference π(√2−1)^j ≤ 2e−14 with timing tolerance 1e−17. Record the resource difference. The original protocol requested a 320-bit reconstruction of the earlier calibration. The workspace went offline before this could be verified. Instead reuse explicit bounds from the prior archived Arb enclosure and show the finite guarantees conservatively without a new interval solve.

For the conformal thermometer freeze preparation L=1,256, gaps .25,.5,1 in H units and durations 64,256,1024,4096. Predict exact large-duration temperature at fixed positive gap and 1% accuracy by the last duration. Inputs are supplied proper time, geometry and initial state prescription. No per-order observations.
