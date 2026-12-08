# Can a random elapsed time explain different return yields?

Suppose each launch draws a duration τ from a distribution μ. A clock in an energy eigenstate j accumulates a phase exp(−iEⱼτ/ℏ). Let q(τ) be the chance that the clock arrives at the return detector. Both μ and q may depend on the apparatus and the incoming packet. The **passive common-duration hypothesis** requires the same μ and q for every internal energy preparation made with that packet.

An energy eigenstate acquires a phase of unit modulus for every τ. Its total return probability is therefore ∫q(τ)dμ(τ), independent of j. The argument permits correlations between the duration and success, an arbitrarily broad duration distribution and an imperfect return detector. It assumes the detector and the distribution do not select on the clock energy. An energy-dependent scattering probability violates that assumption even in conventional quantum mechanics.

For two preparations with measured return probabilities ℓ and h, where ℓ ≤ h, the smallest possible worst error of a common-yield model is (h−ℓ)/2. The midpoint attains it. For a classical mixture with initial high-yield population p, the return fraction is Y = p h + (1−p) ℓ. For Y > 0, its high-yield population after selecting returns changes by p(1−p)(h−ℓ)/Y. Conditioning can therefore move a population even when scattering conserves each clock energy label. When both yields vanish, the conditional population is undefined.

These are comparisons of launch counts and return events. They need no calibrated time unit. A measurable yield spread rules out the specified passive readout. It leaves room for dynamics in which the clock influences its own trajectory, for energy-selective detection, and for an emergent time with a more complete description of the instrument.

## Reproduce the exact arithmetic

Run `python3 check.py` in this directory with the Z3 shared library or executable available. The single query searches jointly for a violation of the minimax lower bound, of attainability at the midpoint or of the cross-multiplied population identity. The expected result is `unsat` over real arithmetic. The algebra applies to exact simulated probabilities. Measured counts would also require a sampling model. The solver checks the algebra following the quantum argument above.

`Herald.lean` separately states the count bound for equal numbers of launches in each preparation. Its proof uses integer arithmetic in Lean 4. Lean 4.19.0 kernel-checked this theorem. Run `lean Herald.lean` to repeat it.

## Applying the bound

At the held contact, the measured eigenstate return yields ranged from approximately 0.106113 to 0.147920. Even the optimal constant-yield model therefore misses at least one prepared eigenstate by about 0.02090 in return probability. That is a separate observable from the complex-fringe threshold. With the initial uniform four-state preparation, selecting returned clocks raised the excited-B population from 0.500000 to 0.563391. [T82 launch probabilities](../../../experiments/T82/observations.csv) · [T84 returned coherences](../../../experiments/T84/observations.csv)
