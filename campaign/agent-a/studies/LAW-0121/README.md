# LAW-0121 • How a reversible thermal lead limits a forecast

**An observer can predict a later sign without a supplied clock reading in this finite model.** It records A on a physical launch, predicts B=A, and waits for a completion or a return that invalidates the forecast. Its success depends on a relative quantum phase and on what the environment retains, including collisions that transfer no energy.

The unification result is a quantitative link between **directional recoil, energy transport, loss of interference and record survival**. Under one common scattering phase, momentum fluctuations on contacts with no energy exchange determine the missing interference coefficient. A second interaction defeats the prediction when that phase can depend on the signal path. The same one-cell energy readings and direction counts can then accompany different forecasts. All results here are mathematical or synthetic.

[Model](model.md) · [Protocol](protocol.md) · [Derivations](theory.md) · [Energy and stress](physics.md) · [Review and replay](review.md) · [Next question](next.md)

## What is new

[LAW-0120](../LAW-0120/README.md) assumed one-way progress. Here a finite store can give energy to a cell or absorb it back. Each local collision is unitary. The observer receives ordered arrivals and ready flags. No clock value, waiting interval, collision count or externally timed pulse enters its prediction. Relative phase, a prepared stream, stable couplings, a sign-blind progress log and a rule for stopping are supplied. The calculation does not derive time, the order of arrivals or the preparation of a fresh thermal environment.

The model predicts two different outcomes from one collision law.

* **Will the record reach the target?** For a store that must advance L times net, the eventual probability of reaching B before returning to zero, conditional on launch, is 1/(1+R+…+R^(L−1)), with R=exp(−βw). A finite supply can run out first. A return revokes the forecast. It need not erase all physical copies.
* **Will the sign be right?** Each advance or reversal leaves a path-dependent imprint in the lead. Every successful path has at least L such exchanges. If the emitted states have overlap χ and the two stations start with visibility V, the absolute sign correlation among completed predictions is at most V|χ|^L. Additional losses arise on contacts with no advance. The same bound can be calibrated from a difference of tagged momentum readings. [Proof](theory.md) · [Recoil calibration](physics.md)

## The main frozen example

One attempt has at most 32 arriving carriers, four required net advances, thermal ratio 1/3, exchange probability .36 on the coupled mode and emitted overlap .6. D=4 and the signal split is balanced. The two interactions differ only by the phase of the occupied mode orthogonal to the coupled mode.

| Per attempted launch unless indicated | Phase 0 | Phase π |
|---|---:|---:|
| No initial advance | 78.400% | 78.400% |
| Forecast revoked on return | 6.931% | 6.931% |
| Still pending at end of supply | .887% | .887% |
| Completed | 13.782% | 13.782% |
| Correct and completed | 7.408% | 6.925% |
| Wrong and completed | 6.374% | 6.857% |
| **Correct among completed** | **53.749%** | **50.244%** |
| Mean energy transferred to lead | 3.43052 | 3.43052 |
| Net energy on each completed path | 24 | 24 |

[Raw example](example.csv) · [Full finite cases](cases.csv.gz) · [Contact histories](paths.csv.gz)

All first-passage probabilities agree for the two interactions. The forecast difference persists because even an occupied cell that leaves the program level unchanged can carry phase information. For activation at a fixed temperature, increasing the coupling drives eventual accuracy in opposite directions in the two models.

![Exchange strength and matched-emission counterexample](transfer.png)

Panel A shows the separately predeclared unlimited-input comparison at overlap .6, conditioned on successful completion. Panel B is a later exploratory counterexample with 32 inputs and identical emitted states. Both vertical scales report accuracy among completed predictions. The panels use different scales.

## The strongest failure

A calibration that measures **both incoming and outgoing directions** can repair the prediction when the phase is common. Across 90 checks the measured second moment on nonmoving contacts recovered the unnormalized completed coherence within 1.4×10⁻¹⁵. The measurement uses all interior opportunities, assigning zero to moves. [Transfer table](flips.csv)

The stronger rival chooses opposite phases on the two paths. It preserves every direction-transition probability and the complete thermal cell output for either fixed path. In the predeclared challenge at overlap .6, accuracy changes from 50.70% to 50.16%. In the exploratory limit of identical emission at overlap one it changes from **90.45% to 52.10%**. A phase-sensitive measurement that coherently compares both paths during a single hold resolves the difference. [Predeclared challenge](conjugate.csv) · [Independent full-register check](audit.csv)

## Consequences across physics

| Area | Result or missing evidence | Supplied law or scale | Discriminating reading |
|---|---|---|---|
| Quantum mechanics and information | Branch output states need not fix interference | Unitarity, Born probabilities, relative preparation | Single-hold interferometer and blind long forecast |
| Mechanics, waves and condensed matter | Energy and tagged recoil share a progress law | Discrete levels, stationary bond, orientation | Packet and partner impulses on recrossing |
| Statistical mechanics and thermodynamics | Reverse odds and finite survival follow from thermal occupations | Gibbs cells, independence, fresh flags and log | Heat, incoming coherence and record retention together |
| Atomic, molecular, optical and electromagnetic physics | A resonant comparator transfers contrast across two common gap scales | Engineered degeneracy and phase per action ℏ | Independently detuned transitions and phase-resolved scattering |
| Relativity and gravitation | Stationary controller mass closes vertex energy. Conditional asymptotic stress gives a signed weak response | c, free on-shell pair mapping, G_N and linear Einstein dynamics | Tagged recoil, absorption and orthogonal arm motion |
| Nuclear, particle, weak and strong interactions | No microscopic branching law, gauge or angular selection rule derived | Two degenerate channel labels | Spin and momentum tagged partial widths |
| Fluids and plasmas | Independent cells neglect correlated transport and screening | No collective equation of motion | Pair correlations at equal one-cell energy |
| Astrophysics and cosmology | No new observations or cosmological law | Isolated flat-space far field and given distance | Independent source orientation and memory calibration |

The problem of gravity is only partly addressed. The asymptotic completion conserves four-momentum, including the changing program mass. It does not derive the spatial stress of the carrier source or monitor. The second gap test at ε=1.7 rescales energies with identical charge dynamics. It cannot independently establish ℏ. Spatial separation, propagation speed and detector distance are inputs. No unified theory or experimental discovery is claimed.

**Next falsifier.** A correlated lead can have thermal single-cell marginals. Does agreement on every single-contact calibration suffice to predict the record when cells return or overlap? [LAW-0122 proposal](next.md)
