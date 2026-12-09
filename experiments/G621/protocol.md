# G621 · Rare work returns test the exponential work identity

Do the measured work fluctuations obey equilibrium normalization after a degenerate-to-degenerate reset cycle?

## Decision inherited from earlier evidence

T556 failed on all monitored holdouts when the model left out the bath record. G619 measured a joint tag twice as large as the independent-bath prediction. This block asks what it costs to reset a physical register and whether its correlations are accessible to the reset device.

## Candidate and rival

Start in the Gibbs ensemble at zero gap and use thermal contacts obeying detailed balance. For a cyclic Hamiltonian the exponential work average is one. The rival replaces stochastic work by its mean before exponentiating. The two coincide for a work-free cycle.

## Calibration and transfer

A bath thermometer fixes kBT, and occupied/empty control pairs set each gap from independent energy readings. Single-contact relaxation calibrates the partial-swap probability. For side information, known label pairs calibrate the probability of a wrong tag before the held-out reset. These are exact synthetic calibrations.

## Operator and evaluator

The excitation latch reads terminal error. A work meter integrates occupation times each instantaneous change of gap, and an independent bath counter sums signed energy quanta exchanged at fixed gap. The endpoints are degenerate. Every trial returns, including reset errors. Fixed schedules are available to the evaluator.

A classical bit has tunable energy gap g in kBT units. Each contact supplies a fresh Gibbs ancilla with excitation 1/(1+exp(g)). Bath temperature, work control, gap calibration, swap probability and ordering are supplied. A real reset would also pay for the controller and for recycling any side-memory register. Seconds per contact are unmeasured.

## Controls, holdouts and rejection

First two rows are controls, remaining rows are held out. There are 100,000 simulated issues per row. Absolute thresholds are 0.012 for terminal probabilities, 0.025 kBT for mean work, and 0.05 for the exponential work statistic. These resolve the designated intervention while allowing finite-ensemble noise.

Every row and registered absolute tolerance is in inputs.json. The numerical forecasts (including controls) are in forecasts.json. A candidate or rival fails a channel if its absolute deviation exceeds that channel’s tolerance. All held-out channels must meet the bound for an overall pass. The native scales and thresholds are fixed before acquisition. Separate rows from a common preparation are dependent.

## Computation

The forecast propagates ensemble occupation analytically. The apparatus samples a bit and independent bath collisions and accumulates work and heat along each trajectory. The complete signed work histogram and all contact transition counts are recorded. The fluctuation test starts at Gibbs equilibrium and closes the Hamiltonian cycle (Jarzynski, PRL 78, 2690, https://doi.org/10.1103/PhysRevLett.78.2690).


