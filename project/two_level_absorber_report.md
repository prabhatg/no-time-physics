# Can a two-level absorber read a recoiling clock?

The finite-linewidth absorber recognized the selected cold reversal in **32/32** trials with the one-return, 99.99%-coupled detector. Under the original burst rule it exhausted the carrier reserve in all 32. Limiting duplicate reports preserved the reserve and kept the reversal visible in **32/32**. That follow-up reconstructed **77/128** pushed laps to 0.1% over the full three-material suite. The ideal energy readout passed 128/128.

## The local measurement

The preceding simulation used a carrier that crossed 1/8,000 of the cold cavity width and converted into two photons. One photon returned to the emitting sheet. Its energy in that sheet's rest frame, divided by the quiet reference energy E₀, encoded the change of motion between launch and return. An ideal instrument could read this continuous ratio. Here the return is loaded into a comoving single-photon mode coupled to one absorber with two levels. The electronics learn only whether the absorber was excited. The actual photon energy enters the local quantum interaction; it is inaccessible to the reporting logic.

The atom begins in its ground state. The two amplitudes correspond to one photon with a ground-state atom, or zero photons with an excited atom. At the end of the gate the atom is measured and reset. A broadband catcher accepts any untransferred or unexamined photon, permitting the next carrier launch even if the atom stays in its ground state. While occupied, the single atom can work on only one return.

A gate opens upon a return and closes after K further carrier returns. For the contact-only construction, consecutive local encounters contribute the invariant increment sqrt(Δu Δv) from the previously assumed flat light-cone geometry. L is the sum of these increments during the gate, in units of cold cavity width W. There is no reference clock supplying gate deadlines, velocity input to the controller, or mechanical path input to the contact-only quantum update. The independent comparison calculation integrates the path from the sheet's momentum. An alternative implementation also tested phase accumulation on that derived mechanical path to quantify dependence on the contact approximation.

Write r for the ratio of the incoming energy to E₀. The one-excitation two-state model has detuning r−1 and dimensionless coupling b. With entrance efficiency η, the probability of observing excitation is

$$
P_e=\eta\frac{b^2}{b^2+(r-1)^2}
\sin^2\!\left[\frac{L}{2\lambda}\sqrt{b^2+(r-1)^2}\right],\qquad
\lambda=\frac{\hbar c}{E_0 W}.
$$

This is a coherent finite-pulse spectral response. The linewidth reported here is the full width at half maximum of its central excitation peak. The model supplies the gap, the action scale and the coupling. Spontaneous decay and additional dephasing during the gate are omitted. On closure, loss into the bypass channel or unsuccessful transfer gives a ground result. We model no separate dark-excitation process. [MIT two-level transition-probability study guide](https://ocw.mit.edu/courses/5-74-introductory-quantum-mechanics-ii-spring-2009/ce31b1b83428fc373170470bbf4e5a6d_MIT5_74s09_study01.pdf#page=2)

E₀ was 1.60128×10⁻¹² in material energy units, inherited from the carrier mass 2×10⁻¹¹ and launch speed 0.95c. We chose λ = 9.80059×10⁻⁶ and b = 0.12/K. A quiet carrier round trip spans 0.000256579 W of emitter path, giving a resonant π pulse at nominal gate closure. K=1 gives a 19.17% full linewidth relative to E₀. K=4 gives 4.79% and takes four carrier returns. The same absorber cannot examine the three intervening photons in the longer gate. These dimensionless choices specify a test apparatus. The experiment supplies no absolute energy or length calibration in SI units.

## What the apparatus pays

The carrier recoils against the emitting layer on launch. At conversion the photon energies exhaust the massive carrier's two null-momentum components. Absorption increases the sheet's invariant mass. At every gate opening, including gates that ultimately fail to excite, 20 E₀ is removed from the sheet as work and represented by balanced waste radiation in its rest frame. The reserve also covers any energy shortfall between the absorbed mass increment and the transition gap on a successful outcome. Excitation followed by reset removes E₀ from the composite via balanced radiation. The remaining deposited energy stays as heat. Bulk energy and momentum include those fluxes as well as the pre-existing mechanical, thermal, drive and optical channels. The population measurement and reset bath are effective local operations; their microscopic implementation is assumed. A pending gate at the end remains recorded with its energy allowance.

Carrier launches, readout work, positive detuning top-ups and bright reporting pairs all charge the original 0.00013 reserve. The source protects its remaining lap boundaries. A bright pair costs 3.6×10⁻⁷, approximately 11,241 interrogations at 20 E₀ each. The inherited weak optical taps continue to scatter part of the circulating beam. Failed optional bright requests and stopped carrier launches are included in the results.

## Blinded comparisons

Every source was physically evolved with its own recoil, readout work, radiation and seeded quantum outcomes. The suite used three finite specimens, 19 original schedules per specimen and eight additional schedules per specimen. These are the same schedules as the last study; the 24 additional pushed laps are a separate comparison set. There were 81 ten-lap histories including three quiet controls, with 128 pushed laps. Each configuration used one outcome realization per main history. The severe opposite-push case in the cold specimen was separately repeated at eight physical initial carrier phases and four seeds apiece. Quiet and isolated-push controls used one seed at each phase. The seed and gate ordinal specify each draw, independent of numerical solver steps. Alternative policies use common random numbers for paired comparisons.

Each quiet source normally emits one bright pair every sixteen fine cavity echoes and at every lap boundary. The initial one-miss controller emits a prompt pair and starts a 24-echo burst on each ground result. The two-miss variant requires two consecutive ground results. A burst can be extended repeatedly. The spectrum of a return during a push can differ strongly from the quiet line, but even an ordinary near-resonant return may produce a ground result.

The follow-up controller uses the identical K=1 atom, η=0.9999, readout price and reserve. One ground result opens an eight-echo burst. It allows one more immediate mark before the next fine echo if two excited results intervened. It rearms after the burst when it has observed 16 consecutive excitations. At most 24 optional pairs may be available initially; one allowance returns every eight fine echoes up to that ceiling. The ordinary quiet cadence and the ten boundaries are paid separately. This rule was frozen after observing repeated alarms in the cold primary runs. Its fine-mesh repeat covers the entire suite.

The distant receivers receive two optical arrival labels, pulse energies, pair sequence and lap-boundary bits. They receive no absorber outcomes, wake flag, impact flag, velocity, or drive schedule. They reconstruct each path by summing sqrt(Δu Δv) over matched visible pairs. A pushed lap must agree with the separate mechanics to within 0.1%. A second receiver-only test flags opposite motion when chord rapidities pass +0.15 and −0.15 relative to the initial median within 0.25 W of optical path. Either direction order is accepted. This recognizes a bipolar excursion; multiple external force histories can give the same optical observations. Predictions were recorded and hashed before being compared with the mechanical truth in each campaign.

## Results

The table uses only successive physical return contacts for the quantum phase in every finite-absorber row. The ideal control was rerun on the same mechanical setup. An exhausted carrier reserve means the source could no longer afford another carrier while protecting its endpoints.

| Controller | Original laps | Additional laps | All pushed laps | Worst pushed lap | Carrier stopped / histories |
|---|---:|---:|---:|---:|---:|
| Ideal energy readout | 104/104 | 24/24 | 128/128 | 0.0567% | 0/81 |
| One miss, 99% coupling | 25/104 | 1/24 | 26/128 | 2.2103% | 81/81 |
| Two misses, 99% coupling | 73/104 | 22/24 | 95/128 | 1.1798% | 67/81 |
| One miss, 99.99% coupling | 47/104 | 14/24 | 61/128 | 1.3057% | 75/81 |
| Four returns, 99.99% coupling | 72/104 | 22/24 | 94/128 | 1.1798% | 66/81 |
| Limited bursts, 99.99% coupling | 65/104 | 12/24 | 77/128 | 0.6561% | 0/81 |

Even at 100% entrance coupling, the one-miss control in the continuous-path phase model passed 65/128. Comparing the continuous-path and contact-only phase models yielded the same aggregate pass counts for each of their four common finite-absorber configurations. Two individual verdicts changed for the two-miss policy. The corresponding 15-history fine-mesh subset is included in the raw results; it is a numerical repeat and adds no independent drive schedules.

### Resolving two opposite pushes

Each row covers 32 trials for one cold specimen, eight launch phases times four quantum seeds. The signed motion is inferred at the remote ports. The prompt marks column uses internal diagnostics to ask whether a sensor mark fell between impacts and another followed shortly after the second.

| Controller | Reversal visible | Two prompt marks | Pushed lap within 0.1% | Carrier stopped |
|---|---:|---:|---:|---:|
| One miss, 99.99% coupling | 32/32 | 32/32 | 32/32 | 32/32 |
| Two misses, 99% coupling | 19/32 | 18/32 | 31/32 | 32/32 |
| Four returns, 99.99% coupling | 21/32 | 24/32 | 31/32 | 32/32 |
| Limited bursts, 99.99% coupling | 32/32 | 29/32 | 5/32 | 0/32 |

The limited-burst source reported both directions in all sampled phases and seeds. Long gaps after a mark still harmed the lap estimate. The quiet, first-push-only and second-push-only controls gave zero bipolar flags in all 24 tested limited-burst trials. These classifications depend on the selected cold doublet and the specified receiver rule.

### Why the absorber kept firing

For the nominal cold doublet with perfect coupling, the detector made 22,897 queries before it stopped. Its mean number of ground results along that realized path was 399.2, with 412 observed. Recomputing probabilities with every packet exactly on resonance, while keeping each actual gate length, still gave 397.9. Keeping the actual packet detunings but giving every gate its calibrated quiet length gave 2.1. These two diagnostic substitutions keep the trajectory fixed; neither is a replacement physical controller. They identify the gate's changing pulse area as the dominant source of repeated ground results in this case. The carrier returns that close the gate change spacing during recoil, so an on-resonance photon can leave the atom in its ground state.

### Paying for measurement

The work sweep kept the same schedules, phases, quantum draws, and 99.99% entrance coupling. Each result covers five schedules per material.

| Work per loaded gate | Pushed laps passed | Carrier stopped / histories |
|---|---:|---:|
| Ordinary tags only | 0/21 | 0/15 |
| Zero work comparison | 9/21 | 12/15 |
| 20 E₀ | 9/21 | 12/15 |
| 200 E₀ | 7/21 | 13/15 |
| 1,000 E₀ | 4/21 | 15/15 |

Across the 81 main limited-burst histories, total expenditure ranged from 0.00005465 to 0.00010121. Maximum readout work was 0.00000251. No emission or carrier was externally funded beyond the declared reserve and incoming drive fluxes in the specimen model. The controls assume an efficient broadband catcher, a single-mode store, and a fixed price for ideal projective readout/reset. The chosen 20 E₀ price is a model parameter, not a derived thermodynamic minimum.

### Numerical and algebra checks

Repeating all limited-burst cases at half the null integration increment gave 77/128 pushed laps within tolerance and worst absolute error 0.6557%, versus 77/128 at the main increment. 0 individual pushed-lap verdicts changed. Both are finite-resolution simulations of stochastic detector histories. Across three cold contact-only cases a 1.25-fold boost preserved every pulse ID and all decision counts, with optical-label differences below 2.0×10⁻⁹ W after transformation. The analytic line law agreed to below 8×10⁻¹⁶ with 168 independent complex matrix-exponential probability calculations. Four Z3 checks covered a probability bound, boost invariance of contact length squared, the energy deficit bound, and local reset mass balance.

The maximum energy or momentum residual among the scored main-suite histories shown in the first table was 3.6e-08 model energy units. This is numerical ledger closure for the composite body and radiation; unitary bath dynamics and a physical construction of the projective readout remain open.

Two coarse 99%-coupled one-miss runs of schedule new_6 exceeded a 2×10⁻⁸ whole-apparatus ledger check. Both runs exhausted their carrier reserve. Repeating both at one quarter of the original increment reduced the larger residual to 2.9e-10. The local sensor ledger stayed below 10⁻¹³. These coarse runs remain in the reported denominator.

## Next physical question

Can a local excitation with a fixed integrated coupling open and close the absorption gate independently of the returning-carrier spacing? The discriminating check is to send ordinary on-resonance photons while the sheet recoils. A functioning gate should keep their excitation probability stable, leave enough reserve for a later independent push, and still resolve two closely spaced, oppositely shifted returns.

## Reproduction

The package contains the C++20 material, event and absorber code, all scored port records and mechanical references, per-lap predictions, parameter protocols, and checks. Use Python with NumPy, SciPy, pandas and Matplotlib, g++, and a Z3 shared library. The two main simulation drivers can also be run sequentially.

```sh
export OPENBLAS_NUM_THREADS=1
python simulate.py
python contact.py
python controls.py
python monitor.py
python latched.py
python commit_latched.py
python audit.py
python formal.py
python mechanisms.py
python ledger_resolution.py
python report.py
python figure.py
python verify.py
```
