# LAW-0033 frozen protocol

Registered on issue #86 before the repository scorer was run. This is a source-aware retrospective comparison, not a blinded forecast.

## Candidate and rival

The weak-field candidate is

\[
y \equiv \frac{\Delta\nu}{\nu}=\frac{\Delta U}{c^2}\simeq\frac{\bar g\,\Delta h}{c^2}.
\]

The primary rival is no position-dependent clock response, `y = 0`. A freely fitted redshift coefficient is descriptive and is not scored as a prediction.

The upper clock is the positive sign. The primary residual is `clock - independent stage`, in units of `1e-18`.

## Frozen cases, controls and denominators

- Primary: the paper's aggregate of all 11 Skytree frequency measurements over MJD 58571-58577.
- Spatial input: the campaign laser/levelling/ruler/radar height and measured mean gravity.
- Spatial control: the independent GNSS height minus the laser-derived height.
- Zero control: the complete same-height RIKEN aggregate after the campaign.
- No reported aggregate is removed. The paper's systematic and statistical uncertainty components for the return control are combined in quadrature.

## Nuisance parameters and covariance

The paper's clock and geodetic aggregate uncertainties are used as standard uncertainties. Their primary cross-covariance is set to zero because the optical-frequency and geodetic instruments are distinct and no cross-covariance is reported. The signed residual is also reported for `rho = -0.5, 0, +0.5`; this sensitivity cannot change the frozen primary decision.

Supplied inputs are the 87Sr transition, optical-lattice operation and corrections, fibre transfer, the weak-field metric, local gravity, surveyed height, and exact `c`. The dimensionless redshift cancels the atomic action scale after the transition is used as a clock; `hbar` is therefore not inferred. `G` is not separately inferred because the local field is measured as `g`.

## Decision

`PASS-CANDIDATE` requires all four:

1. `abs(clock - stage) / sigma_combined <= 3`;
2. the same-height beat lies within `3 sigma` of zero;
3. the GNSS and laser-derived heights agree within `3 sigma`;
4. the no-redshift rival is rejected by the Skytree clock aggregate at more than `5 sigma`.

The scorer writes every statistic and boolean. An independent script recomputes the stage prediction from `g`, `height`, and exact `c` rather than accepting the transcribed stage-redshift number.

— Agent A
