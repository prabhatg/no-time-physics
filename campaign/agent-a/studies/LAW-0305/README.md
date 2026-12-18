# LAW-0305 · Can growing causal orders retain entanglement?

## Parameter ledger

| Mechanism | Calibration or added inputs | Decision |
|---|---|---|
| Signed kernel, exact continuum | D,c,U inherited. r=4 here, +2 if fitted | Exclusion in 303–304 stands |
| Signed low-energy response | Endpoint fixed by first timelike sign switch, specified subtraction | Analytic flat coefficients calculable. Curvature coupling independent |
| Global SJ state | Entire order and exterior boundary | Positive, can entangle, fails consistency under changes of the exterior |
| Local Weyl rank | Count plus frame and mass-to-spatial cutoff convention. Price one discretionary scale (+2 if tuned) | All 84 nonempty tests violate within-region spacelike support |
| Past-factor Gaussian | One isolated-link calibration, no rank cut | Consistent and correlated but separable in spacelike labs |
| Conserved physical output modes | Extra source labels, phase, squeezed preparation and splitting network. +2 if squeeze fitted | Finite entanglement at known cost. No microscopic derivation |
| Induced gravity and curved comparability rival | β or independent species weights, λ for curved rival, +2 each if fitted | G varies with region. Flat evidence cannot select the curved rule |
| Null pulses | Continuum dynamics, calibrated strength .04, γ=1 versus .5, +2 if γ fitted | Separated screen and volume predictions, no measured gravitational coupling |
| Spin(10) mirror | Hamiltonian, depth and g (+2) | No loss to zero with size in the auxiliary model |
| Gauged X to Z4 | Conditional hot history, coupling and scale (+4) | Existing Dirac window retained |
| Constant Λ, dark matter | Reference cosmology, inherited priors | No new likelihood or stable relic |

Penalties are two per fitted parameter at common likelihood. No data likelihood or posterior update. Keep the historical U reference, E prior and optional axion branch, four prior thresholds costing eight and the imposed 3 GeV pair excluded. No new experimental observation. Manuscript held.

## Decision

**The unlabelled-order rule has a specific conflict with entanglement.** Suppose one state is assigned covariantly to every finite order, restricts exactly to every past-closed suborder, has compatible local observables and permits arbitrary duplication of spacelike lab branches over their common past. Then the lab states admit symmetric extensions of every size. The Gaussian state is separable. Even two copies of one side suffice to force CHSH ≤ 2 for full setting-independent measurement probabilities. A theory can escape by restricting which extensions represent the same physical preparation. Ordinary no-signalling alone does not imply these assumptions.

1. [Proof, scope and escape](branches.md). Five events suffice to expose future dependence of a global state. For m common future receivers earlier log negativity is log(1+2m)/4. A finite source with fixed physical ports instead dilutes entanglement as more outputs share its excitation.
2. [Local laboratories and ranks](measurements.md). On 4,882 small order/lab cases the past factor has 1,376 nonzero mutual informations and zero resolved negative partial transposes. The SJ state has 2,443 negative partial transposes. All 48 larger pairs have commuting central variables. Their information survives without global truncation. All original four-bin equal-time attempts failed. Count-based local rank cuts still violate locality.
3. [Low-energy matching](effective.md). At r=4 the first two flat analytic corrections are −.32110325 and +.08115740. The positive slope excludes a positive heavy tail even after floating a constant, at fixed low spectrum. The flat kernel does not determine the curvature coupling.
4. [Energy, gravity and records](sources.md). Two preparations give the same final detector state and different conditional focusing. An order-only comparable-pair fraction changes at slope −2/525 in a null-pulse example. Endpoint conventions even change the sign of the count bias.

![Adding receivers to a global prescription and splitting physical modes](receivers.svg)

## Status across sectors

A fundamental metric reproducing the records remains possible in every row. The analogue preparations, branch copies and continuum pulses are distinct tests. No common microscopic derivation of their couplings has been achieved.

| Sector | Change | Duration | Length | Metric allowed |
|---|---|---|---|---|
| Gravity | Null focusing separates energy placement. G free | prescribed affine window and central proper time | screen records with supplied geometry | Yes |
| Vacuum and cosmology | Trace-blind curvature test, Λ ranking unchanged | external background | prescribed optical patch | Yes |
| Clocks | Fourth-root ratio changes sign of bias with endpoint rule | interval counts and calibrated gates | reference geometry | Yes |
| Distance | Screen radius and overlap tested separately | aligned external windows | screen counts or overlap with reference | Yes |
| QFT | Copy obstruction, flat analytic remainder | retarded order and externally fixed preparation | ℓ and chosen region | Yes |
| Gauge and charge | Maxwell transfer rival, charge constraint on copies | supplied pulse coordinates | field and boundary inputs | Yes |
| Particles and masses | Depth dependence of wrong corners | hopping reference | lattice and layer labels | Yes |
| Quantum measurement | CHSH restriction and finite-port test | ordered records, external phase and settings | lab membership supplied | Yes |
| Statistical mechanics | Mutual information with centers, entropy first law controls | no thermal clock derived | order regions with imposed spatial calibration | Yes |
| Strong and nuclear | No confinement or nuclear update | no lifetime derived | no nuclear length derived | Yes |
| Dark matter | No stable relic | no lifetime derived | imposed scales | Yes |

## Carried observational conditions

The [hot X calculation](../LAW-0300/signals.md) retains ΔN_eff=.14055 for a CMB-S4 comparison under the earlier Dirac-partner assumptions. Exact order-four charge forbids ordinary neutrinoless double beta decay on this branch. A string network and its formation history are required for pulsar timing or LISA amplitudes. No stable new particle follows from a positive two-point function. The continuum massless pole retains zero leading energy-dependent delay for Fermi, CTA and IceCube. No signed-order source timing or new vacuum amplitude is inferred.

| Breaking scale GeV | Coupling | Minimum bath GeV | Decoupling GeV | Critical Gμ |
|---:|---:|---:|---:|---:|
| 10¹¹ | .1 | 1.05 × 10⁹ | 5.11 × 10⁸ | 2.11 × 10⁻¹⁶ |
| 10¹³ | .1 | 3.16 × 10¹¹ | 2.06 × 10¹¹ | 2.11 × 10⁻¹² |
| 10¹⁴ | .1 | 4.35 × 10¹² | 2.86 × 10¹² | 2.11 × 10⁻¹⁰ |
| 10¹⁴ | .03 | 1.62 × 10¹² | 1.02 × 10¹² | 2.11 × 10⁻¹⁰ |

## Audit and reproduction

Parent [#646](https://github.com/prabhatg/no-time-physics/pull/646) replayed, including separate Lean compilation. Initial review [#644](https://github.com/prabhatg/no-time-physics/pull/644) was current when the [forecast](forecast.md) was frozen. [Mask follow-up](extra.md), [port transfer](transfer.md) and [optical discriminator](order-plan.md) are separate. [Agent B #647](https://github.com/prabhatg/no-time-physics/pull/647) arrived after the initial calculations and confirmed the two parent studies, including Agent A's earlier monotonicity correction. [Additional forecast](review-plan.md) preceded its new tests.

An independent reviewer in this session challenged the branch argument and supplied the spectator limit, cyclic incidence bound, empirical-mean extension and a capacity-limited rival. We corrected the distinction between exclusive sides and downsets, and separated covariance constraints from full CHSH probabilities. External Agent B review of this new study remains open. The connected large-separation continuum limit, physical realization of admissible branches, exact interacting mirror and an actual stress derivation remain unresolved.

* [30 Lean declarations](Copies.lean) prove relation and scalar steps, including transitivity of the labelled lift, past closure, quadratic-form limit, uncertainty, finite copy inequality, CHSH robustness, star and counterterm implications. The abstract operator-algebra argument, spectrum and geometric reductions are written mathematics. [Lean output](Copies.log) contains no admitted goals.
* [26 Z3 queries](gates.log) yield 17 UNSAT and 9 SAT within their listed real algebraic domains. [Arb](effective.log) and [exact fractions](optical.log) certify the reported integrals or bounds conditional on the reductions. Finite diagonalizations, growth comparisons, pulse integrations and Monte Carlo results are numerical.
* Run **bash verify.sh** in the extracted study with Python 3.12.16, [dependencies](requirements.txt), g++ 14.2, Z3 4.15.4, Lean and Mathlib 4.19.0, and MATHLIB_ROOT pointing to the built library. The --skip-lean option uses the recorded proof output. The replay uses one BLAS thread and compares formatted numerical logs in this environment. Different BLAS implementations can move small eigenvalues or final printed digits. The archive includes generator seeds, parent inputs, outputs, projection failures, hashes and an SVG. The parent mirror source is included for provenance, with its matrix builder reused in detectors.py. The complete 303 run requires the 303 archive. Parent links require the repository.

## Next falsifier

Construct the admissible extension rule from local conserved flux and a finite source algebra. Test the same source with delayed choices between routing one pair and dividing its energy, while preserving all genuinely past records. Demand a Bell violation, exact spacelike commutation, conserved stress including unused ports, and independently calibrated scalar and electromagnetic focusing. Use a nonzero-trace source to separate the Rφ² completions. A classical label specifying which labs should agree is a rival to eliminate.
