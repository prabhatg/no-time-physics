# LAW-0119 • What a common interaction can predict

**Unification is the primary goal.** A quantum source can use one local interaction for scattering, decay, matter drift and a clock phase. Does observing some of those effects force the others? **No, even with exact data, unless the allowed interactions or interventions are restricted.** This is a theoretical result with synthetic checks. There are no new laboratory measurements.

[Model](model.md) · [Frozen tests](protocol.md) · [Proofs and equations](derivation.md) · [Adversarial extension](extension.md) · [Pulse reconstruction](intervention.md) · [Relativity and gravity](completion.md) · [Review and reproducibility](review.md) · [Next question](next.md)

## The hardest obstruction

[LAW-0118](../LAW-0118/README.md) left a release law free. Here the same Hamiltonian generates the virtual probe response and the real outgoing branches. At the matched hopping ratio a hidden unitary exchanges the relative directions, preserving all visible records at every total momentum. Any compatible controller has identical outcome distributions, including a controller with a clock. The two interactions give opposite daughter drift.

For a fixed, calibrated interaction we derived a link between three quantities. Changing the daughter hopping at P=π/2 gives a real self-energy shift of +.0282353, a difference of −.12 in the third central moment measured by complex survival, and a predicted rest-center directional imbalance of **−144/145**. The last value is conditional on conversion from a visible incoming mode. Its opposite comes from a rival. The large imbalance does not predict an individual event.

| What is independently known | What the mathematics allows |
|---|---|
| Prescribed chiral vertex family, two complex center readings, calibrated bands and gap | Three linked coefficients a²=.16, b²=.09, sab=.12. Predict the probability law and clock response. |
| Only the same three creation sites, arbitrary complex amplitudes | Two readings fail. Four specified center readings suffice for the rest imbalance. |
| Arbitrary finite interaction range with no common upper bound | A rival fits every sampled visible spectrum yet reverses the polarized rest current. Adding finitely many nonzero momenta cannot generally settle the sign. |
| Stable vertex and two complete spectral measures | Harmonic n is resolved at fixed momentum when sin(n(φ₂−φ₁)) is nonzero. |
| A switchable vertex, oriented propagation and coherent readout | A two-pulse measurement separates the sign at rest. With known intensity degree N, a phase scan over 2N+1 orientations reconstructs the intensity from exact probabilities. The vertex phase stays free. |

![Predicted click probability after losses for the two sectors](direction.svg)

At the imposed phase π/2 the opposing click probabilities per attempt are **19.86% and 40.05%** after losses. Both give 28.54% at zero phase. Resetting to an equal sector mixture or losing the phase reference removes the distinction. The sequential decision needs 30.34 or 27.59 contacts on average, at the cost of more wrong decisions than the 128-contact fixed rule. [Exact decision probabilities](pilot.csv)

## What transferred

* **Calibration and held-out readings.** Only two complex transmissions calibrate the restricted vertex. All 70 remaining rows include detuning, momentum, changed hopping or a material shift. The analytic transfer and a direct shell integration agree within 10⁻⁹. The same generator underlies every row. Their residuals test algebra and numerics, with no independent statistical weight. Uncertainty in the bare gap, visible amplitude or phase contaminates many predictions together. [Elastic data](elastic.csv) · [Rivals](rivals.csv) · [Three-site recovery](sites.csv)
* **Release from the bare excited state.** At rest with zero material shift and plus polarization the visible escape probability is .355597. Hidden right and left probabilities are .013348 and .623214. The two bound states retain .007841 together. The hidden contribution to daughter velocity is +.596480 lattice sites per model time unit and changes sign in the other sector. These integrated values differ from single-energy conversion. [Release](escape.csv)
* **Material and detector.** With conserved support splitting Δ_s, the prepared plus weight is 1/(1+exp(−Δ_s/T)) in k_B=1 units. Ratios 0 and log 3 give zero and +.298240 mean drift at rest. The shift .35 changes the bare gap without retuning the coupling. Complex amplitudes average before taking contrast for a phase-referenced ensemble. Registration uses .9 preparation, .8 visible and .7 hidden efficiencies. In the unshifted rest case .342936 of attempts yield no click, including failed preparation, trapping and missed registration. No thermal field or collisional equilibration was derived. [Support](support.csv) · [Clock](clock.csv)
* **Gravity.** In a separately postulated relativistic branch model, detector recoil reverses the directional contrast in the late weak-field signal at oblique angles. A conserved tidal modification still changes the finite-frequency response. The model has no microscopic derivation of the force of gravity. [Details](completion.md)

## Theory ledger

| Area | Shared result or gap | Supplied law or scale | Discriminating measurement |
|---|---|---|---|
| Mechanics, waves and condensed matter | One vertex fixes conditional escape and daughter drift within the family | 1D band, lattice spacing, momentum conservation | Measure signed daughter displacement and both output directions |
| Quantum foundations and information | A unitary equivalence defeats all compatible records | Unitary evolution, Born probabilities, one excitation | Phase-cycled return and hidden interference |
| Optics, electromagnetic, atomic and molecular physics | Elastic phase and Ramsey derivative linked in an effective model | Transition gaps, visible channel, phase per action ℏ, no Maxwell derivation | Calibrate a second species and reverse the phase reference |
| Statistical mechanics, thermodynamics and materials | Handed mixture suppresses drift, incomplete decay survives | Conserved support, efficiencies, reset bath | Simultaneous heat, rotor state and missed-event records |
| Special relativity and fields | Conditional photon, daughter and receiver close four-momentum | Independent masses, preferred axis and c | Three-body calorimetric and momentum closure |
| Gravitation and general relativity | Oblique contrast reverses, finite-frequency coupling free | Linear Einstein equation, G_N, retarded boundary | Compare pre- and post-absorption tensor response and a tidal probe |
| Nuclear and particle physics, strong and weak forces | No gauge or nuclear dynamics. Multiple channels can conceal partial widths | No color, spinor or weak vertex derived | Joint angular and branching measurements with tagged daughter |
| Fluids and plasma | No hydrodynamic or collective screening calculation | Single excitation, collisionless bands | Compare collective dispersion and directional energy current |
| Astrophysics and cosmology | No population or expansion prediction | Isolated weak-field asymptotics | Independent distance and source orientation for a memory signal |

The model builds on [moving-emitter waveguide QED](https://arxiv.org/abs/2003.09221) and the [Friedrichs–Lee self-energy framework](https://arxiv.org/abs/2109.02939). The proposed test concerns identifiability and intervention. No claim of literature priority or evidence for a universal theory follows.

**Secondary question about time.** Record order suffices to update the odds, yet the dynamics assume Hamiltonian time, calibrated free propagation, pulse areas in radians, and ℏ. The entropy cost of reset is distinct from causal order. The lattice spacing and the detector separation L are supplied separately. No autonomous origin of duration or distance follows. The sharpest next test is whether a finite quantum reference can supply the sign without hiding it in the controls and without unaccounted work or recoil.
