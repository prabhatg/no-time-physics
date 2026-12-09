# T402 · Active compensation of a recoil-dependent clock phase

With the source shear switched on, the measured phase-cycled flavor contrast fell from 0.732549 to 0.203529. An actuator that used the recoil reading of each returned pair restored 0.732549. The rival that used the ensemble-average recoil predicted 0.195887. Reversing the feedback sign reduced the reading to 0.004347. Meter noise of 0.85 recoil widths limited the compensated reading to 0.290463. These are distinct hardware interventions on a simulated recoiling source.

The candidate reached a maximum absolute error of 0.000159 and missed 0/8 cases at 0.01. The rival missed 6/8, with its largest signed error −0.536662 in matched-feedback cases. The independent wavefunction integral agreed with the formula to 8.9 × 10⁻¹⁶. Changing the recoil and noise quadratures changed the result by at most 3.3 × 10⁻¹⁰. The primary issued 65,536 simulated shots across eight settings and two analyzer phases. Of these, 62,576 returned, 1,760 missed return and 1,200 exhausted the record. All returns produced a positive or negative readout.

The same calibrated slope and pointer width apply to all cases. Matched feedback uses the branch-correlated continuous recoil record, a supplied linear phase imprint, a coherent phase actuator, and a rotated flavor detector. All phases are prescribed in radians. A contrast residual exceeding 0.01 with the calibrated feedback gain and measured noise distribution would overturn this transfer. Generating that phase through local propagation between independently prepared source and detector remains open.

[Signed residuals](scores.csv) · [Frozen forecasts](forecasts.json) · [Whole-cohort counts](trial-ledger.csv) · [Protocol and assumptions](protocol.md)

![Registered active feedback and open-loop forecasts compared with eight detector readings](figure.svg)

## Initial comparison and cohort dependence

The [initial conditional-clock comparison](initial/result.md) replayed from the unchanged original scores and registered inputs in `initial/`. Its numerator equals G464's joint-positive count and its denominator equals G463's accepted-recoil count on all eight settings. In case 4 it read 1,727/2,503, or 0.689972. The ratio documents selection bias using the same cohort. It contributes no statistically independent observation of those counts. The active comparison above issues additional simulated shots and varies the physical phase actuator.

Pre-score Git commit for the active intervention: `0aa6389ab1fa114929ed708b39e77484c547b1df`.
