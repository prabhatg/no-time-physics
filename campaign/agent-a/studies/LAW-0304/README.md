# LAW-0304 · Can the same causal order fix a positive state and Newton's constant?

## Parameter and decision ledger

| Model | Supplied choices and possible fit cost | Outcome |
|---|---|---|
| Signed 3,−4 rule and Sorkin–Johnston state | 4D Poisson geometry, ℓ, retarded rule, D,c,U and state prescription. r remains one parameter (+2) | Positive finite covariance. No positive continuum mass measure with the inherited subtraction even inside the proposed band |
| Entropy and action | Rest frame, double projection, mode-count convention, area calibration and free β (+2 if fitted) | Cutoff and subregion dependence. No determination of r or G |
| Bare link, positive continuum, comparability rival | Bare excluded by 302, continuum has an explicit null term, curved rival λ costs +2 | Preserve the 303 spectral obstruction and curvature ambiguity |
| Spin(10) mirror | External Hamiltonian, depth, reference, g (+2) | Detector ambiguity resolved for two witnesses. Full interacting gap open |
| Gauged X broken to Z4 | Breaking scale and coupling (+4), hot history conditional | Dirac and double-beta rule unchanged |
| Vacuum and dark matter | Constant Λ reference, prior and optional axion branch retained | No new likelihood or stable relic |

Use +2 per fitted degree at common likelihood only. Preserve U, E and optional A branches, four inherited fitted thresholds (+8) and the prior rejection of the imposed 3 GeV pair. No posterior for r is justified. With an uninformative likelihood the posterior would simply inherit the chosen prior. No observational data were added. The manuscript stays on hold.

## Verdict

[Agent B's earlier review](https://github.com/prabhatg/no-time-physics/pull/643) and [the newer proposal](https://github.com/prabhatg/no-time-physics/pull/644) were read before this study. The previously prepared [LAW-0303](../LAW-0303/README.md) already covered inversion and its own forecast. This checkpoint continues [#645](https://github.com/prabhatg/no-time-physics/pull/645). The proposed common mechanism assigns matter response G, state Pos(i(G−Gᵀ)), and inverse curvature to one order. The transfer test fails in three different ways.

1. **[Inside the band](spectrum.md).** Arb verifies the two old individual crossings. Yet a positive continuum mass spectrum demands a nondecreasing normalized response. It decreases between 1/4 and 1 in squared momentum units of ℓ for every r≥1. At fixed contact the best possible maximum error at these points exceeds .021. A separate dispersion test ties soft spacelike and timelike measurements together.
2. **[State and entropy](state.md).** All 90 finite states obey the commutator to numerical precision. An invariant band still allows every null frequency. Adding a spatial rank prescription gives a 6.17% held-out area error for one fixed fraction, but doubling ranks takes the G proxy from 71.1 to 24.7 in ℓ². A four-event order proves a global projection can both create a spacelike commutator and erase local entropy.
3. **[Curvature](gravity.md).** The homogeneous signed response at r=4, Hℓk=1 stays inside the inverse stability disk, yet the static curvature ratio is only .4212. The first variation still needs dynamics for the order and stress.

![Mode selection and entropy](entropy.svg)

[Clock, ruler, mirror and observational controls](records.md) · [Raw state data](sj.log) · [Summaries](summary.log) · [Protocol](forecast.md) · [Pre-run extension](extension.md)

## Sector audit

A fundamental metric with the same record statistics remains possible in every row. Causal order, clock duration, the stipulated time coordinate and an arrow of time are separate. No absolute calibration follows from the state. The dimensionless invariant sign scale follows from the assumed mean rule. Neither spatial rank nor β follows from counts.

| Sector | Change | Duration source | Length source | Metric rival |
|---|---|---|---|---|
| Gravity | η fails transfer, strong-curvature bound | prescribed expansion and order | supplied ℓ, embedded area | Yes |
| Vacuum and cosmology | de Sitter response tested, Λ score unchanged | background Hubble time | horizon supplied | Yes |
| Clocks | independent loss ratio .8410 | tagged counts in supplied gates | reference diamond given | Yes |
| Distance | common tags survive random loss, biased loss breaks ruler | aligned time gates | overlap gives ratio, external T and speed | Yes |
| QFT | two-point spectral obstruction, finite positive state | retarded order, imposed frequency scale | ℓ, embedding for probes | Yes |
| Gauge and charge | no new dynamics | Hamiltonian time | lattice and reference paths | Yes |
| Particles and masses | deeper approximate mirror scan | hopping frequency reference | layer and momentum inputs | Yes |
| Quantum measurement | rank changes causal support, .05 detector splits witnesses | sample tags and external detector time | assigned masks and interface | Yes |
| Statistical mechanics | entropy depends on cut and location | no thermal time derived | joint area supplied | Yes |
| Strong and nuclear | no confinement result, double-beta rule unchanged | no lifetime derived | no nuclear ruler derived | Yes |
| Dark matter | no stable new species established | no lifetime derived | ℓk supplied | Yes |

## Adversarial review and replay

A separate reviewer in this session supplied the four-event counterexample, species rival, monotonicity check and slit-disk suggestion after seeing the proposed equations. The reviewer independently evaluated Bessel values numerically. The Arb implementation uses the inherited series. These attacks limit the claim, including when coarse area scaling looks successful. The extra divided differences, rank generalization and strong-curvature enclosure are exploratory. A contact-free contrast in [moment.log](moment.log) remained positive on its grid, so it gives no exclusion with a floating subtraction. The statistic is the Loewner quadratic form on (1,−1) at i/10 and i/10+.2. External review of this checkpoint is pending.

* **Lean** checks 18 algebraic implications in [Transfer.lean](Transfer.lean), including mass-mixture monotonicity, the UV implication, paired positive-part weights, rank leakage, the gravity matching equation and overlap injectivity. [Axiom output](Transfer.log) records the dependencies. It does not formalize the entire dispersion relation or gravitational argument.
* **Z3** replays [20 queries](gates.log), 12 UNSAT and 8 SAT. These include proposed exclusions, floating-contact and free-β rivals, rank constraints and detector checks. The rational witnesses are scoped to their stated equations. [Arb](band.log) certifies scalar bounds conditional on the analytical reductions. The continuum integrals, contour arguments and spectral identities use written proofs. Sampled states, FFT windings and the auxiliary mirror model are numerical.
* **Replay** with Python 3.12.16, [pinned packages](requirements.txt), g++ 14.2, Z3 4.15.4, Lean and Mathlib 4.19.0. Set MATHLIB_ROOT to the built Mathlib tree and put lean and z3 on PATH. Run **bash verify.sh** from the extracted study. The optional --skip-lean checks recorded declarations only. The finite-state rerun uses three processes, single-thread BLAS and absolute/relative tolerances 1e−8/1e−7. Other text comparisons use the recorded environment. The ZIP includes the parent chain totals and code with [hashes](inputs.sha256). Sibling references require the repository.

## Next discriminating experiment

Keep the raw commutator. Use two disjoint causally convex detector regions and compactly supported local smearings, with the detector scale fixed by one independently measured noise curve. Compare mutual information under increasing local resolution at fixed separation and outer boundary. Require vanishing cross-commutator, stable entropy differences and a common response to a held-out weak curvature perturbation. A finite separated observable may cancel local area terms, so also vary a calibrated matter source and test the modular first law before trying to infer G. Compete with an explicit null channel plus positive timelike tail and a separately priced contact shift. Preserve the interacting mirror question.
