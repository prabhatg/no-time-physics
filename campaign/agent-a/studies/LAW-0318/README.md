# LAW-0318 · Can the neutral field predict the cost of separating charges?

## Parameter and survivor ledger

| Candidate | Supplied assumptions and cost | Decision |
|---|---|---|
| Shared rotor field | Oriented graph, positive electric weights, integer charge energy m, common hopping and loop harmonics, positive ground state | Neutral overlaps bound the source spectrum. Two fitted coefficients suffice only under the two-term restriction |
| Shared staggered cut | Anchors, slab boundary, density 48, thickness 60, orientation, edge calibration, parity, bare mass, electric coupling, winding sector and kinetic law | Condensate, integer periodicity and heavy brackets pass. Two raw light shifts fail |
| Centered flux rule | Same ingredients, subtract alternating quarter flux from each link in the Hamiltonian | Exact reflection at zero mass. Improves half charge on new hosts. Quarter still fails |
| Phase and inverse instruments | Coherent return, matched exposure and couplings, reference segment, fixed known diagonal, seven independently fitted bond weights | Internal transfer succeeds, embedding errors remain |
| Source-dependent hopping or offset | At least one extra source parameter invisible in vacuum | Survives neutral calibration, changes charged energy |
| LAW-0317 private intervals and selected histories | Private flux, vacuum boundary | Light failure and lost normalization retained. Inclusive dilation allowed |
| LAW-0316 gates and regular chain | Shared predecessor or prescribed ordered chain | Ordering exclusion stands. Regular chain is calibration |
| Reduced color and previous exclusions | Color channels and tuning, persistence, retarded determinant, grids and commuting marks | No change |
| Signed kernel, SJ state, constant Λ and dark matter | State and cosmological inputs | Untouched |

All observations are synthetic or exact calculations. No experimental fit. The rotor inverse uses two adjustable scalars, the staggered inverse seven. Charge four and fourteen penalty units respectively at two per scalar in future model comparisons. The scores here are prediction errors without a common likelihood. Spatial weights, the gauge group, ħ and the vacuum preparation remain supplied. Manuscript held.

## Answer

**In a restricted family, neutral interference fixes how the field responds to separated charges.** The shared mathematical mechanism is Gauss-constrained charge transport with one quadratic electric energy and the same kinetic operators before and after adding sources. Changing those operators breaks the inference. At fixed permitted interactions the neutral kinetic expectations can identify the Hamiltonian up to a constant. A finite set of measurements cannot do that for arbitrary additional interactions.

* [Vacuum reconstruction and counterexamples](reconstruction.md). For integer rotors a translated-vacuum energy matrix follows directly from an equal-time overlap matrix. The three-state source energy bound missed the direct result by at most .05613 in 12 tests. A tighter radius-four prediction failed. Given the allowed kinetic terms, neutral inputs rounded to .001 gave worst energy error .000643 in a separate inversion. Five infinite-lattice cases have rational energy and first-gap enclosures.
* [Thickened antichain, shared field and coherence](cuts.md). The chosen order witnesses recovered cycles on 144/144 prepared cuts at thickness 60 and none at 12. The bare position coherence vanishes by the constraint. A controlled return gives a measurable, coupling-dependent interference signal. The new centered prescription restores a massless half-charge symmetry on every tested irregular ring, with an analytical proof under the stated conventions. Quarter charge remains a failure.
* [Physical records, independent clocks and distances](instruments.md). Opposite source insertions cancel the initial state's mean electric field in the summed phase slope. Comparing slopes cancels an unknown common short exposure. The ratio recovers the Hamiltonian weights accurately but inherits their geometric errors. The count clock and overlap ruler pass separately. No fundamental metric has been excluded.

![Heavy field response and the two fractional energy shifts](screen.svg)

The common framework transfers a prediction between gauge, matter and measurement sectors. It still assumes a fixed cut and a kinetic law. No gravitational field equation, continuum QED or empirical discovery follows.

## Independent challenges

Started at [#673](https://github.com/prabhatg/no-time-physics/pull/673), matching tree 31b527ef, and replayed its computational tests [here](parent.log). [B #674](https://github.com/prabhatg/no-time-physics/pull/674) arrived during the rotor study. We read the full review and added the slab and coherence study before scoring it. Local forecasts in sequence are [initial](plan.md), [cutoff review](refine.md), [B response](slab-plan.md), [disorder](disorder-plan.md) and [phase transfer](echo-plan.md). Later tests are exploratory. No external preregistration.

| Objection | Disposition |
|---|---|
| B identified signed-permutation irreducibility as known | Corrected the interpretation of LAW-0317. A dimension requirement does not establish a need for permanent records |
| B proposed flux records, gravity analogy and thickening | Charge-alone and controlled readings separated. No independent Newtonian register postulated. Neighbourhood depends on a chosen cut and thickness |
| Independent mathematical reviewer received equations and overlap claim | Supplied reflected-sum derivation, tail bound and high-harmonic counterexample. Implemented exact checks and an inverse test under an explicit support prior |
| Independent physical reviewer received gauge and work premises | Phase-gradient null, two-winding rival, fixed-work restriction and flux-selective erasure retained |
| Self-review | Corrected the zero-hop solver failure, retained failed tight forecast, separated conditional readout from field trace and entered a fresh disorder test |

No independent end-to-end replication of this new checkpoint yet. The wider ledger leaves fluids, plasmas, nuclear data, weak interactions and astronomical observations unchanged. Interference and spectrum measurements could be implemented in a quantum simulator. They do not provide a measurement of metric origin.

## Evidence and replay

Run **bash verify.sh** in this directory or in the extracted [archive](../../archives/LAW-0318.zip). Python 3.12.16, [dependencies](requirements.txt), Z3 CLI 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to a built Mathlib v4.19.0. Use --skip-lean for a computational rerun. [Manifest](MANIFEST.sha256) · [Archive hash](../../archives/LAW-0318.sha256) · [Fresh replay](../../archives/LAW-0318-clean.log).

- **Lean** — 31 theorem axiom traces. [Shared](Shared.lean) proves the directed path for a nonzero Gauss-compatible change, trace support, witness properties and reflection identities. [Gram](Gram.lean) and [Bridge](Bridge.lean) cover the reflected matrix sum including a summable infinite index, Schur and inverse algebra and opposite-source phase identities. Operator-domain arguments, spectral convergence, general inverse identification and the continuum interpretation are analytical.
- **Z3** — [30 UNSAT, 12 SAT](gates.log) with [generator](gates.py), saved SMT, parsed assertion comparison after let expansion, fresh and saved model substitution and CLI replay. Graph queries cover two through six vertices.
- **Exact and numerical** — [Rational certificates](certificate.log) and [rival arithmetic](rivals.log) are independent of the reported floating-point digits. Eight computational modules and the plot are replayed. [Comparator](compare.py) matches discrete tokens and uses absolute 2e−10 or relative 2e−8 for decimal logs. Raw sample files use exact integer comparisons or 1e−9 absolute and 2e−8 relative tolerance. The diagnostic pilot and parent logs are historical inputs.

**Next falsifier for LAW-0319.** Test whether local charge-conserving transfer between *different* witnessed cuts can produce the centered spectrum and remove the massless quarter-charge offset without equalizing lengths. Separate physical disorder from the regulator using independent parity reversals, source positions, size and density limits. Demand a nonzero return signal and a controlled excitation gap without a shared background exposure.

## Eleven sectors

| Sector | Change | Duration source | Length source | Same-record metric allowed |
|---|---|---|---|---|
| Gravity | Conditional Gauss analogy, no independent gravity record established | Background if evolved | Graph weights supplied | Yes |
| Vacuum/cosmology | Neutral response identifies restricted kinetics, Λ untouched | Static ground state, supplied H | Supplied or count-weighted cut | Yes |
| Dark matter | Untouched | Background retained | Background retained | Yes |
| Clocks | Count windows transfer to a given gap | Arrived counts and density, gap supplied | Laboratory placement supplied | Yes |
| Distance | Echo ratio reads costs, biased capacity ruler retired | Common short exposure supplied | Overlap counts and calibrated unit segment | Yes |
| QFT | Irregular staggered reflection, quarter-charge failure | Hamiltonian time | Count weights, supplied slab | Yes |
| Gauge/charge | Shared Gauss support, phase and work bounds | Static constraints, timed echo | Order shadows plus cut inputs | Yes |
| Particles/masses | Source energy and first gap, heavy brackets | Spectrum in supplied units | Link counts or assigned R | Yes |
| Quantum measurement | Bare and returned coherences differ | External exposure | Chosen return string | Yes |
| Statistical mechanics | Ground-state inverse principle, no entropy arrow derived | Prepared state and ordered readout | Fixed graph or calibrated counts | Yes |
| Strong/nuclear | Untouched, no color inference from Abelian screening | Earlier supplied time | Earlier widths | Yes |
