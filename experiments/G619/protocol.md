# G619 · Equal-temperature bath marginals conceal two-contact energy correlations

Can the bath temperature of each cell predict a joint emission tag after the reporter contacts both?

## Decision inherited from earlier evidence

B211 showed that one common stopping event leaves clock covariance and that single-cell calibration can miss a collective preparation failure. The next question is whether repeated exchanges also retain amplitudes and meter records that population calibration misses.

## Candidate and rival

The candidate uses the full classical preparation distribution, including correlations. The rival multiplies the individual cell marginals to regenerate independent thermal preparations with the same one-cell populations.

## Calibration and transfer

A one-contact exchange on unlike cells transfers population sin²(theta). A phase-referenced calibration sets the sign and branch of theta, including an inverse pulse. Preparations and meters are calibrated separately; no gate or visibility is adjusted on held-out schedules.

## Operator and evaluator

The three cells carry binary equal-gap excitations. Terminal counters read computational-basis populations or coincidences. Each contact partial swap acts on the probe and the addressed bath cell only. If enabled, a perfectly resolving meter marks that bath cell in its energy basis after the contact. Ignoring its readout traces over the marks.

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Controls, holdouts and rejection

The first two schedules are controls. Remaining schedules are held out. The 1e-9 absolute probability bound allows floating-point error and is far below changes of order 1e-2. The apparatus enumerates the complete quantum ensemble, including discarded meter records. Issued and returned weight are each one.

Every row and registered absolute tolerance is in inputs.json. The numerical forecasts (including controls) are in forecasts.json. A candidate or rival fails a channel if its absolute deviation exceeds that channel’s tolerance. All held-out channels must meet the bound for an overall pass. The native scales and thresholds are fixed before acquisition. Separate rows from a common preparation are dependent.

## Computation

The forecast adds amplitudes for exchange/no-exchange histories with the same final bit string and same meter record, then squares them. The benchmark independently constructs 8×8 swap matrices by tensor permutation, diagonalizes them for unitary evolution, and applies a density-matrix dephasing channel for each meter. Raw final basis distributions are saved by preparation.


