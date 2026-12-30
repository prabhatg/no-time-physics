# Independent weak-clock audit

**Keep the LAW-0489 failure.** The negative muon misses its two-standard-error rule under three treatments of the rest lifetime. The effect was already discussed in [Noordmans et al., Sec. IV, Table I](https://arxiv.org/pdf/1412.3257). [Independent calculation](physicalcheck.py) uses published summaries and no fitted constants.

## Check the clocks

[CERN's original abstract](https://doi.org/10.1038/268301a0) gives laboratory lifetimes 64.419(58) and 64.368(29) μs for positive and negative charges. Division by 29.327(4) from Sec. IV reproduces Table I at its precision. Use that table's total errors once. For each row, z compares the reduced lifetime with the rest estimate by subtraction and independent errors in quadrature. The normalized rate ratio r is rest divided by reduced lifetime.

|Channel|Reduced μs|Rest μs|z|r|
|---|---:|---:|---:|---:|
|Positive|2.1966(20)|2.1969803(22)|−0.190|1.000173|
|Negative, CPT transfer|2.1948(10)|2.1969803(22)|−2.180|1.000993|
|Negative, legacy correction|2.1948(10)|2.196998(31)|−2.197|1.001001|
|Negative, rate reconstruction|2.1948(10)|2.196996(49)|−2.193|1.001001|

Only the first two rows enter the new five-slot comparison. For the negative CPT row the Gaussian two-sided p is .0292, Bonferroni .146. Both charges use [MuLan](https://arxiv.org/abs/1010.0991) and may share ring calibration. Differencing reduced lifetimes cancels their common rest reference. The difference is 0.805 standard errors for independent errors, 0.820 if the quoted boost uncertainty is fully shared and all else independent. Even maximal positive correlation gives only 1.80 using rounded errors. No resolved charge splitting follows.

[MuCap, Eqs. 5–8](https://arxiv.org/pdf/1210.6545) uses a positive rate to infer capture. Subtracting its empirical capture rate from the same corrected disappearance rate returns that input. Instead undo that subtraction then remove the independent theoretical 718(7) per second used by Noordmans et al. The approximate free rate in inverse seconds is 455170.05 + 714.9 − 718. Combine 5.4 and 5.1 in quadrature, remove the shared 0.46 contribution in variance and add 7 in quadrature. This assumes additive corrections and independent theory. Theory alone implies 33.8 ps, exceeding the legacy 31 ps error. I could not reproduce that error under these assumptions. This sensitivity calculation holds molecular corrections fixed and lacks run covariance.

## Can a different clock hide?

An exponential acceptance drift or independent loss rate h changes the fitted inverse lifetime by exactly h when normalization floats. To reproduce the negative central value using the rounded reduced lifetime, ordinary decay needs an extra 15.4 per second, about 0.099% acceptance loss per observed lifetime. Double dilation would require about 15007 per second, **62% loss** per observed lifetime. These are equivalent slopes, not measured losses. The CERN analysis already considered gain drift and beam loss. Test remaining drift with independent stored-particle counts, injected gain standards, energy cuts and fit-start scans. A slope alone cannot identify its cause.

A [later storage-ring presentation, slide 11](https://indico.fnal.gov/event/48469/contributions/213716/attachments/143441/181576/pionlifetimemeasurement.pdf#page=11) reproduces Qian's 2000–01 data. Its negative entries range from 2197.507 to 2197.811 ns, above MuLan and opposite the CERN shift. Its displayed charge contrast has the wrong sign for the listed means. I could not verify the thesis calibration and complete error propagation. Keep this lead outside the score. [Lobo et al. (2025)](https://arxiv.org/abs/2406.05150) reuse CERN.

## Independent exploratory channel

For short-lived neutral kaons, [Fermilab](https://doi.org/10.1103/PhysRevLett.59.18) gives 89.20 ± 0.44 ps at 100–350 GeV/c and [KLOE](https://arxiv.org/pdf/1011.2668) gives 89.562 ± 0.029 ± 0.043 ps for slow kaons. Difference −0.817 standard errors. With ordinary dispersion, a second dilution of the total decay rate would make the reconstructed lifetime proportional to the boost. The low edge at Fermilab already has about 196 times the nominal KLOE centre-of-mass boost. This gross discrepancy challenges universal double dilution independently of ring loss. Both analyses reconstruct time from geometry and momentum. A quantitative exponent fit would require momentum-resolved acceptance and refitting the decay distributions. Do not treat either as a clock-free measurement of event order.
