# G49 · Did the second carrier write the record?
Private project checkpoint, 7 December 2026. Deterministic quantum model experiment.

**A single finite switch can write twice without an external reset pulse. It does so by releasing the old carrier, either before the second encounter or during it.** With two independent, equally likely input bits and a four-site marker path, the second carrier occupied storage on 19.98% of launches one tick apart and 26.69% at a separation of 96 ticks. A fresh receiver achieved 26.87% at every separation. A displayed bit could also come from the first carrier. For adjacent one-valued pulses the display read one on 67.56% of runs, but only 26.20% actually stored the second carrier.

## Apparatus and first-write calibration

G48 localized a carrier in a storage mode while a finite marker traveled along a reflecting path. Its reverse contact could release the record. G49 retains a single shared switch, one storage slot, a finite marker path, and that reverse process. It replaces the G48 upstream router and bidirectional carrier rails with two known input pulses and one-way output bins. Each carrier has an independently chosen binary label and a distinguishable source mode, A or B. An ordinary reader sees only the bit or blank. The evaluator resolves the source mode and can count an escaped carrier. Source distinguishability is a physical modeling assumption, especially for two equal labels.

At each bin encounter the same local rule exchanges a ready switch plus mobile carrier i with a spent switch, stored i and its marker at path site 1. The other mobile mode is a spectator to that matrix element. Both links act in one unitary. Between encounters a marker propagates with nearest-neighbor hopping −1, an open finite path of 4, 16 or 96 sites, and optional far-end onsite offset +.4. Incoming modes between pulses are vacuum, and outgoing bins never revisit the station. A reverse conversion in a vacuum bin recharges the switch and sends the old carrier out. No component explicitly tests the interval or instructs the switch to reset. The tick, directed transport, supply of unused bins and source preparation are supplied. This is an open repeated-interaction model.

Given an addressed bit b in an initially ready receiver, capture probability is p_b=sin²θ_b. With equiprobable labels, the two angles .2187471474 (zero) and .7756782501 (one) give .02354597 zero, .24514035 one and .73131368 blank per first launch. These are the G48 lower-input calibration probabilities. The conditional first capture probabilities are .04709195 and .49028070, respectively. This matches the first reported distribution in a new source model; the angles do not reproduce a G48 microscopic scattering amplitude. The fresh-reset rule has the same entire first instrument and begins in the ready state before B. Its reset source is an ideal resource. Neither rule was fit on second writes.

## The held-out second write

The table averages all four ordered bit pairs equally with zero endpoint offset. Every entry counts the probability per two-carrier launch of finding **B** in the station immediately after its encounter. A remains ineligible as a second write even when it carries the right value.

| Marker path | Gap 1 | Gap 16 | Gap 96 |
|---|---:|---:|---:|
| 4 sites | 19.9797% | 25.5957% | 26.6867% |
| 16 sites | 19.9798% | 20.9562% | 26.1497% |
| 96 sites | 19.9798% | 20.8366% | 20.9409% |
| Fresh-reset comparator | 26.8686% | 26.8686% | 26.8686% |

Conditioning on success of the first write isolates reuse of a switch that was actually spent. For A=B=one, L=4 and gap 1, B wrote on 2.4580% of such trials. At gap 16 this rose to 43.3928%, and at gap 96 to 49.0251%, compared with 49.0281% for a fresh switch. The corresponding conditional probability at gap 96 on the 96-site path was only 9.5283%.

For the gap-1, two-one example without conditioning, the station ended with B on .261957, A on .413674 and an empty slot on .324369 of launches. Thus .675631 displayed the correct binary value. Of the genuine B records, .249906 per launch came from a ready slot and .012051 were immediate replacements during the second encounter. The latter is a coherent transition; no observation of an intermediate switch reset is made. Old and new carriers escaped with probabilities .586326 and .738043, respectively. Each input carrier is counted exactly once in storage or the outgoing bins. An escaped carrier is lost to this receiver but is included in its output ledger.

## Why a return can enable reuse

Let S be the probability the old record survives until immediately before B, conditional on a successful A tag. Let q be the probability its marker is at site 1 with the record still present, on the same denominator. A ready slot captures B with p_B. If the old marker is at the contact, the local states are old stored/B mobile, both mobile/switch ready, and B stored/A mobile. Their symmetric three-state Hamiltonian has couplings a=θ_A and b=θ_B. With r²=a²+b², its old-to-new replacement probability is x=[ab(cos r−1)/r²]², with the continuous value zero at r=0. The conditional second-write probability is

    P(B stored | A wrote) = (1−S) p_B + q x.

On a first-blank branch A has already departed and the success rate is p_B. The visible agreement with B's bit equals authentic B occupancy plus surviving A occupancy whenever the bits coincide. Hence a bit-only readout cannot in general recover which arrival wrote it.

For a finite uniform marker path, the model also permits an analytical long-wait conclusion. Vacuum scattering multiplies the marker's site-1 amplitude by cos θ_A on the surviving branch. If U is the free marker propagator and D is this diagonal multiplier, the survival map just before successive encounters is K=UD. Any unit-modulus eigenvalue of K would require zero contact amplitude, from the norm lost at that site. Its eigenvector would then be an eigenvector of U vanishing at site 1. The open path's tridiagonal Hamiltonian has simple eigenvalues and nonzero first component for every eigenvector by the endpoint recurrence. Its spectral width for the stated offsets is below 2π, so exponentiation does not merge their phases. Therefore each finite tested path has spectral radius below one, and an indefinitely long vacuum interval recovers the fresh second-write rate. No bound uniform in path length is implied. This reasoning uses the one-way outgoing bins; a returning emitted carrier would require a different model.

## Independent arrival times

A separate prospective test gave the second source a constant probability of firing on each subsequent tick. Its gap has a geometric distribution with known mean. For a four-site path and two one-valued inputs, a fixed 16-tick separation gave .433928 genuine second writes conditional on a successful first write. A geometrically distributed gap with the same mean gave .322780. A reader supplied only with the mean gap would miss an 11.11 percentage-point difference. These are probabilities integrated over the source law, with no simulated shot noise. A discrete Lyapunov equation for the surviving marker and an explicit sum of deterministic histories agreed to 7.45×10⁻¹² in the checked survival and contact probabilities. The source still assumes a time unit and a firing law.

## Energy and the price of a ready slot

Energies use G48's carrier gap 16, charged switch .6, storage offset .2 and marker onsite .4. A released old record consumes its marker and binding offset, restores the ready switch, and exports its carrier. A newly formed record spends the same switch energy. Counts of old-marker disappearance and new-marker creation refer to distinguishable input carriers. They do not assign an unobserved history within a coherent replacement.

For two ones, L=4 and gap 16, .056389 of launches still had a spent switch before B and .518928 had a spent switch after B. Old marker onsite energy recovered before B was .173557 units per launch; a further .0000453 disappeared at the encounter. B generated .185061 units of new marker onsite energy. The mean switch energy change at B was −.277523. Stored and escaped carrier energies were 8.30284 and 23.69716, summing to the 32 injected. An ideal fresh comparator would have to supply a ready switch in the .056389 still-spent fraction, as well as dispose of its old record; borrowing a new charged switch supplies .033833 of bare ready energy per launch in that fraction.

The marker's hopping and endpoint potential energy are tracked separately from its .4 onsite energy. Marker free flight conserves that contribution. Opening and closing collision contacts can transfer work from the supplied cadence: the across-B work per launch ranged from −.0107444 to +.0101537 on the full grid. Independent before/after measurements used the full station-plus-field free-energy operator. Cumulative modeled work closes the free-energy balance. The work to build a chiral transport line, prepare and identify incoming sources, or erase exported records lies outside this ledger.

## Verification and scope

The prespecified grid gave 168 ordered-label, geometry and gap cases and 2,026 numerical decisions. The independent station plus two field-mode construction exponentiated the local Hamiltonian and traced the output modes. It passed 563 decisions, including disabled-source/disabled-port interventions. The worst discrepancy was 1.37×10⁻¹⁴. The irregular-arrival extension passed all 67 decisions over 48 cases. There were no missed cutoffs. The archive contains every case, both first-outcome histories, output counts, meter readings, calibration and deterministic replay instructions.

Lean checked 10 algebraic statements, including the cube of the three-state contact matrix, normalized branch weights, marker norm loss, one-slot constraints, source ambiguity and switch energy balance. Z3 gave seven unsatisfiable negations and three satisfiable witnesses. Finite-path long-wait convergence is an analytical argument above; the numerical time histories, Lyapunov computations and the physical source model are outside those formal certificates.

The model supplies discrete Schrödinger/quantum-walk evolution with reduced action in model units, contact duration, tick period, site spacing, path geometry, conjugate contact phases, pulse modes and labels, one-way field propagation, and a tag and read at prescribed encounters. The receiver needs no elapsed-time display to accept B. This test establishes conditional reuse in that model. It contributes neither an empirical action constant nor new electromagnetic, relativistic or gravitational dynamics.

**G50 question.** Can a finite independently evolving source deliver the second carrier by a local encounter and predict the station's recovery without assigning a gap in ticks? Calibrate source arrival and first writes separately, then predict source-resolved second records for another source preparation with the same mean arrival but a different distribution. Track source energy, marker return and output carriers together.
