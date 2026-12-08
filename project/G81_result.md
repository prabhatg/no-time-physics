# G81 · What can a returning carrier tell us about repeated crossings?

A single receiver recovered a blank memory tag, an odd first detector and the correct value of a second, four-state detector on **54.8352% of reference launches**. For the two prescribed routes, that value identified one versus three marked forward passages. A backward passage undoes a forward one. When the repeated route actually retraced both monitored contacts, the two histories delivered the same counter values.

## What the receiver measured

The G80 writer prepares the carrier's mark. Two finite detectors, A and B, occupy separate bonds on the outward guide. On marked crossings each detector updates its local state and a degenerate travelling copy. Hopping back across the active bond applies the inverse. At a single return port the receiver reads these copies together with the live tag. No intermediate observation selected the launches. Both equal-length routes pass the same axial locations. The one-pass route uses uncoupled neighboring links on its two additional laps. The three-pass route uses the active outward links on all three laps and returns on uncoupled links. The comparison therefore concerns passages of particular contacts.

A records parity. B is either inactive, a second parity detector, or a four-state cyclic detector. The decoder accepts only a blank return with A odd. With four states, B=1 identifies the one-pass route and B=3 the three-pass route. The following probabilities average the two preparations with equal prior weight at the prespecified read gate 325. Misses and marked returns count against yield.

| B treatment | Reference joint return | Reference fringe visibility | Lower-momentum joint return | Lower-momentum visibility |
|---|---:|---:|---:|---:|
| Inactive, mass retained | 69.9969% | 99.9089% | 36.1215% | 99.8316% |
| Second parity detector | 55.0459% | 99.5986% | 19.1999% | 98.8835% |
| Four-state detector | **54.8352%** | **≈0** | **19.1919%** | **≈0** |

The binary outcomes above are probabilities of an A-odd, blank return. In the active binary case both routes deliver (odd, odd), so this joint return supplies no unique route label. With four states the correct joint probability was 55.0857% given the one-pass preparation and 54.5847% given the three-pass preparation. Corresponding held-out yields were 19.2453% and 19.1384% at momentum π/2−0.12, versus the reference π/2. Conditional accuracy rounded to 100% on both inputs. The largest computed wrong-label probability at this gate was below 4×10⁻¹³². Both inputs passed the frozen 95% conditional accuracy and 15% all-launch yield requirements.

At the earlier gate 275 and later gate 375 the pooled four-state yields were 42.7611% and 54.9047% for the reference, and 10.4247% and 19.7628% for the held-out packet. Disabling the writer on the bypass gave zero odd-and-blank receipts. records.csv contains all missing, marked, blank, odd-and-blank and counter-resolved outcomes for each arm and gate.

## What happens to interference and reversal

A coherent equal splitter and recombiner compare the two routes. The detector labels are left unresolved at the output ports. With a binary B the two ports at reference phase zero received 1.6138% and 53.4321% of original launches in the selected record sector. With a four-state B they each received 27.4176% at all four tested phases. The distinguishable B states suppressed the overlap to numerical zero. Upgrading from binary to four states cost just 0.2107 percentage points of reference joint yield but removed 99.5986 percentage points of visibility. Identical-route controls gave unit visibility.

The exact counterexamples follow from the local update. Two parity detectors give the same word after one or three forward passages. Four states resolve those counts, but one and five forward passages still coincide. A single forward crossing and forward–backward–forward both have signed count one, even with an arbitrarily large signed counter. Reversing all updates restores the ready state. Lean verifies these identities for the specified counter actions, and Z3 checks the arithmetic cases.

A supplementary finite-packet comparison activated the reverse links through B and A on one lap. Its protocol was frozen after the main run. Among A-odd blank returns, the optimal route guess from the counter word was **50.0423%** at the reference momentum and **50.0671%** at the lower momentum, with equal priors at launch. The small excess over chance follows from unequal return yields. Visibility was **99.9143%** and **99.7740%**, respectively. The record identifies a signed crossing class within the supplied routing model. It cannot establish an ordered history of an unknown path.

## Energy, recoil and both gravity probes

All treatments start with 558 model energy units per reference launch. The carrier contributes 3, three supports contribute 150, the two detector masses contribute 400, and the bank and battery contribute 5. A and B each have mass 200 in every arm, including the inactive control. The binary gap is 0.125. Four-state B has kinetic energies (0, 0.125, 0.25, 0.125). Opposite odd circulation states can therefore hold different records at the same energy. At gate 325 its mean excitation was 0.110681 on the one-pass route and 0.109797 on the three-pass route. The corresponding oriented internal momenta were +4.42723 and −4.38648, with zero mean axial drift in this confined guide. The ledger includes the recoiling writer, turnaround and phase supports, contact interaction, memory and remaining carrier. The maximum absolute energy-closure error across the computed reference histories was 1.72×10⁻¹¹.

| Unconditioned retarded prediction near gate 325, model units | Probe at −24 | Probe at +24 |
|---|---:|---:|
| B inactive, total | 5.59541555×10⁻⁵ | 7.41839014×10⁻⁵ |
| B binary, total | 5.59150934×10⁻⁵ | 7.41061452×10⁻⁵ |
| B four-state, total | 5.58948843×10⁻⁵ | 7.40564025×10⁻⁵ |
| Four-state minus inactive, all sectors | **−5.92712×10⁻⁸** | **−1.27499×10⁻⁷** |
| Four-state minus binary, all sectors | −2.02091×10⁻⁸ | −4.97427×10⁻⁸ |
| Four-state B sector alone, change from initial | +8.80469×10⁻⁹ | +1.00711×10⁻⁸ |

Both probe predictions use the same equal-weight unmeasured preparations. The detector's positive energy contribution is outweighed by the altered carrier and support histories, especially the turnaround support's reduced signal. A separate metric differentiation with finer sampling and quadrature changed the four-state-minus-inactive differences by 8.71×10⁻¹² and 1.02×10⁻¹². These values apply to the project's assumed linearized retarded field and axial stress prescription. They are ensemble predictions and have no calibration to physical probe units.

## Verification and scope

The expanded physical action on both local detectors, carried copies and receiver agreed exactly with the compressed transition map on every tested ready-sector basis column across seven configurations. An independent matrix exponential reproduced the reference retrace evolution within 3.03×10⁻¹⁵ in amplitude. The archive includes the frozen main protocol, supplemental protocol, simulator, per-gate outcomes, full sector ledgers, field checks, proof files and replay instructions.

The waveguides, their addressing, degenerate copy registers, evolution parameter, read gates and gravitational geometry are supplied. The comparison assigns equal preparation budgets to the alternative detector spectra. It provides no independent fabrication or irreversible reset cost and does not derive time or distance from the recorded events.

**G82 question.** Can a locally powered memory preserve the ordered symbols of a forward–backward–forward sequence after the carrier returns, while a single forward crossing leaves only one symbol? Test the blank- and full-memory cases, retrieval yield, interference, reversal and reset. Include the energy and recoil of the recording mechanism in both probe predictions.
