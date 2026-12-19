# LAW-0315 · Can vacuum persistence break the counted string?

## Parameter and survivor ledger

| Model | Supplied inputs and structural cost | Outcome |
|---|---|---|
| Persistence-weighted fundamental modes | ρ, m, activation f, thin center rule, rank pair, return route, flat subtraction, pair prefactor, particle/hole split | Weights change, wrong mass limits and rate. Proposed plateau fails |
| Unweighted retarded chains | ρ, m, f, realizer and path | Determinant one. Lower-route mixture survives only for that route |
| Equal closed histories | Unitary and normalized state | Exactly one |
| Differing histories, real Abelian faces | ρ, g, commutator, Gaussian preparation, curl, boundary, applied flux and work | Conserved response with a noise floor |
| Finite spin rival | One spin per event, negative-Y initialization and incidence kicks | Matches incoming two-point data, changes feedback |
| Classical Gaussian response | Same noise and gain as oscillator | Matches all tested Gaussian source statistics |
| LAW-0313 grids | Cell structure and couplings | Rotor boost failure retained. SU(3) heat boost unresolved |
| Commuting vortices | Common diagonal fields | Previous octet obstruction remains |
| LAW-0312 fermion and scalar, 311 rows | Rank mass or hopping, row parameters and direction | Earlier limitations unchanged |
| Signed response and SJ | Density, host, state and boundary | Growing point variance. Smeared variance depends on state |
| Constant Λ and dark matter | Independent cosmological inputs | Untouched |

Flat 1+1, signature (+,−), natural units. The color and Abelian constructions are separate tests of order-based feedback. None is fitted to data. A future shared likelihood would charge two units per adjustable scalar plus disclosure of structural choices. No cross-experiment likelihood ranking. Manuscript held.

## Result

**The test rejects this particular no-pair mechanism.** A gauge-invariant scattering model on the same directed relations as the matter chains supplies actual probabilities for creating pairs. Conditional survival changes the loop ensemble. It falls far short of the change needed to make a string break at the proposed threshold.

At density 8, width 8 and duration 0.5, a cap at twice the assumed charge mass needs rejection of at least **23.98%** of histories. The model rejects **0.81%** on average. The bound follows from the range of the center loop and holds even for independently chosen survival rules with that rejection budget. The calculated mean pair count in a uniform field is about 1/450 of the asymptotic Dirac benchmark per unit area. The measurement window is finite. Neither a physical static color energy nor an independently measured isolated-charge mass is available.

![Conditioned loop slopes and sensitivity of the point noise to preparation](screen.svg)

The left panel compares short-window log slopes with an unbroken prediction and the proposed cap. The right compares two preparations in the separate oscillator calculation. They have identical driven means.

* [Color calculation and two side checks](pairs.md). 4,608 hosts, 306 boost comparisons, no discrepancies beyond the stated diagnostic. Triplet and sextet keep their finite-window slope. The center-blind octet has no string to lose. Two gauge-invariant return routes on 4,096 paired orders differ by 0.53651 ± 0.00881. The damping gives no unique real gauge-action coefficient.
* [Conserving feedback comparison](response.md). A closed trace on equal histories is one. A derivative between different histories gives a retarded current. Face integration gives an exact oscillator circuit whose response fixes a lower bound on field noise. A competing spin circuit calibrated to the same incoming covariance and commutator expectation predicts gain −0.17590 versus −0.5 with eight common parents.
* [Clock, ruler and state cost](noise.md). For n uniformly ordered points in a two-dimensional diamond, the minimum mean point variance over allowed covariances grows in expectation as $\log n/(2\pi)$ for the specified bare algebra. Requiring preparation consistency with the causal past gives a stronger linear bound on star orders. Signed corner measurements cancel exterior fluctuations and separately estimate duration and overlap length. Of 2,048 hosts, 45 finite readouts failed feasibility.

**Unification status.** The common incidence matrix enters propagation, the response commutator, quantum noise and the clock/ruler records. The new constraint relates measurable feedback to the least noise allowed by that algebra. The color model still supplies its own scattering law, and no calculation identifies g with the color coupling, derives gravity or uniquely selects time-free dynamics. The mass depends on count duration in the free ensemble by the assumed chain weights and Poisson law. The dressed result changes with the route. The background metric simulation is an explicit identical-record rival in every sector.

## Adversarial review and scope

Started at [#667](https://github.com/prabhatg/no-time-physics/pull/667) after checking [#666](https://github.com/prabhatg/no-time-physics/pull/666) and the #665 follow-up. [Parent replay](parent.log) is separate. [Agent B #668](https://github.com/prabhatg/no-time-physics/pull/668) arrived during the oscillator work and was read before the color protocol and runs. B confirmed the lower-route mixture, record formulas and Z3 replay and skipped Lean. B's normalization objection is proved here. The proposed persistence and route tests changed the central comparison. B has not endorsed these new results.

| Pre-score challenge | Disposition |
|---|---|
| Independent physical reviewer received Gaussian equations and closure. Ward conservation alone need not fix the field | Shared-edge test passes. Opposite-face counterexample requires a boundary prescription |
| Independent mathematical reviewer received the response algebra. Gain does not fix the state | Congruence proved. Pure rival and distinct variances retained |
| Both critiques found classical mimicry and point-noise obstructions | Classical explanation survives. Chain, permutation and spectator arguments bound precision |
| B questioned diagonal weights, route invariance and identification of pair physics | Trace proved. Paired routes fail equality. Pair benchmark fails |
| Self-review of the later color ansatz | Exact four-site counterexample, rejection bound and inclusive occupations. Independent review of this extension open |

## Evidence and reproduction

[Initial forecast](forecast.md) · [Instrument plan](plan.md) · [Response to #668](review-plan.md) · [Exploratory occupations](additional.md). Sequential local commits. The rejection bound was derived after seeing the results. These are synthetic tests with empirical SE, no physical observations.

**Proved in Lean** — [29 algebraic results](Response.lean) and [five matrix results](Vacuum.lean), [first log](Response.log), [second log](Vacuum.log). **Finite solver checks** — [Z3](gates.py) with [27 UNSAT and 9 SAT](gates.log). Parsed assertions are compared after local let expansion. Each fresh witness is evaluated on all assertions. Saved models are examples. **Exact and interval** — fractions and Arb in [occupation](occupation.py), [rates](rates.py), [history](history.py) and [capacity](capacity.py). Floating spectra, determinant calculations and simulations are numerical. The infinite-order arguments, continuum comparisons and quantum interpretation are analytical.

[Raw hosts and route blocks](pairs.log) · [Loop ratios and rate SE](rates.log) · [Inclusive counts](occupation.log) · [Rejection bound](capacity.log) · [Spin circuits](history.log) · [Spectra and endpoints](spectral.log) · [All visibility trials](visibility.log). In pairs.log the run fields are density, boost, index, host count, three-color log loss, homogeneous one-color log loss, weak coefficient and 15 (count, real trace) pairs in the order in [pairs.py](pairs.py). The seeded generator recreates coordinates and signs. SE on conditional mean counts describes variation across hosts, excluding extra sampling of a final fermion detector.

Run **bash verify.sh** inside the extracted [archive](../../archives/LAW-0315.zip) with Python 3.12.16, [requirements](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT set to built Mathlib v4.19.0 including Matrix.PosDef, Block and Trace. Optional --skip-lean omits compilation. [Comparator](compare.py) checks integers and fractions literally and decimals to absolute 2e−10 or relative 2e−8. [Manifest](MANIFEST.sha256) · [SHA256](../../archives/LAW-0315.sha256) · [Fresh replay](../../archives/LAW-0315-clean.log).

**LAW-0316 falsifier.** Use a local number-conserving unitary with charged matter and a dynamical electric flux. Retain both pair and no-pair sectors. Require Gauss conservation, heavier-matter decoupling, the uniform-field occupation law and a drop in interior electric energy conditional on separated endpoint charge records. Measure the isolated endpoint energy independently. Compare the same flux histories in boosted laboratories before calling any distance a string-breaking length.

## Sector ledger

Metric means a fundamental metric with the same record statistics remains allowed.

| Sector | Change | Duration source | Length source | Metric |
|---|---|---|---|---|
| Gravity | Flat moving tests only, no curvature or stress coupling | Counts plus density | Supplied alignment and overlap | Yes |
| Vacuum/cosmology | Survival differs from trace. Λ unchanged | Supplied window | Supplied area | Yes |
| Dark matter | Untouched | Background retained | Background retained | Yes |
| Clocks | Interference estimates individual counts | Records and density | Corner placement supplied | Yes |
| Distance | Independent joint visibility and failure counts | Synchronized gates supplied | Intersection records and density | Yes |
| QFT | Exact Gaussian response, spin rival, route dependence | Incidence with supplied scales | Background region and route | Yes |
| Gauge/charge | Ward and harmonic tests. Phase coefficient unidentified | Order and drive | Supplied curl and contour | Yes |
| Particles/masses | Finite pair spectrum, wrong heavy limit | Chains with m supplied | No isolated M derived | Yes |
| Quantum measurement | Ancilla resets, gain and covariance limits | Ordered probe records | Controlled corners supplied | Yes |
| Statistical mechanics | Noise and rejection bounds | Records and external preparation | Host and common-past counts | Yes |
| Strong/nuclear | No proposed breaking in 3,8,6. Nuclear sector untouched | External timelike windows | Counts inside supplied loops | Yes |
