# LAW-0312 · Can the same charged hop produce a string and break it?

## Parameter and survivor ledger

No fit to physical constants or observations. Charge +2 per adjusted scalar wherever a common likelihood exists. The inputs below are fixed trials or structural choices. There is no common likelihood or ranking score. Manuscript held.

| Model | Independent inputs or inherited assumptions | Result |
|---|---|---|
| 311 finite-memory rows | Six inputs including tension, strip width, point, center and reset rates and mixture, plus direction | Rotation changes octet mean by 297× |
| Fundamental fermion | SU(3), two 309 channels, conjugate doubling, anti-Hermitian kinetic rule, one mass in hop units, unit or rank weights, Haar prior | Positive weight, signed loops, no resolved string onset |
| Adjoint determinant | Representation, center-invariant action | Exact zero on a singly traversed unprotected edge |
| Diamond actions | Selected faces, strength, boundary paths | 311 obstruction retained for those paths |
| Fundamental vector | Fixed norm, Haar prior, one alignment κ | Exact screening from first hop, degenerate higher rates |
| Signed kernel | r=4, fixed layers and log dressing, density, external gravity, new Gaussian penalty t | Alternating flux preference on isolated arms |
| SJ state | Full host, spectral rule, one planted source, action and full future reader | Predetermined drive can attain η=1 |
| Symmetric rectangle prescription | Tension and correlation length, supplied sides and heat plus center ansatz | Cannot be assembled on a common field |
| Crossed Brownian lines | Correlation length, slope scale and split, axes and center process | Common links, loses ≥95% of triplet slope at stated short-ratio tolerance |
| Constant Λ and dark matter | Independent cosmological constant, history and inherited matter assumptions | Untouched |

## Decision

**No tested matter rule produced an intermediate confining string followed by mass-controlled breaking in all three representations.** This matters for unification because the same order that carries signaling must also support a common gauge field for mutually overlapping experiments. Matching three static forces separately is too weak.

![Sign of the balanced triplet and violation of the subdivision inequality](screen.svg)

* **[Charged matter](matter.md).** Lean verifies the triangular determinant and local center obstructions. A paired two-way determinant built from the 309 chiral cover prescription induces flux without a supplied row. Exact phase and SU(3) integration gives a parity selection rule and alternating balanced triplet. On 874 small orders with overlapping cycles included, 642 nontrivial Abelian loop means are negative. A fundamental scalar repairs positivity and equates each perimeter energy to twice the independently computed open-line mass. It screens immediately and forces $8W_8=6W_6$ on every simple loop. None of the three breaking distances in event counts was fitted or obtained. A zero-width intermediate regime is a failure of the proposed explanation.
* **[A joint gauge-field test](gluing.md).** A symmetric model has positive rectangle spectra in both directions and the desired static pure-gauge force limits. An inequality linking full and half loops nevertheless excludes it. Three representations already suffice in a weak-tension window. A rival with genuine common links survives subdivision at the cost of changing the fundamental force. These are tests of particular prescriptions, not a general impossibility theorem for confinement.
* **[Same signed response and causal source](records.md).** Penalizing the charged 302 scalar has the wrong parity dependence. A drive planted before the future exists can saturate the linear readout bound when the detector uses the entire future. The detector and state still require the host. Uniform and selective losses separate count time from overlap length. No observation here excludes a fundamental metric that generates the same records.

## Benchmark, review and next experiment

[Agent B #660](https://github.com/prabhatg/no-time-physics/pull/660) was latest at kickoff. [311 replay](parent.log) used the archived heavy results. [B #662](https://github.com/prabhatg/no-time-physics/pull/662) arrived during work and reviewed [#661](https://github.com/prabhatg/no-time-physics/pull/661). Its corrected physical target supersedes the first pure-gauge forecast. B has not reviewed these results. The two side tests are rotation/strip dependence and predetermined readout. The new gluing and matter proposals address the central gauge question.

The short ratios 9/4 and 5/2 come generically from the quadratic Casimir for small central-distribution jumps. Large-distance triality behavior is a pure-gauge comparison, as in [Bali on Casimir scaling](https://arxiv.org/abs/hep-lat/0006022). With dynamical fundamental matter the triplet can also break. [Bali et al.](https://arxiv.org/abs/hep-lat/0505012) observed a crossing near 1.25 fm in their two-flavor setup at one sea mass and lattice spacing. It is a benchmark with its own calibration. No edge-to-fm conversion is inferred.

**Independent challenges before publication.** The mathematical reviewer proposed the correlated-line rival, the bounded-spectrum obstruction and the independent center compensation test. The physical reviewer identified the Gaussian preparation cost, derived the all-length signed-arm sign and bound, and distinguished the pure gauge and dynamical targets. The additional full-versus-half inequalities were developed here and checked against exact character arithmetic and controls. The initial fourth-degree coefficient was wrong. The frozen forecast and Z3 counterexample remain available. The control plan records the corrected dimer boundary. These internal challenges are distinct from B's review of the parent.

**Next falsifier for LAW-0313.** Couple several independent fundamental orientations at each event, with fluctuating relative inner products. Fixing one vector by gauge choice exhausted the scalar model's internal data. With two vectors a gauge-invariant relative angle remains. Test whether its dynamics can generate a nonfactorizing interior contribution at fixed boundary perimeter. Require common-link subdivision, positive transfer and independently measured open channels before quoting a breaking length. On a lattice, compare a flux-tube operator and screened-pair operators in one correlation matrix. Compare the unmixed energy crossing and the minimum avoided gap with twice the lightest compatible static-light, gluelump or composite screening energy in a common subtraction scheme. Vary sea mass and compare all three channels without retuning offsets. This can reject immediate screening and test whether any relation between the offsets survives.

## Reproduction

[Initial forecast](forecast.md) · [Joint rival](joint-plan.md) · [Sampling](sampling.md) · [Fourth moment](glue-plan.md) · [Three channels](three-plan.md) · [Response to B](review-plan.md) · [Controls](control.md). Sequential commitments are local study records, not external preregistration. Generators contain the complete deterministic grids or seeds. The reports identify analytical results separately from formal proofs, exact sums, interval checks and numerical samples.

Run **bash verify.sh** in the extracted directory with Python 3.12.16, [dependencies](requirements.txt), g++ C++17, Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Optional --skip-lean omits recompilation. [Lean](Screen.lean) · [15 axiom reports](Screen.log) · [Z3](gates.py) · [31 UNSAT and 8 SAT](gates.log) · [Cross-checks](audit.log) · [Figure](figure.py). The proofs concern the stated algebra. The field limit, representation integrals, joint-measure argument and detector physics have separate analytical derivations. All 39 SMT files replay with the CLI. [Comparator](compare.py) keeps literal integer and rational fields and allows decimal tolerance 2×10⁻¹⁰ absolute or 2×10⁻⁸ relative. Generator assertions and exact sign checks are decisive for tiny effects. [Manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0312.zip) · [Digest](../../archives/LAW-0312.sha256) · [Clean replay](../../archives/LAW-0312-clean.log)

## Eleven sectors and emergence

All order models are conditional on a supplied host or ensemble. No equation derived here evolves a metric from stress, sets Newton's constant, unifies the gauge groups or fixes the count scale. Electromagnetism has only a U(1) loop control. Weak interactions, condensed matter, fluid and plasma dynamics and astrophysical applications are untouched. Their material, transport and expansion scales remain inputs. No new test for those unchanged dynamics is claimed.

| Sector | Change and discriminator | Duration source | Length source | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Signed flux sensitivity bounded. Stress and backreaction unchanged | order and supplied density | supplied cone and density | Yes |
| Vacuum/cosmology | Full-host state used. Λ unchanged | host and expansion input | background geometry | Yes |
| Dark matter | Unchanged | thermal history input | cosmological input | Yes |
| Clocks | Uniform loss halves count time in the stated trial | records plus density | background diamond | Yes |
| Distance | Selective loss biases overlap ruler | aligned count windows | shared records plus chart and calibration | Yes |
| QFT | Paired determinant positive. Signed Wilson transfer can fail | ordered hops, Euclidean transfer supplied | rank gaps or cover counts | Yes |
| Gauge/charge | Local center zero and new subdivision test | no duration in link integrals | paths from order, rectangle widths supplied | Yes |
| Particles/masses | Open-line attenuation derived for chosen bare m or κ. Spectrum unchanged | hop counts, scale supplied | path records, absolute scale supplied | Yes |
| Quantum measurement | Fixed tip source saturates with full future. Restrict receiver next | causal records, host state supplied | host region supplied | Yes |
| Statistical mechanics | Exact scalar factorization. Check extra site orientations | no physical duration in equilibrium | graph counts or external correlation length | Yes |
| Strong/nuclear | Immediate screening or signed loops. No breaking length or nuclear prediction | hop counts, strip time supplied | perimeter counts, physical separation supplied | Yes |
