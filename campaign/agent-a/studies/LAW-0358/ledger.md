# Scope, costs and adversarial checks

## Price of the prediction

The 22-input reference is unchanged. In addition to the inherited assumptions the new response family specifies six real sources, absolute and relative phase and force gains, a common metric, ℏ, c, known subtraction convention, a mass band and either an unknown matrix measure or a finite mediator budget. At each calibration momentum a symmetric six-channel matrix takes 21 real readings. These are 42 measured combinations in the primary comparison and 63 in the affine repair. A clamped spectrum of n distinct mediators permits up to 7n continuous mass and coupling coordinates before discrete identifications. This is no reduction of the Standard Model. A supplied scalar stabilizer, parent pole retuning, charge, Planck normalization, thermal state, zero mode, volume, apparatus boundary and detector response remain costs. The exact shape of the twelve-column test generator is a specification of synthetic data, not a fit to nature.

Compare $-2\log L+2k$ on the same records, with k varied real coefficients. No observed likelihood. For two fixed Bernoulli fractions p and q, the expected twice log likelihood advantage at q is $2n\,{\rm KL}(q\|p)$. A fixed point costs zero fitted parameters. An adjustable derivative coefficient costs 2. A new free efficiency ratio costs another 2 and can match a single fraction exactly. Additional functions are not free parameters hidden by this convention.

|Design, ideal independent tags|Null|Alternative|Decision at n=100|Size|Power|Expected twice log likelihood advantage|
|---|---:|---:|---|---:|---:|---:|
|Scalar reference, half derivative|.437703|.636554|≥53 mixed|.03971|.98892|15.96|
|Scalar reference, full derivative|.437703|.756928|≥53 mixed|.03971|>.99999|42.15|
|Scalar reference, prior tree point|.437703|.764038|≥53 mixed|.03971|>.99999|44.15|
|Mirror, half derivative|.869414|.939239|≥93 mixed|.04161|.73758|5.21|
|Mirror, full derivative|.869414|.965820|≥93 mixed|.04161|.97846|11.15|
|Mirror, prior tree point|.869414|.764038|≥20 unmixed|.03329|.83240|8.18|

[Exact binomial results](score.log). The half-step mirror fails the power target at 100. The 200-tag result .96347 is planning only. Both mirror derivative predictions also exceed the amplitude warning. The prior tree alternative is a numerical reference point. A consistent scalar comparison uses the corrected full-step value. None of these power numbers includes selection, uncertainty in the calibration or higher-order errors.

For the exchange bands at ε=.0001 use the closest edges for worst-case power. At 10 tags, ≥8 mixed separates the mirror with size .0350 and power .8586. At 20 tags, ≥14 separates .76404 with size .0306 and power .8278. Ratio gains of 7.341 or 3.696 can mimic the respective alternatives. The denominator is correctly classified two-body primary decays, with equal known efficiency. Missing tags, late cascades, unidentified heavy products and tuning the analysis on the test set would invalidate this likelihood. No evidence about spontaneous prediction by an autonomous detector.

## Objections and dispositions

|Reviewer and information|Material test|Decision|
|---|---|---|
|Mathematical, supplied exchange ansatz and bands|[Moment extension](comp.md) including singular and noncommuting data, omission of crossed probes and unknown gap|Full interval attained. Small gap and unsampled directions remain scope limits.|
|Physical, supplied same two settings and 0357 masses|[Canonical positive rival](local.md), identical neutral propagator|A contact defeats the primary exclusion outside its domain. Three-point affine repair is exploratory.|
|Thermal, supplied Gaussian exchange, later the primary calibration|[Pulse and work](bath.md), then a separate audit of [joint inequalities](probes.md)|Different work for other switching. The reviewer derived sharper secant constants after the initial bound. Ground state and calibrated gain remain essential.|
|Geometry, supplied nominal momenta and prior order methods|[Two records and phase aliases](order.md)|Conditional ratios pass at high N. Direction and preparation remain imposed. The half-period repair alone fails.|
|After #757, independent scalar evaluator supplied the earlier potential and three source slopes|[Charged cuts](loop.md) and separate principal-value integration|Arithmetic and thresholds confirmed. Incomplete quantum dynamics.|
|Self-review|[Constructive extrema](score.py), [metric derivative](metric.py), [joint bound](joint.py), [drift](drift.py) and [contact interval](repair.py)|Same generator for withheld scores, shared mathematical assumptions. No independent experiment.|

The independent plans are [completion](compplan.md), [local rival](localplan.md), [thermal](bathplan.md), [geometry](orderplan.md) and [scalar](loopplan.md). The main design was committed first. The review extension and independent plans were written locally before their respective tests and later published. The additional visibility, strain, contact and drift calculations use knowledge of previous scores.

## Noise decision

For a fixed reference measure, weight $\exp(-K)$ inclusive of the measure score, and $W=-\log Z$, differentiating twice gives $W_{ij}=\langle K_{ij}\rangle-\operatorname{Cov}(K_i,K_j)$ whenever derivatives may pass through the integral. The [matched Hessians](../LAW-0357/hessian.md) allow distinct two-history noise. The [vacuum theorem](theorems.md) excludes the required inverse-square RMS scaling in its conserved positive Lorentz-invariant class. A calibrated harmonic visibility is a force statistic in a prepared state. It is not a conserved cosmological stress. Close the isolated-gate prediction of everpresent Λ. No amplitude α, new Pantheon+ or DESI likelihood, or general exclusion of dynamical dark energy follows. Thermal relic estimates from [0356](../LAW-0356/ledger.md) were far too small. A primordial population, stability mechanism, portal and temperature history are still missing.

## Formal coverage

[Lean](Transfer.lean) covers finite weighted dispersion, Hankel and support inequalities summed over arbitrary finite index types, scalar projection and ratio algebra, the pole remainder, contact differencing, Hessian algebra conditional on specified derivatives, work and clock scaling. The matrix completion and secant inequality in their full form rely on the linked analytical proofs. [Z3](gates.log) tests exact real conditions including feasible signed weights, omitted slope, wrong local curvature and low-order contact escape. Witnesses are re-evaluated. Some tests check only elementary implications. No unknowns or timeouts. A proposed affine escape with both calibration values zero was UNSAT. The quadratic escape survives. The first script used an incorrect matrix axis for the neutral eigenvector contraction and stopped before producing data. It was corrected by using the twelve mediator components against each channel row. Earlier Lean builds had tactic and syntax errors, then an unused tactic warning. The final source has no proof holes or warnings. No conclusion is based on those intermediate failures.

## Breadth and next discriminators

|Area|Evidence, supplied scale and next discriminating measurement|
|---|---|
|Mechanics, waves, condensed matter|Static work versus driven pulse in a gapped harmonic medium with supplied frequencies. Compare a second pump envelope and a different material with the same calibrated action unit.|
|Relativity, gravity, astrophysics|Shared cone imposed. Measure reciprocal source work including walls and escaping flux before comparing gravitational memory. No compact-binary calibration here.|
|Thermodynamics, fluids, plasma|Gaussian work depends on pulse but is independent of temperature for fixed response. No hydrodynamic or plasma modes derived. Test a gapless longitudinal mode for failure of the bound.|
|Optics, atomic and molecular physics|Qubit phase uses supplied ℏ and exponential time scale. Repeat in two species with independent pulse metrology and a common calibrated energy deposit.|
|Electromagnetism, weak forces and quantum fields|Normalized loop current and scalar cuts with prescribed charges. No weak sector dynamics. Measure a crossed transition at nonzero transfer and resolve inclusive radiation.|
|Strong and nuclear|Singlet probe and external pion benchmark. No dynamical confinement or nuclear binding. Compare with a measured spacelike slope and timelike phase.|
|Quantum information and measurement|Qubit coherence depends on the same mode measure only with fixed state and coupling. Interchange pump and receiver while preserving state purity.|
|Cosmology and dark matter|No new cosmological measurement. An independently normalized conserved two-history stress and an identified stable neutral state would change the decision.|
