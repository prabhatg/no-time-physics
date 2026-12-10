# LAW-0029 trap qualification

This pre-acquisition supplement implements the uncertainty and control gates in the frozen design. Run `python3 rehearse.py` beside the frozen `forecast.py` using NumPy. The rehearsal includes a passing synthetic packet and four negative controls. `rehearsal.json` is synthetic and is usable as an input template by extracting its `fixture` object.

## Laboratory handoff

1. Record bounded secular motion and identify all three modes at each of the five planned offsets in A, B and C. Attach the individual 15 record identifiers. Retain failures at their original setting and offset.
2. Survey injection direction using the three noncoplanar optical wavevectors. Measure and record the axial a and q settings and their RF-dependent excursions using secular spectra and RF pick-up. Use the excursions to substantiate the drift bound. Carry the transverse projection uncertainty into the two moment sums and retain the resulting frequency bound.
3. Prepare the A-root anchor, independent a/q estimates, and the covariance in the stated order and native units. The F_C entry in the covariance is a precision estimate from a blinded qualification or pilot, with a documented common-reference covariance. Do not enter the F_C estimate or B/C clock-phase data. Separate stochastic covariance from bounded residual systematics. Record the method and records behind each numerical input.
4. Commit the measured packet and independent record references before unblinding. Run `python3 qualify.py qualification.json`. A second reader must verify the evidence references, covariance basis and bounds against the laboratory record. The program checks their presence and numerical consistency. A passing rehearsal or numerical gate does not establish that the referenced measurements were performed. This step licenses acquisition or unblinding only after the controls are reviewed under the frozen protocol. The later scientific verdict still requires the signed, bracketed roots and complete issued-entry ledger.

Systematic bounds are summed conservatively and the 40 Hz transverse allocation is reported as a target within the 100 Hz total. The model separation must exceed the sum of the two margins, even when each standard uncertainty is below 150 Hz. No lab records have been supplied.
