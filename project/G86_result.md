# G86 · A downstream commit can survive reflection

**A commit record can correctly register a downstream encounter and still give a false receipt for final transmission.** With the writer, commit contact, and reflector in one static Hamiltonian, the longer receiver held a commit while the carrier exited upstream on **82.43%** of reference launches and **83.67%** of held-out launches. The shorter two-mode line gave **9.93%** and **17.96%**. All percentages use the original launch as denominator.

## What the integrated apparatus changes

G85 supplied a feed after transmission. G86 puts the same inherited G84 locked writer on the carrier rail and lets a later local head–token contact perform the feed. A static barrier sits beyond that contact. The ready configuration has .30 energy at the source. A local exchange places .10 in a committed address and .20 in a second quantum mode that can travel away along the receiver. The Hamiltonian carries the two possibilities in a single conserved-excitation sector and admits the reverse exchange while the carrier and token overlap. The writer is left active on the returning carrier, so it can undo or modify its symbol even when the commit token is out of reach. Latch, reflector and receiver couplings are supplied. The modeled commit state represents whether the token left its source. It is distinct from the word left in the writer and from a valid final receipt.

| Reference packet at gate 180 | Short receiver | Longer receiver |
|---|---:|---:|
| No added barrier, reflected and committed | .000000935 | .000001017 |
| Barrier 2, reflected and committed | .051963 | .439244 |
| Barrier 8, reflected and committed | .099251 | .824269 |
| Barrier 8, reflected, committed and writer blank | .060893 | .519868 |

In the barrier-8 reference case, the total reflected mass scarcely changed between the two receivers (.942090 versus .941749). What changed was the chance that the commit remained available while the head recrossed. The longer receiver put the commit token at site 8 or beyond **and** left the head reflected in .269872 of original launches. These populations allow appreciable committed return despite a vanished writer symbol. The disabled-contact and writer-dark controls produced zero commits. A finite end of the receiver remains capable of returning an excitation at other delays. The comparisons certify only the stated audit windows.

## Same early reading, different late exit

The post-primary test moved the barrier from site 62 to site 140. At audit gate 90, the local commit probability was .879981043453083 without the barrier and .879981043453083 with barrier strength 8. At gate 230, adding the barrier changed the late joint reflected commit from approximately .000001017 to **.781415204**. The committed transmitted mass changed from .880000 to .050359. Thus the early deposit cannot serve as a reliable receipt of the late outcome across these two apparatus preparations. There was no intervening projection. The effective tight-binding equation has small precursor amplitudes. The reported early agreement is a finite-window numerical comparison.

## Numerical checks and the separate field benchmark

The real symmetric total Hamiltonian gives unitary evolution and conserves its expectation. An independent Chebyshev expansion reproduced the central finite state within 2.02×10⁻¹⁴. Across the main grid, norm and energy residuals stayed below 1.14×10⁻¹⁴ and 4.72×10⁻¹⁵. The independent isolated barrier check used the exact reflection probability V²/(V²+4 sin² k), obtained by matching the two tight-binding travelling waves across a single onsite potential. Its momentum-integrated result agreed with a finite packet to within 10⁻¹⁴ across the six isolated cases. [Group velocity and lead-current normalization](https://kwant-project.org/doc/1/reference/generated/kwant.physics.modes)

The original interval propagator violated the norm check, and the first repair exposed a matrix-shape error in the isolated barrier code. Both diagnostic paths and the original implementations are kept. The repair uses separate fixed-time exponentials and an explicit barrier matrix shape. A first fresh replay showed last-place differences below 10⁻¹⁴ in two numeric tables. Fixed seeds 860017 and 860018 control the internal sparse norm estimator. No physical outcomes were sampled and no threshold was changed. The two frozen primary predictions and all three separation controls passed.

In an independently specified held-source comparison, the armed-minus-disabled tides are **+5.54475×10⁻⁹** and **+8.06457×10⁻⁹** at the −24 and +24 probes. This assigned source uses the spatial onsite and hopping energy, the .30 ready or .10 address and .20 moving token contributions, and the support displacement required to balance the axial energy moment. The commanded support takes momentum from the derivative of that moment and debits its kinetic energy from internal rest energy. It does not feed back into the carrier Hamiltonian. Both arms have 3.30 of non-support energy and 100 of support energy. Static curvature computed by metric differences agrees with the analytic pair differences within 1×10⁻¹⁷. The field uses the supplied point-potential, geometric scale and action law on held versions of the t=180 distributions. It is not the field radiated during a carrier collision. [Carroll, static weak-field limit](https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll6.html)

## What remains open

A receiver that issues a distinct output acknowledgment after emission into the intended port could separate the local commit from a final receipt. Test it against a carrier that reaches the receiver and then returns, track any further resource required by the acknowledgment, and compare with a counterexample where the same finite record re-couples. G86 gives a bounded model of records and physical disturbance. It assumes the quantum dynamics, clock parameter, lengths, and weak-field gravity benchmark and uses no laboratory observations.
