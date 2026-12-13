# LAW-0122 • A finite lead with its own contact sequence

[Handoff](../LAW-0121/next.md). Unification is primary. Can a single prepared many-body state deliver a sequence of physical contacts, move energy into a store, generate a forecast, and transfer its correlation to a signed mechanical reading? Can one infer that reading from one- and two-contact calibrations alone?

## Candidate before scoring

Use N impenetrable particles on 2N open sites. Initially the left N sites are full and the right N empty. Each particle carries an equal-energy binary tag X_i=±1, ordered from rightmost to leftmost. It also carries a transferable energy w. The center bond is always active in the closed device. Hopping into an empty neighbor has matrix element −J. Particle order is preserved. A local register k initially zero increments on crossing the center to the right, decrements on returning. Each forward crossing deposits w and leaves its carrier discharged. A backward crossing takes w back and restores the entire inverse gate. All positions and couplings are static. Positions are initially independent of internal variables.

At the first forward crossing perform A's comparison from LAW-0120. At each forward crossing apply a phase conditional on the tag to the B signal's excited branch. Use the factor X_i. At the final forward crossing apply B's comparison after the phase, then swap a pair of opposite angular momenta if B is negative. The axial pair starts at (+ℓ,−ℓ) in action units and is otherwise isolated. Each winding sense of either support has identical energy. Keep the comparator ports, counter, store and recoil device at the same junction. Use two separate D-level resonant stores, normalized amplitudes proportional to sin((n+1)π/(D+1)) on |n,D−1−n⟩ and a balanced shared single excitation. A local gate stores as much of the incident occupation as fits, returns any spill, and writes a sign with amplitude 1/√2 for an empty input and signed 1/√2 for an occupied one. Complete it unitarily within each energy sector. All these choices are assumptions.

The observer can read a committed A sign and the specified calibration. It predicts B=A for a positive expected correlation. It never reads a simulated instant. In a closed device an internal record at a given prefix is reversible. A separate autonomous monitoring model will register A before opening the second crossing, and detect completion or return. The detection bath is an additional physical resource. No irreversible events are inferred from an unobserved wave.

## Rivals

Start with stationary binary Markov tags with fair marginals and adjacent correlation ρ. Infer ρ from a two-contact probe. Challenge this with a stream having identical proper marginals and a different higher-order product. Test an additional source with hidden correlations between propagation and the tags. Independent reviewers identified the parity rival and a coherent source-selection attack before the design freeze.
