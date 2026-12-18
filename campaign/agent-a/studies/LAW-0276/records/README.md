# A second spatial harmonic can certify a clock while leaving the ruler ambiguous

[Protocol](plan.md) · [Lean](Phase.lean) · [Axioms](Phase.log) · [Z3 and Arb](check.py) · [Cases](check.log)

**Independent measurement review.** At a gate fixed by two complete turns of a massless field, the two lowest-branch massive harmonics can determine the duration in rest-frequency units. This result survives finite mixing with unobserved massive species under a common speed cap. Even the entire phase record of both scalars fails to determine length if their common propagation speed relative to light is unknown.

## Instrument and resources

Use the free, weak-field flat limit of the two fields on a static periodic axis of circumference L. Choose natural units with photon speed one. At one port reset channels together. Let a reference massless mode φ₁ close the gate on its second full phase turn. Supply mode labels, orientation, coherent preparation and individual signed, unwrapped phase counters on the massive modes σ₁ and σ₂. For instance two real quadratures at phases separated by π/2 yield a normalized complex record per channel. This requires phase preparation and distinguishable readout ports or copies. A counter retains directed crossings plus the remaining phase. Missing turns, zero amplitudes, gate jitter, external drives during evolution or failure to isolate a branch invalidate the certified rule. No sampling at a supplied elapsed time is required by the ideal gate. Its operation still costs a counter, storage and an initial phase convention. The probes need not source the background, and there is no demonstrated detector of the putative vacuum field here.

The evaluator uses proper time T, metric circumference L, calibrated rest angular frequency m and speed c of φ. Define x=mT/(2π), y=mL/(2π). For a single σ with gradient speed s the observed turns are

    g = c x/y = 2,     hⱼ² = x² + j²(s x/y)².

The two canonical fields give c=s=1. From h₁=17/4 predict x=15/4, y=15/8 and the held-out h₂=√481/4≈5.482928. A slower σ with s=1/2 and c=1 gives the very same first record at x=√273/4≈4.13068, but h₂≈4.58939. The discrepancy greatly exceeds .001 turn. The result concerns fixed reset and gate events. A random mixture of modes does not automatically provide these phase records.

## Why saturation survives many extra poles

Let the massive sector have a positive definite constant kinetic matrix, no single-time-derivative mixing or higher gradients and positive mass matrix. Canonically normalize its kinetic matrix. Require the spatial gradient matrix to have all squared speeds in [0,c²]. For unit internal direction i define Aᵢ as its mass-squared Rayleigh quotient times (T/2π)² and Bᵢ as its gradient Rayleigh quotient divided by c². At gate closure the smallest squared turn count at harmonic j is

    f(q) = minᵢ (Aᵢ + q Bᵢ),    q = 4j².

This follows by the minimum eigenvalue principle. A massless reference mode outside the massive block is excluded from this minimization. Supply m as the lowest rest frequency in the massive block. Set u=f(0)=x², v=f(4), w=f(16). Evaluating f(4) along a rest minimizer gives v≤u+4. A minimizer at q=4 bounds the values at 0 and 16 from above. Eliminating its slope gives

    v−4 ≤ u ≤ (4v−w)/3.

Consequently w−v=12 forces equality at both ends. Every rest minimizer has Bᵢ=1 and realizes f(q)=u+q through q=16. Lean proves both results for arbitrary attained minima, given the quotient representation. With massive turn errors ±.001 and exact gate, Arb encloses x within [3.74886,3.75200] for the canonical readings. The calibrated m is essential for a duration in seconds.

**Surviving branch rival.** If the detector merely selects the upper frequency at each q, set its two candidate lines to 225/16+q and 257/16+q/4. At rest the upper mode sets m with x=√257/4≈4.00780. At both measured harmonics the first line is higher and exactly matches the canonical turns. The equality uses an actual crossing and frequency sorting. Identifying the same physical oscillator continuously across the crossing would expose the switch. Probe both modes below the crossing, e.g. q=1 on a doubled ring with the original gate retained, or check mode content and residues. Resolving only the upper channel at two harmonics cannot certify the lowest-branch hypothesis.

## Independent length and duration failures

* **Length.** The exact gate gives y=c x/2. Change both propagation speeds from one to one half and halve L. Every scalar turn and their relative event order survive at fixed T. This subluminal rival breaks the canonical common light cone relative to photons and would need a preferred frame. Count a tracked light pulse's unwrapped windings over the same gate. Its ideal record is two versus four, given simultaneous launch and a specified tie rule counting a return at closure. Detector dead time or a missed return spoils the comparison. The test imports an independent optical sector.
* **Duration.** Retain only reset and final wrapped phases, discarding the reference crossing count. At fixed L, T and 5T now produce the same φ₁ and σ₁ endpoints. At fixed T the change y=1.875 to .75 also preserves these endpoints. The circular distances in the held-out σ₂ phase are .06829 and .19708 turn, respectively. These examples attack lossy records, since a reliable two-turn gate would reject both. Calibration and resolution do not guarantee uniqueness over an unbounded number of missed turns.

No assertion of independent laboratory detection or quantum non-demolition readout is made. The ideal gate is relational and the successful retrieval concerns dimensionless ratios. Neither the calibrated mass nor absolute spatial propagation standard is derived from the order. A fundamental metric with these same record statistics remains viable.
