# LAW-0311 · Which obstructions disappear in a larger laboratory?

## Parameter and survivor ledger

No data fit to fundamental constants. Where common likelihoods exist charge +2 per adjusted scalar, including structural cut choices if selected from data. The descriptive power fits each estimate C and p. They have no model-selection score here. The manuscript remains on hold.

| Model | Inputs retained or added | Outcome |
|---|---|---|
| Signed kernel | Density, r=4, two fixed layers, inherited U,D,c, flat chart, G and curvature coupling external | Gaussian negative weight falls rapidly. UV failure remains |
| Sorkin–Johnston state | Complete host, spectral prescription, rank or amplitude cut, source profile, action, readout region, noise | Uncut local commutator exact. Optimal encoding can require the future |
| Fermion cover and rank chains | Spin orientation, null chart, mass zero, pure gauge, smear basis, chain partition and window | Weak convergence differs from microscopic positivity and full operator agreement |
| Diamond records | Layer cutoff, flag overlap, storage, external alternatives and repetition budget | No gain from unrelated events |
| Strict and all-pairs Haar actions | U(1) or SU(3), choice of faces, β, path and fixed-area test | Fundamental Wilson mean goes to zero on the tested paths |
| Independent jumps A and B | Mark law, rate and orientation | Rejected as descriptions of strong-force ratios |
| Global row flag | Supplied strips, sharp jump p and mixture ε | Mimics ratios, fails cluster decomposition |
| Finite-memory rows | Scale σ₃, strip width Δ, point rate, center refresh, reset rate and reset mixture, stationary boundary state | Both ratio regimes and clustering. Preferred direction and reset law cost remain |
| Wilson mirrors, fluff, constant Λ, dark matter | [Prior inputs](../LAW-0310/README.md) including slab, bath and thermal history | Untouched |

## Decision

**Enlargement alone does not give a readable quantum record.** For one coherent binary drive of cost a on the signed field, the accessible fraction η of that cost depends on the laboratory. Vanishing optimal error is equivalent to ηa growing without bound. A source chosen using the future can attain η=1 on an odd active cut. A laboratory with the very same local response can lose almost all readable information to exterior degrees of freedom.

![Color force crossover and optimized quantum readout at two costs](scale.svg)

* **[Six scaling tests and uncertainties](scaling.md)**. The uncut commutator vanishes on spacelike supports. A Gaussian detector sees negative continuum weight of order exp(−1.510214644… S²)/S⁵, S=L/ℓ. A compact probe has a power bound. Smearing a fermion before testing positivity helps. Rebuilding positive chains agrees weakly while the full operator mismatch tends to one. Diamond-count records plateau.
* **[What a reader can recover](records.md)**. Forty signed-field samples, mean counts 128–2048. Informing the encoder of the host saturated the linear bound in all forty after cut selection. With a predetermined smooth source, median optimal linear error at fixed cost rose from .0245 to .0320. At logarithmic cost it fell from .00489 to .00200. These are different experiments.
* **[Why both diamond actions fail](loops.md)**. On 320 orders, exact sign witnesses force zero conditional mean at both couplings and indeed all couplings. The analytical extension shows a free edge with probability tending to one. This concerns the specified boundary paths and pure face measures. The signed matter response and its inverse can both see a missing pentagon.
* **[A color model that forgets](memory.md)**. One event-mark process preserves the calibrated fundamental rate, approaches intermediate octet and sextet force ratios of 9/4 and 5/2, then screens to 0 and 1 while forgetting distant marks. It predicts an offset relation with ratio 36 under fixed normalization. It is a supplied statistical model. It does not derive the strong interaction or unify the field and gravity dynamics.

## Audit and transfer

[Agent B #656](https://github.com/prabhatg/no-time-physics/pull/656) proposed the asymptotic test. [#658](https://github.com/prabhatg/no-time-physics/pull/658) was latest at kickoff. Replayed [310](parent.log). [B #660](https://github.com/prabhatg/no-time-physics/pull/660) arrived during the study and independently confirmed 310's census, numerical value, character ratios and strict moment. Its corrections on screening and the negligible Planck-scale signal are incorporated. Crossing counts alone do not prove the general impossibility of a gauge measure. Our new argument is restricted to the stated Haar class. B has not reviewed 311.

| Challenge | Disposition |
|---|---|
| Mathematical reviewer given signed kernel and SJ scaling task | Derived onset bounds, fixed-amplitude scaling and a replicated Weyl counterexample. Independently checked the later guard geometry and supplied the fixed-count conditioning argument |
| Physical reviewer given signed quantum measurement task | Supplied hidden-ancestor construction, source work objection and alternative purification. Generalized to arbitrary accessible real subspaces. No Hamiltonian cost derived |
| B asked for six power tests | [Original predictions](forecast.md), [probe choices](probes.md), [additional transfer choices](extension.md), [B extension](review-plan.md). Some exponents were specified after the primary samples, before new measurements. The observed Weyl fit cannot establish convergence |
| New tests motivated by outcomes | [Guard proof and failed row flag](crossover.md), then [forgetting process](memory-plan.md). Minimax bracket and high-count subfits are follow-ups. No claim of independent experimental confirmation |

For a simulator, first compare the same cover response in the two four-site extensions with matched source variance and a blinded port choice. Second randomize the free edge on the two-sided Wilson path and check the fundamental mean while monitoring the pentagon intensity. Third vary the clock tagging fraction and independently mask the overlap. Keep the full loss and phase-reference ledger. For lattice comparisons measure the two crossover widths and offsets at one fixed normalization, then rotate the rows. Quenched static potentials are distinct from forces in the presence of dynamical quarks. Atomic and optical simulators supply ω, phase and timing. Condensed-matter emulators should vary boundary access. Mechanics and waves require a boost test. Fluids and plasmas require separate collision and screening calibrations. Weak interactions, nuclear structure and astrophysical dynamics have no new derivation.

There is no worldline diffusion parameter here. The [Dowker–Henson–Sorkin estimate](https://arxiv.org/abs/gr-qc/0311055) uses an assumed heating sensitivity. The [Kaloper–Mattingly estimate](https://arxiv.org/abs/astro-ph/0607485) near 10⁻⁶¹ GeV³ applies to relic-neutrino diffusion. Applying it to charged particles needs a universal diffusion assumption. Neither supplies a direct bound on these mark rates. For a charged probe the missing test is momentum spread versus propagation with field and collision noise controlled.

## Verification

[Lean source](Readout.lean) and [axiom report](Readout.log) give 34 checked declarations. [Z3](gates.py) gives [29 UNSAT and 9 SAT](gates.log) on the stored scalar constraints. Witnesses include silence, hidden readers, blind and adapted sources, the Weyl zero-entry violation, phase conjugation, common and selective losses, and a nonzero plateau. SAT witnesses concern reduced equations. The probability limits, Gaussian state argument, spectral integrals and transfer generator are analytical. Arb certifies the indicated scalar reductions and integral enclosures. Conditional fits, seeded data and numerical checks are labeled in the linked reports. No theorem asserts a full quantum continuum limit.

Run **bash verify.sh** with Python 3.12.16, [requirements](requirements.txt), g++ with C++17, Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. The expensive suite was replayed from a separate fresh extraction of the exact [hashed inputs](heavy.sha256), including code and comparator. [Log](heavy-result.log). The final extracted ZIP replay uses --reuse-heavy to check those unchanged hashes and rerun the rest. Default verification repeats everything. Optional --skip-lean omits compilation. Decimal logs use [310 tolerances](compare.py), absolute 2×10⁻¹⁰ or relative 2×10⁻⁸. Arithmetic assertions run in the generators. The [figure](figure.py) uses memory.log rates and fits.log medians. [ZIP](../../archives/LAW-0311.zip) · [SHA256](../../archives/LAW-0311.sha256) · [Replay](../../archives/LAW-0311-clean.log)

**Next falsifier.** Remove the row direction and externally chosen reset law. Can charged matter itself mediate screening around uncovered cycles with the same response used for gravity? Test rotated and overlapping laboratories without future-dependent source design.

## Eleven sectors and emergence

No observable here distinguishes a fundamental metric with the same joint record statistics. Local records do distinguish different loss, access and mark laws.

| Sector | Change | Duration | Length | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Inverse sees pentagon flux through invariant intensity. Stress unresolved | order and calibrated chart | supplied cone and density | Yes |
| Vacuum/cosmology | SJ exterior sensitivity measured. Λ unchanged | supplied host | background diamond | Yes |
| Dark matter | Unchanged | thermal history input | cosmology input | Yes |
| Clocks | 4D count clock and loss test | counts plus density | external window | Yes |
| Distance | 4D overlap ruler and selective bias | aligned starts and count clock | overlap records plus metric conversion | Yes |
| QFT | Spectral suppression, leakage and weak positivity bounds | order, supplied probe window | smear scale or ranks | Yes |
| Gauge/charge | Both diamond actions miss asymptotic loop. Matter sees flux | ordered links | count paths, chart for area | Yes |
| Particles/masses | Free fermion negativity tested. Masses unchanged | prescribed null orientation | background displacements | Yes |
| Quantum measurement | Accessible cost criterion, exterior counterexample | order records and prepared drive | selected ports and host | Yes |
| Stat mech | Correlation decay after resets. No Hamiltonian derived | update counts, imposed row scale | rank separation, calibrated density | Yes |
| Strong/nuclear | Correlated color transfer screens. No nuclear prediction | supplied transfer direction | supplied width and tension | Yes |
