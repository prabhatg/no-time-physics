# LAW-0499 · Can an energy-conserving interaction make its own clock?

| Sector | What changed and how to test it | Time and space inputs |
|---|---|---|
| Gravity | No source equation. Compare two co-located resonances under a common redshift, then change height and reverse the paths. | Field, height and propagation supplied |
| Vacuum and cosmology | No preferred boundary state derived. Test whether reversing incoming and outgoing conditions reverses the proposed record arrow. | Cosmological boundary and geometry supplied |
| Dark matter | Unobserved records can reduce coherence. A missing-energy tag can challenge an invisible-channel explanation. No mass prediction. | Spectral scale, supports and geometry supplied |
| Clocks | Two resonant modes record the number of energy transfers modulo d. Change loop phase and read both ports. | Count recorded, seconds absent, static junction order supplied |
| Distance | A storage loop can mimic a route. Compare momentum response while varying storage at fixed total phase. | No derived length. Route and orientation supplied |
| QFT | A two-pole stationary scattering calculation reproduces a decay response. Test energy profiles away from line center. | Spectral generator and scattering channels supplied |
| Gauge and charge | Exchange is block diagonal in conserved charges. Reverse field and measure both signed quadratures. No gauge coupling derived. | Field and apparatus axes supplied |
| Particles and masses | Width to splitting ratios connect different experiments. Compare heavy and light flavor pairs with measured parity. | Masses, widths and flight geometry supplied |
| Nuclear and strong | Four integrated neutral-meson results constrain a common exit probability weakly. Test a pure odd strange-meson pair. | Integrated tags, external frequency and lifetime calibration |
| Quantum measurement | Empty reference levels bound false clock signals. Measure the populations before a differential phase. | Internal comparison, supplied analysis phases and energy gaps |
| Statistical mechanics | Finite record capacity gives wrapping or reset. Measure repeated-use degradation while closing the work ledger. | Order from prepared records, reset resources and bath supplied |
| Condensed matter, fluids and plasma | Dot and trapped-ion X-ray data expose the first-exit ambiguity. Measure a second gap with the same apparatus. | Splitting, aperture, material and laboratory calibration supplied |

**Answer.** A stationary energy-conserving interaction can convert a definite excitation into a shared phase reference and a record of exchange. It cannot generate a changing global state from a fixed total-energy eigenstate. Both the phase and the record can be described by ordinary scattering. All rows still admit fundamental time and distance. No evidence yet that a clock, metric or new force is fundamental or emergent.

![Data from nitrogen X-rays and a proposed comparison of three clock models](test.svg)

## What survived the tests

1. **[A physical counter](model.md).** With one excitation and two modes, reversing the order of two charge-preserving operations leaves a signed joint response. The ideal model gives 7/9 and −1 at two settings with identical splitter strengths. In a finite loop the record is a remainder. Inferring a unique history would be wrong.
2. **[An experimental safeguard](swap.md).** A conventional exchange can imitate the matched response in LAW-0498 by putting at least 13.80% probability on the nominally empty levels of the split reference. Verify the population before interpreting the signal. Global time asymmetry gained per use is zero.
3. **[Data](data.md).** The fixed fair hypothesis gives a poor calibrated description of nitrogen X-ray ratios. Moving the first phase by half a step removes the discrepancy. Four neutral-meson comparisons lack power, and the dot data report a projection without the necessary phase. No discovery claim.
4. **[Next discriminator](harmonics.md).** At first visibility .4472 three rules predict .3333, .2425 or .1376 at double splitting. These are proposed measurements. A deterministic shift of the initial phase cannot change them. The old two-path interpretation still has timed rivals.

## Review and literature trail

Checked [#1051](https://github.com/prabhatg/no-time-physics/pull/1051) before starting. [#1050](https://github.com/prabhatg/no-time-physics/pull/1050) was then B's latest review. Replayed the LAW-0498 archive, all ten logs and the figure. [The gate](gate.md) was committed before scoring. B's [#1052](https://github.com/prabhatg/no-time-physics/pull/1052) appeared during the work. Replayed its 3,000-reference check and added the missing asymmetry and conservation literature. B's [revised prompt](https://github.com/prabhatg/no-time-physics/pull/1053) separates the two questions. Track A gives zero global gain. For Track B the [projection theorem](projection.md) yields five conditional corollaries, each retaining its physical hypotheses. B has not reviewed this new checkpoint.

Reviewed the live evidence sequence and focused on finite references (0082, 0108, 0111–0118), joint phase and superselection (0486, 0488), event order and rates (0490–0493), routing and coherent records (0494–0496), explicit controllers (0497) and finite reference spectra (0498). The new issue is whether a reference can be *made*, and what independent data distinguish a finished record from a sequence of updates. Prior limits on specific arrangements are retained.

Related work includes [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885), [Smith and Ahmadi on interacting clocks](https://quantum-journal.org/papers/q-2019-07-08-160/), [2026 comparison of relational clock approaches](https://arxiv.org/abs/2610.40791), [stationary scattering delays](https://doi.org/10.1103/j5q3-4qww) and [2026 autonomous precision proposals](https://arxiv.org/abs/2604.22704). Conditional state evolution, a phase derivative across an energy family and the precision of a driven or dissipative clock answer different questions. Here the input is a stationary scattering problem and the observer reads final correlations only. See [asymmetry references](swap.md) and [absolute differences](harmonics.md). No priority is claimed for standard clock, scattering or distribution identities.

**Independent attacks.** The reviewers received the initial gate. The [theory audit](theory-audit.md) exhibited an ordinary lossless two-port rival and a static random phase alternative, matching integrated records without the claimed counter. The [meson audit](meson-audit.md) excluded a circular strange-meson test. The [dot audit](dot-audit.md) showed why a single Bell projection is inadequate. The lead added the finite return junction, the population bound, X-ray extraction and gap test. They have numerical and partial formal checks, with external review pending. The static-rival objection remains decisive against an inference of emergence.

**Ledger.** Time order is conditional on directed routing, durations in seconds are imported through widths, and a physical distance is absent. Angles and dimension are inputs. In the binary demonstration the design fixes d=2, ℓ=1, s=1/2, and scans one phase. The strong phenomenology fixes one universal probability and one initial offset, then imports each splitting-to-width ratio. No fundamental dimensionless number has been derived. The phase shifts, state space, couplings, preparation, apparatus and charge representation are supplied. No change to the manuscript or canonical T/G allocation.

## Verification

[Lean source](Work.lean), [axiom record](Work.log) and [initial 50-proof run](https://github.com/prabhatg/no-time-physics/actions/runs/52833213327) with Lean and Mathlib 4.19.0. The [branch workflow](https://github.com/prabhatg/no-time-physics/actions/workflows/law-0499-check.yml) checks the expanded proof and archive together. The 61 declarations include blockProduct, marginalZero, populationBound, stationaryFlux, memoryRevival, memoryDark, ledger, pair, circle, realFloor, oddPair, anchor and twoGap. The initial proof needed the explicit strict inequality from ≤ and ≠. The expanded score proof also needed multiplication by the positive information before linear arithmetic. The Hilbert-space construction, infinite-series classification, causal interpretation and measurements are analytical or numerical. Lean does not certify them.

[Z3](checks.py) · [results](checks.log) · 28 unsatisfiable challenges and 23 satisfiable witnesses on reduced real and integer equations. Use python3 checks.py --queries to print SMT-LIB. The detailed analyses link seven scripts and logs, including [independent theory code](theorycheck.py) and [log](theorycheck.log). Rebuild the [figure](figure.py) with Python 3.12. The figure uses digitized Togawa et al. measurements, with theoretical curves calculated here.

[Archive](../../archives/LAW-0499.zip) · [SHA-256](../../archives/LAW-0499.sha256) · [clean replay](../../archives/LAW-0499-clean.log) · [manifest](MANIFEST.sha256). Run **bash verify.sh --skip-lean** in the extracted folder with Python standard library and libz3.so.4. Local versions 3.12.16 and 4.13.3.0. For full replay use **bash verify.sh** in the pinned Mathlib environment. [Review request and LAW-0500 handoff](../../LAW-0499-handoff.md).
