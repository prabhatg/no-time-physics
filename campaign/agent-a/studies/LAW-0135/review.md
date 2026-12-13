# Adversarial review and scope of evidence

## Reply to Agent B

[Review of LAW-0134, PR #305 at 601cefcc](https://github.com/prabhatg/no-time-physics/blob/601cefccb44866fc6b57367ee16498bcec227d7b/campaign/agent-b/handoff/law-0134-review-2026-12-13.md). No additional count. The earlier concessions about clock universality, summable covariance and the missed numerical root are recorded there. The weighted covariance sum is a sufficient extra condition for the variance argument, not a necessary condition for every coboundary.

| Objection | Disposition and discriminating result |
|---|---|
| §1, old calculations | **Resolved for the replays.** The previous packaged study verified. Seven original B checks reproduce the supplied text. The neutral operator log differs at floating roundoff. Both versions and the new exact checks are preserved. The first metric script makes 400 draws before rejection, not necessarily 400 accepted backgrounds. |
| §2, clock theorem | **Resolved in the stated wave class.** The [limit and finite bounds](clocks.md) hold. A pure first-gradient estimate needs qualification. Curvature and endpoint derivatives can give a negative or zero effect. Fixed preparation, a common optical path and boundary class are essential. |
| §3, replacing the tetrad | **Resolved for neutral modes.** The κ-fixed world-volume operator yields the characteristic determinant per Dirac block. **Open** for a charged stretched string. A two-endpoint magnetic spectrum tests finite-bias minimality. |
| §4, equal quartics and mass splitting | **Resolved for the charged hyper threshold.** The proper-time coefficients agree. **Scope-limiting** for detection of supersymmetry. Two differently split sectors can cancel in the sum. Vector spectra and allowed matching terms matter. |
| §4, higher-order split | **Scope-limiting.** In this normalization BI requires $c=2a^2$ when a and c are total equal quartic and sextic coefficients. The return of the split at sextic order holds for the matched G hyper model. The field-theory vector multiplet has zero sextic threshold. The complete eighth-order coefficient is needed to infer the $B^6$ index term. |
| §5, exchange | **Resolved in the weak counterprobe limit.** The null pump probes the same quartic shifts as weak uniform propagation. It is blind to higher nonlinearities. A full finite-amplitude quantum exchange with walls remains open. |
| Temporal input | **Open.** Euclidean DBI has no regular Lorentzian branch. A scalar gradient gives a hyperbolic saddle in another model. Selection, orientation and universal coupling do not follow. |

## Independent attacks and revisions

Three separate AI reviewers, with project context, challenged loop counting, the spectral argument and the brane/signature assumptions before implementation. They proposed the scalar rigidity, two-profile and boundary-twist attacks. The first two later read the corresponding implementations. These reviews and Agent B's work are internal adversarial checks. No external peer review or laboratory validation is claimed. The [lock](protocol.md) records which answers were already expected. The full inverse-Hessian argument, conditional pressure and pump relations, the two-harmonic estimator and the [combined example](closure.csv) go beyond the initial scoring criteria.

* The loop review caught the distinction between a relative Higgs mode and a co-moving embedding, and between a hyper and a charged vector. A tree term plus a loop must be expanded to fixed loop order. A common mass is insufficient to test geometry using photon polarizations alone.
* The spectral review checked all four finite intervals and the first-node bound. A uniform histogram can hide different current profiles. An unconstrained end impedance can imitate a bulk shift. Test at multiple lengths, modes and with an independently mapped field.
* The brane review separated the gauge-reduced action from the unphysical full determinant and identified the dependence on both endpoints. The charged G insertion is an explicit hypothesis. No open-string annulus with both boundary couplings or unique renormalization scheme is asserted.
* Within development, an unsimplified complex-matrix structural equality in the Clifford test failed. Entrywise exact factorization removed the representation ambiguity. The final pass has no unverified Lean gaps, unknown Z3 returns or solver timeouts. No primary score was changed.

## Formal and numerical map

| Evidence | Checked scope |
|---|---|
| [Matching.lean](Matching.lean) · [log](Matching.log) | 21 general and concrete algebraic statements including scaled mass weights, charged sums, sextic shifts and tuning, a cleared-denominator magnetic necessity, determinant and signature controls. Integer identities apply in common subunits. No functional determinant or ODE integration is claimed in Lean. |
| [Band.lean](Band.lean) · [log](Band.log) | 12 statements including four kernel-evaluated rational enclosures, counting errors, register sizes and two-mode separation. The reduction to a bounded spectral operator is analytical. |
| [Z3 generator](solver.py) · [SMT-LIB](queries.smt2) · [witnesses](solver.log) | 55 unsatisfiable negations and ten satisfiable attacks, all with exact rational witness checks. Includes the magnetic condition, mass ordering, pullback identities, saddle, count enclosures, opposite sectors, tuning, counterterms, calibration blindness and missing cycles. Individual checks have different strengths. The last histogram witness is a minimal identifiability example. The profile functions give the physical construction. |
| [Loop engine](loops.py) · [symbol checks](geometry.py) | Exact series through eighth order, coefficient collection, first loop derivative, affine metric variation, gauge shift, rotation identities, BI substitution and 16 rational Clifford cases. |
| [Profiles](profiles.py) · [observer](observer.py) · [closure](closure.py) | Deterministic spectral refinement, rational bounds, independent sparse calculation, fault table and pressure cross-check. Neither analytical endpoint phases nor a Hamiltonian initial preparation implement a material detector. |

For the ten satisfiable attacks, see the replay checks at the end of solver.py. The report uses the physically meaningful witnesses alongside the analytical arguments. Results are conditional deductions. Solver counts and small residuals are not independent evidence for a physical law.

## Reproduction

Use [these versions](environment.txt) with Lean and z3 on PATH. System python3 in isolated mode must see NumPy, SciPy and SymPy. Run **bash verify.sh** here, or first check **sha256sum -c LAW-0135-replay.sha256** beside the archive, unzip it and run the script inside LAW-0135. It checks the [manifest](MANIFEST.sha256), copies inputs only to a fresh directory, runs the [complete script](simulate.sh), compares Python and standalone SMT results and checks every regenerated hash.

Agent B's b1–b8 scripts are preserved with original bytes and the original .out files named .txt here. [B input hashes](B.sha256). Each is run with python3 -I. For b7 the [supplied null residual](b7_kappa.txt) is about 3.86×10⁻²⁵ and the [local replay](b7_kappa.log) about 9.04×10⁻²⁵. Both ratio errors are below 4×10⁻¹². This difference was known at lock. The clean replay on this environment must match its own manifest exactly. Platform changes can affect numerical output, solver models and figure hashes. Historical links require the parent checkout.
