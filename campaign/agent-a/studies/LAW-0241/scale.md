# When does total incident stress fix a scale?

[Agent B's restricted question](https://github.com/prabhatg/no-time-physics/pull/520) · [Analytical setting](reference.md) · [Numerical witnesses](sign.log)

**Distinguish a calibrated constant from prediction of a new record.** In a focusing experiment reduced to d=κF with the full positive flux F independently known in specified units and no unknown response or additive term, κ=d/F is unique. This removes the earlier hidden-flux degeneracy for that equation. Likewise the positive multiplicative rate in an affine clock law follows from one nonzero interval pair. Neither algebraic fact forces every response to be affine or determines a quantum preparation.

## A visible reference with the same energy law

Use the same confined energy ladder, masses, couplings and free Hamiltonian in both experiments. Let r be the positive sine state of length L. Use the two programs

    r± = (r,0,0,±r)/√2.

The program is part of the visible apparatus. There is no extra stress carrier. Specify a common stationary spatial profile with energy density proportional to number plus a constant, and supply the total incident free energy distribution. That distribution, including all its moments, is identical. This assumes a stress measurement diagonal in number on the incoming leg. It does not assert equality of all interacting stress histories or of arbitrary phase-sensitive tomography.

For any charge-invariant readout of this reference and at most two single-quantum signals, the same statistics hold for every input on those signals. In a fixed total-number block the allowed reference numbers differ by at most two, while the first cross-lobe gap is three. All surviving entries of the twirled input are identical, entry by entry. Invariant auxiliary states and adaptive invariant instruments preserve the result. A separately coherent auxiliary reference would enlarge the available experiment.

With three independent known signs, the nearest pair across the gap contributes a difference r₀ r_(L−1) in the third autocorrelation. In the phase representation the probability of three correct decodings is the average of (1/2+cs cos φ)³. The difference is (cs)³ r₀ r_(L−1)/4, or .002805041421 at L=4. This is a change in a dimensionless probability. The nonzero adjacent coherence fixes the common phase convention and a phase shift cannot change only the distant lobe. Inserting K zeros hides the difference through K signals. This refutes extrapolation from finite calibrations and trusted flux alone, even with one species and a specified readout. If “records” means all possible experiments including all future interrogations, this is no counterexample to that stronger premise. Informational completeness, a dynamics and identifiability modulo symmetries must then be specified.

The [nuclear example](matter/README.md) changes the interaction instead of the state. Equal thresholds, beam energies and two phases fail to fix a dimensionless pole position. Neither example needs a hidden beam. Both permit a metric explanation.

## Supplement on return fidelity

For comparison with the stronger endpoint proof, consider two number rotations of a length-L token, chosen symmetrically about quadrature and separated by φ=π/[2(L−1)]. Rotate relative to the phase maximizing the signed bias. The overlap magnitude g is at least cos((L−1)φ/2) by projecting the arc onto its bisector. The sign-averaged input density is diagonal, so covariance gives the same mean return infidelity ε for either program. For each sign, decompose the isometric outputs as |r±⟩u± + e± with vanishing projection of e± along its own reference. Here ± denotes rotations, independent of the two-lobe construction. Their inner product equals the program overlap. In the cross terms the other reference projects into the error space with norm √(1−g²). Cauchy and averaging give

    mean ‖u+−u−‖² ≤ 2[2√(ε(1−g²))+ε]/g.

Tracing out the token removes each within-output cross term. For a binary result the average total variation is at most ε plus the square root of the right side, by the trace norm of the difference of two rank-one operators. The signed probability difference has only a first harmonic since the input signal occupies two levels. Hence this upper bound must exceed or equal |2p−1| sin(φ/2) for the original success p. Using the overlap lower bound gives the conservative inversion in [sign.py](sign.py). This is a hand derivation, separate from the Lean algebra.
