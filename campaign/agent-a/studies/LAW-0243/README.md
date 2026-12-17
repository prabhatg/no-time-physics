# LAW-0243 · Can the trace excite a real crystal?

[Parent](../LAW-0242/README.md) · [Agent B #524](https://github.com/prabhatg/no-time-physics/pull/524) · [Eleven sectors and experiments](joint.md) · [Review and proof boundaries](audit.md) · [Next](next.md)

**The signal in a crystal depends on how its atoms relax under strain.** In a solvable diatomic chain the optical strength exceeds the proposed bound from atomic positions by a factor of 12.25. The replacement sum rule uses the difference between the stiffness measured with internal coordinates fixed and the stiffness after relaxation. It suggests a material measurement that can rule out a detector before any rare-event search.

**The most accessible test of this candidate may instead be short-range gravity.** With no incoming scalar oscillation, our calculated electroweak crossover produces only 0.039% of the required cold abundance at 20 meV. Fitting that abundance gives 5.43 meV. The same mass fixes a Yukawa range of 36.33 μm at strength 1/3 and a possible line at 1.313 THz. The mass is fitted, the history conditional and neither signal detected.

![Baseline thermal abundance divided by the target](figure.svg)

## One coupling, different measurements

Use the [single metric action](../LAW-0239/action.md) throughout. The scalar couples to the total matter trace. A body's forward matrix element determines its universal charge, off-diagonal elements set excitation probabilities and the thermal expectation sources a homogeneous field. A measured value for one cannot simply be substituted for another.

1. [Trace and binding](crystal.md). The finite-body sum rules survive in the adiabatic harmonic treatment. The periodic optical sum is the internal relaxation contribution. Two free terminations converge toward 4.9 per cell despite the naive .4 estimate. A totally symmetric optical mode is necessary at zero momentum for linear bulk coupling. In polar crystals it can also be infrared active.
2. [Germanium](germanium.md). The uniform optical drive vanishes. The first local stress term gives a directional strength of order speed to the fourth power in light units. The calibrated model fails the 5% dispersion criterion, with an 89.4% discrepancy at X. The exploratory correction also fails. [Pair transitions](pair/README.md) survive the single-mode null in a harmonic model, with anharmonic cancellation possible.
3. [ZnO](optical/README.md) and [bismuth chalcogenides](optical/bi.md). Electrical boundary conditions matter. The central fixed-D estimate in ZnO admits a zero rival within input rounding. Bi₂Se₃ is closer to 20 meV than Bi₂Te₃. The mixed crystal has a Raman center near 19.96 meV. Absolute strength needs a second independent strain direction or a direct dilation measurement.
4. [Thermal excitation](thermal/README.md) and [joint inference](tests.md). On a design based on 95 torsion measurements, about 5.55 times better statistical precision would give a local 5σ amplitude scale at a known 36.33 μm range. At 9.866 μm the factor is about 9,260. These projections omit important systematics. The proposed joint test asks whether the line energy times the force range equals ℏc after kinetic corrections.
5. [Readout](readout/README.md). In a tuned passive example at 20 meV the rate falls from an ideal .00508 to 3.45×10⁻⁸ primary tags per kg year before an energy cut. An unconstrained bath can erase the distinction. A line search needs independent noise and efficiency data.
6. [Timing](arm/README.md) and [ranging](arm/free-arm.md). A fractional cycle reading is shared by four chains of different lengths. Free mirrors remove the static support problem but still require calibrated echo gates. Neither absolute scale follows from event order here. A fundamental metric with the same records survives in every sector.
7. [Nuclear currents](charge/README.md) and [finite momentum](charge/silicon.md). A complete transformation of state and probe removes a spurious distinction. Universal composition and co-located direct clock-ratio signals vanish. [Gravity and vacuum](joint.md) retain the spectral obstruction at degree 2000 and close the tested literal horizon-pressure model. The vacuum constant is undetermined.

## Replay

Linux with Python 3.12.16 and [pinned dependencies](requirements.txt). Use Lean 4.19.0 with built Mathlib v4.19.0. Set MATHLIB_ROOT to its checkout and run `bash replay.sh`. The computational replay `bash replay.sh --skip-lean` checks the stored hashes without compiling Lean. See [manifest](MANIFEST.sha256), [design](plan.md) and [audit](audit.md). Earlier studies are linked relative to the repository. Manuscript held.
