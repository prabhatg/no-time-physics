# G45 · What does a finite read head retrieve?
Private project checkpoint, 7 December 2026. Deterministic model experiment.

**A local crossing can open a memory contact and power a record. The chance of retrieving the record depends on the incident head, even when the stored state is held fixed.** An ideal instantaneous copy and the finite apparatus both pass definite-pointer and blank calibration with the storage contact already open. They disagree on the attached, detuned memory. A slow head reflects with probability one from a state with 99.0290% pointer occupancy. Reading that same state with a midband head succeeds 99.9773% of the time.

## What crossed, and what the reader sees

G44 wrote an excitation into a pointer P coupled to a chain B. Its evaluator disconnected the storage couplings and applied a copy at chosen delays. G45 keeps internal bath hopping live. A single contact toggles a two-position switch, opens P–B1 and conditionally exchanges the read battery and a blank traveling register. Reverse traversal undoes the switch and the conditional exchange. Between encounters the head propagates along a rail. The head can deliver a zero, deliver a one, or reflect without delivering a record. The stationary calculation counts outgoing channel flux. The finite-rail calculation evolves the explicit charged register. An added test puts first-absorption detectors downstream and upstream and integrates their output without supplying arrival times to the bit reader.

The m+1 attached memory levels form a Hermitian chain with diagonal 2 at P, 2+d at the bath sites, coupling g=.2 at P–B1 and .3 between bath neighbors. The open Hamiltonian removes only g. The matched head hop is −J. The interface hop is −JV where V swaps two equal-gap (.35) battery/register bits if P is occupied. V commutes with the detached memory and total battery/register energy. Conjugating the right half by V therefore turns the full contact into ordinary hopping across a memory potential step, while transforming the outgoing register observable. This gives energy-resolved scattering channels and an independent explicit-register check. The left/right rail sectors encode the mechanical switch in the subspace reached by one head. The switch has zero bare splitting. On the finite coordinate convention the special bond is −1 to 0, equivalent by translation to the protocol's bond 0 to 1.

## Held-out reading and work

For m=1, d=2 the lower incident energy is 3−√1.04 = 1.9801960973. The open memory energies are 2 and 4. Entries are probabilities **per incident head**. A reflected head is scored separately and cannot deliver a zero. Both competing rules were calibrated on g=0.

| Head setting, lower incident state | Reflected | Delivered one | Delivered zero |
|---|---:|---:|---:|
| Ideal transparent copy at any setting | 0 | .990290 | .009710 |
| Finite J=.35, k=.10 | 1 | 0 | 0 |
| Finite J=.35, k=π/2 | .000227 | .999773 | 0 |
| Finite J=2, k=π/2 | .000775 | .988757 | .010468 |

The head kinetic energy is K=−2J cos k. A transmitted channel of internal energy f must have |E_in+K−f|≤2J. At the slow setting the total energy is about 1.28369, below the lowest propagating output at 1.3. Evanescent amplitudes can reach the interface but carry zero asymptotic flux. At narrow midband only the pointer channel is available to the lower input, giving conditional pointer occupancy 1. The upper input can transmit only into the bath. Averages over successful records alone would conceal both the missing trials and this selection.

At wide midband the two transmitted outcomes of the lower input increase memory energy by .01980390 and 2.01980390, respectively. The head loses the same kinetic energy in each channel. Only the first outcome raises the register by .35, which depletes the read battery by .35. The two costs answer different questions. The stationary ledger uses the dispersion and energy conservation in its construction. The independently propagated finite Hamiltonian gives an ensemble conservation check with maximum full-energy drift 2.05×10⁻¹⁴. The energy-resolved ledger applies to prepared incoming energy eigenstates. Performing an initial energy measurement on a localized coherent write would change the arrival experiment.

## Reading a superposition and a localized write

For the resonant one-site bath, each incident parity eigenstate has pointer probability 1/2. At both midband head strengths its transmitted pointer probability is again 1/2. The trace distance between incoming and transmitted reduced memory is .5 with the charged record and below 1.8×10⁻¹⁶ with the copy disabled. Here the two output channels have equal energy. Their outgoing amplitudes retain coherence until the distinguishing register is ignored. This disturbance can occur with perfect agreement of pointer populations.

A separate prospective extension after the primary run starts from G44's written state |P⟩ and the hot control |B⟩. Both have identical mean energy and identical incident energy probabilities. Their opposite parity-sector relative signs change the record. A local absorber catches the head after it has passed the contact. A second absorber counts returns. Width is the initial occupation standard deviation in sites. Contrast is delivered ones per written launch minus delivered ones per hot launch. Negative contrast means the hot preparation is more likely to produce a one.

| Launch distance | Width | Written one | Hot one | Contrast | Ideal copy at nominal arrival |
|---:|---:|---:|---:|---:|---:|
| 96 | 3 | .04779 | .95154 | −.90375 | −.98469 |
| 96 | 8 | .14148 | .85789 | −.71641 | −.98469 |
| 96 | 16 | .36232 | .63705 | −.27473 | −.98469 |
| 128 | 3 | .93104 | .06829 | +.86275 | +.97283 |
| 128 | 8 | .85349 | .14588 | +.70762 | +.97283 |
| 128 | 16 | .63566 | .36371 | +.27194 | +.97283 |

The ideal timed contrast is cos(2g L/(2J)). The local-head response includes motion, arrival spread and scattering. The table alone does not distinguish their separate contributions. The right bit is integrated until the remaining probability falls below 8.2×10⁻¹¹, with reflection retained. The head width is a physical input into the instrument response. A one by itself cannot certify the original write. G45_readouts.png plots the two held-outs; the dotted horizontal lines in the right panel are the ideal timed comparisons.

## Evidence, controls and scope

- Two stationary boundary constructions agree to 1.67×10⁻¹⁵ in channel probabilities for 84 incident cases and 696 outgoing channels, including closed channels. The largest flux defect is 1.37×10⁻¹⁵. With g=0, a pointer and a bath input give their definite flags with unit transmission. Removing the interface yields total reflection. The empty-battery and cold-sector controls use the exact gate action and scalar transparent-rail reduction.
- A finite open 256-site rail carries an independent wavepacket and explicit register. Eight primary preparations at four observation gates conserve norm to 5.45×10⁻¹⁵. At the designated gate, delivered-one probability agrees with momentum-averaged scattering to 1.24×10⁻⁷ and transmission to 3.0×10⁻⁸. The untruncated packet starts with 1.05×10⁻⁷ weight already on the right. These are numerical diagnostics at supplied evolution times.
- All 890 stationary and 112 finite decisions met their frozen cutoffs. All 29 follow-up decisions met the separate protocol. The 512-site follow-up uses the same resonant Hamiltonian in its two parity sectors, with an explicitly supplied imaginary absorber. Reflected flux and surviving weight are accounted for. Its detection bath energy and reset costs are outside the work claim. Continuous absorption is computed deterministically as an integrated first-detection probability, without synthetic shot sampling.
- Lean 4 checked 11 statements. These cover the reversible guarded swap, blank/charged response and gap ledger, the kinematic outgoing-band bound, its sufficient numerical interval for total reflection, work spacing, exclusion of a bit at zero flux, vanishing of off-diagonal terms against orthogonal flags, and the parity difference spectrum and distance. Z3 checked 12 queries with nine unsatisfiable negations and three satisfiable witnesses. The finite scattering amplitudes, trigonometric evaluation, and arrival rates were computed numerically. The parity reduction and the correspondence between the Hamiltonian and the formal algebra are given by the argument above. A failed initial Lean import and its source are preserved in drafts/.
- The simulation supplies Schrödinger evolution, an action per radian κ=1 in model units, relative state phases, Hamiltonian signs and matrix elements, energy standards, rail adjacency and unit site spacing, a site-local controlled hopping gate, a mechanical switch, and prepared packets at known positions, widths and wave numbers. The simulator uses a continuous evolution parameter. The finite and arrival checks use it to audit readings. The final observer needs a detector side and a bit. Lead geometry, port basis and ideal absorbing environment are apparatus assumptions. The latch is reversible on recrossing before absorption. Neither the guard nor the detector has been derived microscopically.
- This checkpoint tests retrieval within a quantum model. It makes no measurement of Planck’s constant and introduces no independent constant through its reciprocal. Light speed, gravity, an electromagnetic field, physical recoil calibration, and spacetime geometry have no measured role here. Rail kinetic energy is in model units. No laboratory observations were used.

## Next open comparison · G46

Can pairwise local exchanges among a head, a finite switch and a memory generate the conditional retrieval contact? Calibrate on one memory gap. Blindly predict delivered one, delivered zero, reflection and outgoing head kinetic-energy shifts for a second gap. Compare against the ideal conditional gate and a pairwise rule that fits the calibration. Include switch excitation, reset and leakage in the ledger. A failure to reproduce the controlled hop with the specified apparatus would delimit the model class.

The frozen protocol, executable code, raw tables, proofs, environment, and commands are in G45_finite_retrieval.zip. Start with README.md.
