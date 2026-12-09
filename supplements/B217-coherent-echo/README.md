# What the joint port and recoil table can distinguish

A classical sampler can copy the full distribution of one paired readout. Let p, r and h denote the port, recoil and coincident fractions. Assign the four records (00,10,01,11) weights (1−p−r+h,p−h,r−h,h). This construction copies even the covariance h−pr whenever all four weights are nonnegative. Independent detector loss and misclassification can be applied to both models. Repeating this one-setting measurement with greater precision therefore cannot distinguish coherent contact amplitudes from all stochastic record generators. A process with an unrestricted memory can similarly sample a prescribed family of sequential conditional distributions.

Keeping the original probe coherent through a **second contact on the same arm** gives a more specific rival a different forecast. With the intermediate recoil record erased coherently, the two π contacts compose to the identity. Writing a distinguishable recoil mark between contacts and leaving it in the apparatus reduces the interference. At J=1 with perpendicular axes and a common bisector input, the orthogonal pointer gives negative-port fraction 0.06508738 and final recoil 0.01446386. Without a distinguishing mark both are zero. At independently calibrated real overlap 0.4 the forecasts are 0.03905243 and 0.00867832. A device that always makes the first recoil irreversible keeps the orthogonal-pointer values in all three settings. These are prospective probabilities. Nondestructive, spin-selective coupling and sufficient coherent return through the second contact would be experimental requirements.

[Protocol and falsifier](protocol.md) · [Numeric forecasts](forecasts.csv) · [Independent circuit check](matrix-check.csv)

## Scope of verification

The full spin-space diagonalization and path–pointer amplitudes reproduce both marginals and coincidence for 18 designs. The one-contact four-cell reconstruction is also checked as an integer-count identity by Lean 4.14.0 (`JointRecord.table_unique`). A second elementary Lean identity checks the scaled integer ratio. Z3 4.13.3 proves the two conditional polynomial consequences for the echo ratio and zero residual at unit overlap from the stated marginal laws. Neither solver proves the underlying contact law. The matrix check takes that law, the independent marked pointer, phase coherence and the coupling order as physical inputs.

Run `sh replay.sh` with NumPy, libz3 and Lean 4.14.0 on PATH. The formal and design checks are unnumbered. The archive's scoped Git history places their protocol and forecasts before the check outputs.

The distinction between a retained intermediate record and an averaged record also arises in quantum reference-frame dynamics. The relation between which-way marking and contrast has been tested in atom interferometry. Those publications do not measure the specific double-contact probabilities here. [Ahmadi, Jennings and Rudolph (2010)](https://doi.org/10.1103/PhysRevA.82.032320) · [Dürr, Nonn and Rempe (1998)](https://doi.org/10.1103/PhysRevLett.81.5705)

The post-freeze design review specifies the two-sector contact calibration, a phase-sensitive calibration of the controlled marker, and the reference-arm phase needed to interpret a real experiment. It includes a derivation for complex pointer overlap. [Calibration addendum](calibration-addendum.md)
