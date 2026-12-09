# G622 · A finite receiving cell leaves a measurable erasure excess

When does a single energy-conserving exchange saturate the entropy-loss estimate of reset heat?

## Decision inherited from earlier evidence

T556 failed on all monitored holdouts when the model left out the bath record. G619 measured a joint tag twice as large as the independent-bath prediction. This block asks what it costs to reset a physical register and whether its correlations are accessible to the reset device.

## Candidate and rival

The candidate predicts beta Q from the excitation passed to the independently calibrated bath. The rival assumes equality to the system entropy decrease. The excess equals the final mutual information plus the bath relative entropy from its initial Gibbs state.

## Calibration and transfer

The independent bath population fixes beta times the energy gap as log((1−q)/q). An isolated exchange calibrates sin²(theta), and the entrance population is read separately.

## Operator and evaluator

Independent basis counters weigh both cells before and after an energy-preserving contact. The bath thermometer fixes the initial Gibbs probability. The raw joint populations, mutual information and bath relative entropy are available for the exact ensemble.

Two equal-gap qubits, product initial state, Gibbs bath, unitary exchange angle and dimensionless thermal-energy scale are supplied. A cycle reusing this correlated two-cell state would require a separate calculation.

## Controls, holdouts and rejection

Exact ensemble calibration and zero-angle/equilibrium controls. Failure threshold 1e-9 in dimensionless beta Q, retained both signs and all basis outcomes.

Every row and registered absolute tolerance is in inputs.json. The numerical forecasts (including controls) are in forecasts.json. A candidate or rival fails a channel if its absolute deviation exceeds that channel’s tolerance. All held-out channels must meet the bound for an overall pass. The native scales and thresholds are fixed before acquisition. Separate rows from a common preparation are dependent.

## Computation

The candidate uses a closed-form excitation transfer. The apparatus evolves the four-dimensional joint state, partially traces it, and reconstructs heat and entropy from the marginals and eigenvalues. A separate numerical balance compares beta Q to entropy loss plus mutual information and reservoir relative entropy. Benchmark: Reeb & Wolf, New Journal of Physics 16, 103011 (2014), https://doi.org/10.1088/1367-2630/16/10/103011.


