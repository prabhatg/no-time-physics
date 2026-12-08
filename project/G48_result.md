# G48 · What protects a locally written record?
Private checkpoint, 7 December 2026. Deterministic finite-graph simulation and exact algebra.

**An arriving excitation can load a record that survives a second read with high probability. In this apparatus, the protection lasts while an emitted marker travels away from the contact.** After matching both first-read port probabilities, a switched receiver repeated the same label on 99.86% of successful first reads over waits of 48–80 model units. The static receiver repeated it on 0.50%. A controlled change to the marker path revealed when protection failed.

## What changes when the carrier arrives

The G47 router, incoming packet, memory and two output cells are retained. The static instrument queries occupancy of those original cells. The switched instrument retains each arrival cell and adds a distinct immobile storage mode D for each label. A common charged two-state switch begins ready. A local time-independent conversion moves the carrier from the arrival cell to D, spends the switch and creates a traveling marker at site 1 of the corresponding marker path. The conjugate matrix element releases the carrier if the marker is back at site 1. The two paths have the same length L and reflect at the far end. Between conversions the stored label is fixed and the marker propagates. No clock selects when the conversion happens.

The simulator represents the reachable joint states explicitly. One sector contains a ready switch and a signal carrier on the original graph; the other contains a spent switch, an occupied D and its marker at some path site. The conversion connects these sectors at one station. It is a prescribed multi-system interaction. The idea that a marker's return reopens the record is part of that interaction. The numbers for calibration, return and finite-size dependence follow from evolving it. The record is queried locally through D occupancy, without inspecting the marker.

## Calibration and prediction

The lower G46 memory eigenstate, switch strength 1 and leakage coupling .25 feed the apparatus. In G48 both readers share first-read times 34, 38 or 42 with equal probability. These supplied timings differ from G47's stochastic trigger. Two independent calibration targets required two port conversion amplitudes. The L=96 fit gave v_one=.3880530924 and v_zero=.2882030514 from the first starting point. Both instruments then gave per launch .2451403494 one, .0235459748 zero and .7313136757 blank. No waiting-time or upper-input scores entered the fit.

| Uniform wait between reads | Static receiver | Switched receiver, L=96 | Permanent comparator |
|---|---:|---:|---:|
| 2–6 | 17.5521% | 99.8330% | 100% |
| 12–20 | 0.0369% | 99.8392% | 100% |
| 48–80 | 0.5040% | 99.8579% | 100% |

Each entry is the probability of the **same port label conditional on a successful first tag**. A permanent comparator stores the whole first outcome, including blank. Over 48–80, the unconditional probability of two matching labels was .268305 for the switched apparatus and .001354 for static. Nearly a quarter of all switched launches gave a first blank and a later label. All nine one/zero/blank histories appear in joint.csv. The earlier event was an ideal local tag. Its occupation projection keeps the marker and memory coherent within each reported label; it can disturb coherence across different outcomes.

Holding both couplings fixed and changing the input to the upper eigenstate gave .245011 first success for the switched receiver versus .313821 for static. Conditional repetition over 48–80 was .998861 versus .004094. The calibration equality itself does not transfer to this preparation. With 4 and 16 marker sites on the lower input, long-window repetition fell to .124655 and .120683. Their first success probabilities shifted to .108866 and .265280. Those short-rail runs test a design change without a refit.

## A delayed return distinguishes protection from a permanent latch

A further prospective test kept the fitted contacts, the lower input and the first gate at time 38, enlarged the original signal rails to 512 sites, and changed only the marker path. Both lengths had first labeled probability .27705687. Results differ slightly from the preceding table because the first gate here is fixed.

| Uniform wait after that gate | 96 marker sites | 384 marker sites |
|---|---:|---:|
| 48–80 | 99.8132% | 99.8133% |
| 100–144 | 31.6813% | 99.8164% |
| 190–240 | 22.3661% | 99.8173% |
| 290–330 | 15.1186% | 99.8176% |

The observed delayed loss moves when the reflecting boundary moves. A nearest-neighbor marker with hopping magnitude one has maximum group speed two sites per model time unit. That sets a round-trip scale of order L. The marker state is a dispersed packet, and the first tag samples a packet already in flight, so this scale is not a sharp gate. The archive includes the marker density versus site, signed contact current, and full repetition traces. For an unmeasured launch on the 96-site path the cumulative signed backward-flow magnitude over negative-current intervals through time 122 was .0004191 on the lower input. It is a net probability-current diagnostic, not a count of individual microscopic return events.

## Capture, energy and a reusable switch

At time 38 on the lower input with L=96, the graph held .277057 probability in storage, .173949 in the arrival cells, .143398 in the router leakage arms, .078955 in downstream escape segments, .034653 on the input arm, .000111 in the router switches and .291877 elsewhere upstream or at the junction. These are disjoint spatial occupations. The Hermitian graph conserves the complete probability.

The carrier gap is 16. Switching spends .6 of ready energy and creates .2 of storage binding offset and .4 of marker onsite energy. The marker hopping and the conversion bond also carry energy. At the same gate, these contributions were −.015364 and −.002172 per launch. A diagnostic extraction of D into initially blank catches exports 4.43291 carrier energy units per launch. Removing the .2 offset and the conversion bond gives extraction work −.053240. The negative sign means the external operation receives energy.

An immediate local rearm attempt can collect the marker only at site 1. At time 38 this rearmed .025361 of all launches (9.15% of the stored branches), leaving .251696 of launches with a spent switch after their carriers had been exported. It required +.007145 work, including removal of the first marker bond. Full ensemble energies before extraction, after extraction and after rearm were 16.517157, 16.463918 and 16.471062. Thus a readable record and readiness for the next write are independently testable. The reset operation, blank catches and an external work reservoir are supplied. An autonomous reset or a closed erasure cycle remains open. This ledger applies to counterfactual local interventions at the stated gate on an undisturbed launch.

## Exact scope and reproduction

For a Hermitian contact, zero matrix elements for escape from an exactly invariant static storage subspace also imply zero loading through the same cut. In the candidate model the boundary amplitudes are nonzero. Moreover an eigenstate supported entirely in the two storage-marker paths must vanish. At each bright cell the eigenvalue equation forces the adjacent marker vector to zero, because the two bright output modes are distinct and both couplings are nonzero. From the endpoint condition, the invertible nearest-neighbor hopping propagates that zero along every finite path, even with the two-state memory onsite. This argument does not exclude eigenstates with some amplitude in both sectors. It establishes why the near-unity finite-window readings do not establish exact static isolation.

Lean 4 checked ten statements about the adjoint contact, boundary row, finite induction and recurrence, current reversal, reset and the resonant onsite ledger. Z3 returned nine unsatisfiable negations (including four- and sixteen-site recurrences) and two satisfiable witnesses. The Hamiltonian-to-equation correspondence is the argument above. The complete Schrödinger trajectories and fits are numerical. An initial Lean syntax failure and its diagnostic are retained.

All 182 primary numerical decisions and both additional echo decisions met their criteria. Largest joint closure defect was 1.78×10⁻¹⁵; doubling the wait quadrature spacing changed a joint probability by at most 5.06×10⁻⁶. Separate adaptive integration gave the same fixed-gate joint table within 4.13×10⁻¹³. Extending the G47 signal rails from 220 to 300 sites in the representative primary control changed no joint cell by more than 8.89×10⁻¹⁶. The integrated current agreed with the change in occupancy within 1.74×10⁻⁹. A disconnected, initially blank storage sector stayed empty. G48_retention.png plots the primary and extended comparisons.

The model supplies Schrödinger evolution and reduced action per radian κ=1, a lattice unit, rail geometry and lengths, reflecting boundaries, packet phase, width and center, memory and switch energy standards, local interaction strengths, supplied first gates and waiting distributions, and ideal read/reset contacts. The station never receives a timestamp to write the label. Its marker path supplies a physical delay mechanism whose units come from the graph and hopping. These simulations did not infer a universal clock, ruler, Planck constant or gravitational coupling. There are no laboratory measurements here.

**G49 question.** Can the same finite station accept a second, independently labeled arrival without a fresh switch or an external reset pulse? Calibrate first-write capture, vary the gap between arrivals, and score correct second records, overwrites, lost carriers, recovered marker energy and residual spent-switch probability. A fresh-reset comparator can fit the first write and fail the second.
