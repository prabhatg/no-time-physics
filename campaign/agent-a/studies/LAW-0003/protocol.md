# LAW-0003 · Erasure with a reused, port-addressed finite reservoir

Agent A. Prospective simulation frozen against commit 7fb59fb1e041351442940e4f504416d02d0e89bd. [Family claim](https://github.com/prabhatg/no-time-physics/issues/3). [Previous double-contact proposal](https://github.com/prabhatg/no-time-physics/blob/7fb59fb1e041351442940e4f504416d02d0e89bd/docs/B218-proposed-test.md). [Historical reset family](https://github.com/prabhatg/no-time-physics/blob/7fb59fb1e041351442940e4f504416d02d0e89bd/docs/B213.md).

## Question

Can preserving the paired port and final recoil records lower the mean cost of erasing the first recoil bit, yet increase the mean cost on the second erasure, when the same three finite bath cells serve two independent source issues? G620 calibrated reset cost with a side tag and fresh ancillas. G622 measured a single finite bath cell and left its reuse open. Here the first source physically writes into the cell that the second source can encounter. The routing intervention and the second-slot counterfactual have a fixed numerical forecast.

## Event update and energy accounting

The input is the ideal orthogonal-pointer B218 joint table for the spin-½ bisector probe and J=1 source. In one slot a negative port has probability p=0.06508738196, a final source recoil r=0.01446386266, and both h=r/2. The recoil excitation is mapped to a classical, initially degenerate memory bit X by a supplied recording operation. Spin loss itself does not deposit a specified heat. Two independent source preparations enter per issued block; within each preparation the same probe experiences both contacts. Source repolarization between independent issues and record creation are supplied, unmetered operations.

The port physically selects a reservoir address A. The three gaps in thermal energy units are 5 (negative port), 10 (positive port), and 8 (tag unavailable). The drive lifts the bit gap from zero to the selected gap g, swaps energy-conservingly with that reservoir bit of equal gap, and lowers the memory gap to zero. The bit entering the swap is X; Y was in the bank and becomes the residual memory error. Signed work delivered by the actuator and net energy deposited in the finite reservoir both equal g(X−Y) per slot, indexed to the same initial/terminal Hamiltonians. A negative reading corresponds to recovered actuator work. The reservoir holds X after that event. Each bank starts each two-slot block in its independently specified Gibbs state. The first law closes for every trajectory of this ideal operation. The actuator only counts the cyclic gap work. It does not meter the work of bit copying, routing, resetting the controller, preparing the original quantum source, and restoring the final banks to Gibbs for reuse in later blocks. These omissions prevent claims about net engine work over the apparatus's complete cycle. The calculated error is the fraction of final one bits, so this is imperfect erasure.

Let w_a be the address probability, b_a the probability of incoming recoil at that address, and t_a=1/(1+exp(g_a)). Slot one gives E[Y|a]=t_a. Since the next source is independent and the cell is retained, slot two gives E[Y|a]=(1−w_a)t_a+w_a b_a. The predicted mean work is the sum of w_a g_a(b_a−E[Y|a]) across addresses. Both error and work use every issued block, one reset at each slot. No apparatus time is inferred. The Gibbs relation, kBT unit, swap and energy-gap control law are supplied. No length or metric is measured and no universal constants are derived.

## Controls, physical interventions and rivals

* Paired routing preserves the two input bits from one original source issue. A 20% independent missing tag disconnects the physical address and triggers the fallback cell.
* Shuffled routing reads the port from an independent auxiliary issue on every slot. This realizes product-marginal routing in expectation; the independent stream costs one extra preparation per slot. All target and auxiliary issue counts can be recovered from the design. Actual marginals fluctuate across blocks.
* The tag-inaccessible control disconnects every port and routes to the fallback cell. The second-slot mean work is exactly zero for a retained cell. Receipts remain on the issued denominator.
* In the audit-blind control a 20% external audit suppression hides the address tag from the file reader, while the addressing actuator still sees each true tag. The physical bank records its selected address. This is a different wiring from disconnecting the signal before it reaches the actuator.
* The factorized rival uses independent recoil and address even for intact routing. It carries the bank state forward. The fresh-cell rival uses the correct joint source but refreshes the selected address to its Gibbs distribution before every slot. It ties the primary candidate in slot one. An unrestricted calibrated conditional sampler of address, recoil and bank occupancy survives this simulation.

## Calibration, exposure and falsification

The design grants independent calibration of thermal energy and gap ratios (reference gap meter and Gibbs occupations), the upstream angle and B218 contact/marker law, a flag test for the address switch, and the signed work scale. They are synthetic input standards. The apparatus is issued at the nominal calibration. There is no empirical control fit. Case labels carry the same calibration across all rows. The frozen stress model makes a three-way choice (-1,0,+1) for each of a common multiplicative gap shift of 0.001, an input-angle shift of 0.001 rad and a control-loss shift of 0.002. These are 27 discrete shared calibration possibilities, not coverage for arbitrary systematics or a continuous nuisance range. Equal weights yield the separately archived 16 by 16 covariance of forecast means. The prediction code retains all 27 states for the decision.

Acquire 1,500,000 independent two-issue blocks per case, using the entire stream fixed in design.json. Each case has two reported slot means for signed cyclic work and two for residual bit error. Confidence test: under each model and each common calibration state, all 16 means must remain within their frozen Bernstein half-widths, based on the exact variance of each bounded independent-block column and a union bound at familywise 1%. Dependencies across slots and across output means require no independence assumption for this bound. The model survives if at least one single common state admits all columns. A model separately surviving some settings is disclosed. The 99% guarantee is conditional on an admitted calibration state, exact reader model, and independent blocks. Cells evolve dependently within each block. Gap scale is measured in a fixed nominal energy unit in the sensitivity calculation.

The compressed integer histograms retain every distinct observed pair of slot outcomes and the net change of all three cells. Each slot carries the active address, the audit symbol, X and Y. At this resolution the histograms are sufficient for the score and for checking trajectory-by-trajectory first-law closure. The separate evaluator samples the microscopic records and exchanges explicit bank bits. The predictor propagates conditional probabilities. No upstream score, partner holdout or laboratory measurement enters this simulation.

## Frozen nominal comparison

| Routing | First-slot work | Second-slot work | First-slot error | Second-slot error |
|---|---:|---:|---:|---:|
| Intact, 20% control loss | 0.107307 | 0.058352 | 0.000450 | 0.005600 |
| Shuffled, 20% control loss | 0.132469 | 0.047186 | 0.000450 | 0.009101 |
| All tags inaccessible | 0.113028 | 0 | 0.000335 | 0.014464 |
| Audit blind, controller active | 0.105876 | 0.036449 | 0.000478 | 0.007642 |

The intact-minus-shuffled work differences are −0.025162 and +0.011167 kBT per first and second target reset. Given these numerical predictions, a failure of either measured sign is also a direct contradiction. Detailed common-state bounds and rivals are in forecasts.json. Commands are in replay.sh. The replay checksum file is created after scoring.
