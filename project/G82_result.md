# G82 · Does a local record survive a carrier retrace?

**Yes, within the capacity of a precharged three-slot recorder.** In the reference simulation, one return receiver obtained both a blank carrier tag and the exact ordered word on **32.4182% of original launches** for one forward passage versus a forward–backward–forward retrace. The result was **20.1514%** with the held-out packet. A second comparison kept the numbers of forward and backward passages fixed and exchanged their order. That comparison rules out a simple count as the explanation.

## What reached the receiver

F and R denote the incident directions at one physical contact. The one-pass and retrace arms use identical physical turnarounds and flight lengths. In the one-pass arm, the second and third passages take an adjacent uncoupled link. On the retrace arm they cross the same active contact from alternating sides. A resonant swap transfers an excitation from a local source to the carrier tag. Another swap transfers it to the return store, leaving the tag blank. These swaps conserve 0.8 model energy units. In the return-unwrite bypass the carrier stays marked, so every blank-and-word joint probability is zero.

At each crossing a degenerate travelling register receives the change in the tape's visible word and overflow flag by reversible addition. A blank local return register copies that code and the tag. The decoder can use only this receipt, the initially blank tape specification and the two candidate words. It discards overflow and noncandidate words. A static two-arm receiver with a four-unit delay defines the accepted output port. All probabilities include pulses still in transit, the other output port and failures to deliver the exact word.

| Candidate words, equal prior | Packet | Accepted-port blank receipt | Correct exact word and blank per launch | Correct among decoded words |
|---|---|---:|---:|---:|
| F / FRF | Reference | 34.1175% | **32.4182%** | 100% |
| F / FRF | Held-out | 21.2077% | **20.1514%** | 100% |
| FR / RF | Reference | 34.1175% | **32.4075%** | **99.9322%** |
| FR / RF | Held-out | 21.2077% | **20.1448%** | **99.9322%** |

At gate 325 the exact joint probabilities for F and FRF individually were 33.2515% and 31.5849% on the reference, and 20.6694% and 19.6335% on the held-out input. In the first comparison a symbol error can invalidate the word while preserving its length. This accounts for the perfect conditional classification among decoded words. In the equal-length test two symbol substitutions can exchange FR and RF. They produced wrong decoded words on 0.02198% of all reference launches. Total signed count and total length agree for FR and RF.

The reference F/FRF joint yield at gates 318, 325 and 344 was 0.9924%, 32.4182% and 81.8243%. The held-out yield at 344 was 55.3881%. At the primary gate 59.5863% of reference probability had yet to reach either output and 6.2962% had reached the complementary port. Packet width and phase rate both change in the held-out test. The numerical yields describe this ballistic apparatus. G81 used a dispersive writer and a different receiver.

## Why reversing direction leaves a new symbol

The recorder couples to the locally incoming directional mode. A left incidence applies one unitary and a right incidence another. Each appends in the next blank slot, with amplitude cos(0.16) for the incident direction and i sin(0.16) for the opposite symbol. Earlier slots stay unchanged within capacity. A 39-state cartridge includes three slots and a private overflow register. Each contact block has a finite Hermitian generator, checked by exponentiating it. Thus the contact can be stationary; its supplied direction-dependent interaction and charged, low-entropy slots are essential assumptions. The elapsed parameter and waveguide geometry are inputs to this model.

A signed counter returns the same state on F and FRF and gives unit ideal fringe visibility in the matched G82 guide. With ordered storage the two final states are orthogonal and visibility falls to zero, even when the outgoing words are left unread. An identical-route control gives unit visibility. Before adding the ordered record, one output port at zero relative phase contained 34.1175% of reference launches in the accepted blank channel. After recording, each route-recombiner port contained 17.0587%, independent of phase. The sum is preserved because this interaction is energy matched and reflectionless by construction.

## Capacity, power and reset

| Condition | Result on FRF |
|---|---|
| Three free slots | Three symbols stored. The exact sequence has 92.5770% weight before receiver loss. |
| Two free slots | Two symbols stored. The last passage sets overflow. |
| One free slot | One symbol stored. The remaining passages advance the private overflow tally. |
| Already full | No new symbol stored. The receiver gets overflow for both F and FRF. |
| No fuel in a blank cartridge | The tape and travelling code stay blank. |

A full cartridge illustrates a distinction between the visible flag and the physical state. One and three rejected writes both light the same flag, while different private tally states can still suppress interference. There is also a hard failure beyond the three-overflow test range. On the **fourth extra forward crossing** after an FFF cartridge fills, the tally wraps and the chosen finite unitary completion clears the old word. This implementation cannot provide an indefinite overflow warning.

Each commit consumes 0.25 fuel units. It puts 0.0625 into the symbol, 0.0625 into each of two recoil rotors and 0.0625 into a spent cell. Three writes consume the entire 0.75 charge. Opposite rotor momenta cancel on each symbol; their mean signed changes on FRF were +0.94924 and −0.94924 model units even though each rotor acquired 0.1875 energy. The readout copies and overflow tally are energy degenerate.

Applying the inverse interactions in reverse order restored the ready tape and the original charge, with maximum tested state-amplitude error below 10⁻¹². A carrier simply travelling back through the contact applies the ordinary recording interaction and consumes another slot. Swapping the logical roles of the active cartridge and a co-located charged spare gave a ready recorder for another write and left the old record intact. The spare requires 0.75 prepared fuel units in addition to the active 0.75. This service reset consumes a fresh prepared cartridge. The model assigns zero energy gap to its selector and does not model erasure, recharging a discarded cartridge, or actuator work.

## Gravity from the same writes

The two heads measure the **enabled-minus-disabled** retarded response on equal, unmeasured F/FRF preparations. Fuel, tape, both recoil rotors, spent cells and the charged spare are included. Depletion of the source, the free carrier, the return store and guide impulses are identical in the paired arms because the recorder transmits with unchanged dispersion and momentum. These common contributions cancel in each difference. Absolute fields from the common guide and apparatus were not computed. The axial profile of each sector, the finite deposition response and G81's symmetric embedding and gravitational coupling are inputs.

| Signed paired probe change, model units | At −24 | At +24 |
|---|---:|---:|
| Near read gate 325 | **−8.9070×10⁻¹¹** | **−1.9401×10⁻¹⁰** |
| Settled after selecting the charged spare | −8.9222×10⁻¹¹ | −2.0485×10⁻¹⁰ |
| Settled after exact coherent reversal | 0 | 0 |

Two writes on average redistribute 0.50 fuel units even though the total energy and its first spatial moment stay fixed. The compact fuel, tape, rotor and spent-cell profiles have different second and higher moments. The detector therefore produces nonzero paired field changes. Selecting a physically equivalent spare leaves those densities untouched because the spent cartridge remains present. The settled inverse result uses the restored initial source after all transients pass. It does not predict the transient field of a reset actuator. Independent metric differentiation with refined quadrature changed the gate-325 predictions by 7.93×10⁻¹⁶ and 7.54×10⁻¹⁵, respectively.

## Checks and open question

A separate rail walk selected the local interaction from the incident velocity, and a time-bin calculation reproduced both finite-packet port probabilities to within 4.1×10⁻⁸ at the finest resolution. The full controlled copy and inverse were tested on a coherent arbitrary input. Lean checked the exact counting aliases, finite prefixes and swap identity. Z3 checked the arithmetic energy balance and ambiguity examples. The archive includes the frozen protocol, all branch probabilities, raw interference scans, energy and probe tables, executable checks, and a figure.

**G83 question.** Can a small Hamiltonian built from local head, carrier and battery couplings generate the directional write with finite reflection and imperfect fuel transfer? Match a single forward write, then predict the backward write, the FR/RF confusion matrix, depletion and both probe shifts without retuning. This would test the part of G82 currently supplied as a scattering law.
