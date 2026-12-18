# LAW-0310 · Can one causal order carry color and positive fermions?

## Parameter and survivor ledger

No observational fit or likelihood ranking. Retain +2 per adjusted scalar at a common likelihood, including scales, caps and discrete tuning choices. List structural assumptions separately. The illustrative q=.95 is a synthetic calibration. The manuscript stays on hold.

| Candidate | Supplied choices, +2 each if tuned | Disposition |
|---|---|---|
| Strict or all-pairs diamond action | Poisson density ρ, dimension, face definition, group U(1) or SU(3), representation, Haar prior, β, background transport in continuum check | Invariant. Only the strict mean gives a local electric term with chosen running normalization. Both fail exact finite-count transfer |
| Axial color jumps | Oriented null realizer, path convention, independent mark distribution, rate, optional diffusion, boundary frame | Sharp adjoint ceiling and count covariance. Full thermal trace fails for pure jumps |
| Gauged 309 hop | λ=ρ/2, null displacement, prescribed spin, zero mass, return path | Mean pole survives specified dressings. Raw positivity fails |
| Cap or taper | Form, h and contact b | Loses pole and needs unbounded contact at fixed density |
| Positive chains | Box, ranks, partition M, matching, half filling, common color comparison | Positive and weakly consistent. Fails restriction in operator norm |
| Signed kernel above earlier inverse threshold | r, passive port, degree, contact, subtraction | Unchanged. Does not fix gravity or gauge coupling |
| Wilson slab mirror, Grabowska–Kaplan fluff | Earlier slab geometry and couplings, flow, bath, multiplicity | Mirror relocation and conditional decoupling unchanged |
| Constant Λ, dark matter and earlier source models | Cosmology, masses, thermal preparation and earlier [ledger](../LAW-0309/README.md) | Untouched |

## Decision

**One set of parallel transports can carry a color signal and a positive fermion algebra. The construction still depends on which region the observer builds it in.** A theory using only diamond faces also misses a whole class of loops. Neither candidate supplies a common microscopic dynamics for gravity, matter and measurement.

![Six three-event orders, including the two unseen loops](diamonds.svg)

* [Gauge action and first 3+1 test](action.md). With two interior events the U(1) model matches a target mean .9025. At three events it gives .5813 against .8574. The strongest result is the ceiling **2/3 for every coupling** in this Haar-link model. Strict diamonds have a local quadratic mean coefficient 5β log(ρA)/(12ρ) in 1+1. Including all two-cover pairs leaves a nonlocal rectangle term. Both the four-dimensional connection and its units are supplied.
* [Alternative area process](loops.md). A mark per event gives an exact exponential on externally drawn rectangles. Actual cover loops miss a calculable number of boundary records. For unit fundamental tension-area their mean moves from .61895 at four expected points to .36868 at 4096, approaching .36788. Matched triplet and octet signals can hide a sextet split of .06672. This measures a candidate process, without demonstrating QCD confinement.
* [Coupled fermions and positivity](fermions.md). A bound on the hop suppresses the measured negative spectrum while destroying its free null pole. Rare complete two-layer suborders rule out a fixed contact. A positive alternative reads nontrivial color through spin-resolved anticommutators. In a fixed fractional subregion the norm discrepancy on rebuilding tends to one, despite convergence on smooth tests.
* [Independent clock and ruler](loops.md#counting-clock-and-ruler). Uniform losses change inferred durations and preserve the dimensionless overlap ruler at the mean-count level. Selective losses can bias either. A metric theory with the same joint records survives every test. No observable here distinguishes that unrestricted rival.

## Review and audit

Replayed [LAW-0309](parent.log) on 5d83feb. Read [B #656](https://github.com/prabhatg/no-time-physics/pull/656) before design, then [B #658](https://github.com/prabhatg/no-time-physics/pull/658) when it arrived. B checked the earlier mean cone and contact growth. B has not verified this checkpoint. See the three frozen records [forecast](forecast.md), [attacks](attacks.md) and [review extension](review-plan.md). The extra small-order U(1) calibration, four-site matrix examples and two-face calculation are illustrative follow-ups. No scored geometry was discarded.

| Objection and information given | Test and disposition |
|---|---|
| Mathematical reviewer given the chain construction and scaling question | [Two strip sizes](chains.log). Ordered eigenvalues expose a mismatch invisible to fixed probes. Cycles found without selecting by color |
| Physical reviewer given the mark process and detector question | [Mixed counts, exterior frames and correlation rival](loops.md). Single-loop agreement cannot identify independence. No local source derived |
| B's review of #657 | [All-pairs versus strict action](action.md), U(1) and SU(3), capped and tapered contacts, common transport and 3+1 diagnostic retained |
| Null, positive and competing models | Flat phases and pure gauge, noncommuting connection, independent chiral fields, marker and loss tests. A classical matrix network also passes these algebraic tests |

**Verification levels.** [Lean](Gauge.lean) and [axiom report](Gauge.log) contain 22 declarations including the prior Gram argument. They cover path covariance, the scalar strict moment and remainder reduction, the pentagon ceiling conditional on the six cases, Schur consequences, contact witnesses and character algebra. [Z3](gates.py) checked 17 UNSAT and 8 SAT [results](gates.log) on reduced formulas. SAT witnesses are center variation, two sextet predictions, dark U(1) and slack arms, a failing contact, common and selective losses, and an antisymmetric tilt. The tilt query tests an abstract scalar box, not the SU(3) range. Exact enumeration and rational arithmetic complement the group and probability arguments. Arb encloses loop means. Poisson limits, Schur reduction, spectra, asymptotic locality and independence assumptions are analytical. Matrix samples, numerical quadrature and Monte Carlo are diagnostics. No experimental data. During development ordinary Python division rounded 1/6 and 1/12 in an SMT comparison. Replaced those literals by exact rationals and reran all checks.

Run **bash verify.sh** with Python 3.12.16, [requirements](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Optional --skip-lean omits compilation. Numerical logs use [comparison](compare.py) with absolute 2×10⁻¹⁰ or relative 2×10⁻⁸ tolerance on decimal diagnostics. Integers, fractions, hashes, solver statuses, proof logs and figure are exact. [Figure](figure.py) reads the six n=3 rows of controls.log. All seeds are in source. [ZIP](../../archives/LAW-0310.zip) · [SHA256](../../archives/LAW-0310.sha256) · [Clean replay](../../archives/LAW-0310-clean.log)

## Transfer to instruments

1. On a programmable simulator sample order geometry before drawing links. Calibrate the two-event mean, then blind the three-event geometry and compare all six cases with identical losses. With independent bounded real trace outcomes in [−1,1], 1024 trials give a two-sided Hoeffding half-width .085 at 95% for one mean, below half the .1907 minimum gap. A control must randomize the uncovered link. This tests the programmed action.
2. At fixed external area use one prepared mark law. Measure triplet, octet and sextet plus count covariance on paired preparations. Randomly tag half the records without changing the field. Then separate the faces to test independence. Physical charge transport, dynamical Gauss constraint, clock reference, losses and backreaction still need independent calibration.
3. For a joint gravity test freeze density, then record the same interval's clock count, overlap ruler and color response under a calibrated source reversal. Compare signed gravity response on matched interval layers. A shared clock or ruler error is a nuisance, not a fourth prediction. No source coefficient derived. c and ℏ are set to one, phase in radians, G supplied. No material transfer of ℏ.

**Related limits.** The momentum diffusion or “swerves” idea needs an extra worldline update. [Dowker, Henson and Sorkin, Eq. 8](https://arxiv.org/abs/gr-qc/0311055) estimated k up to about 10⁻⁵⁶ kg² m² s⁻³ under a laboratory heating assumption. [Kaloper and Mattingly](https://arxiv.org/abs/astro-ph/0607485) estimated around 10⁻⁶¹ GeV³ from relic neutrinos, which cannot be applied directly to a charged species without universal diffusion. These are conditional literature benchmarks. No verified present species-specific bound on this mark rate follows. An actual charged-particle search must subtract field noise and ordinary scattering from momentum spread.

Mechanics, waves and relativity use a prescribed flat cone. Test boosted caps. Optics and atomic references need path and phase calibration. Test two materials. Condensed matter can simulate the Gram blocks with externally supplied hopping. Test boundary sensitivity. Fluids and plasmas have no derived transport and require collision and screening controls. Weak interactions, astronomy and cosmology retain prior inputs. No chirality selection, stellar or expansion prediction changed.

**Next falsifier.** Find a local measure sensitive to uncovered cycles while keeping the strict electric coefficient. Demand positive fermion algebras compatible on overlapping windows and test their responses against the same signed gravity source. An arbitrary independent loop weight per shape would spend the predictive gain.

## Eleven sectors and emergence

| Sector | Change in LAW-0310 | Duration source | Length source | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Same order carries gauge links. No new gravity dynamics | calibrated count, background cone | density and metric chart | Yes |
| Vacuum/cosmology | Λ untouched, vacuum unresolved | background history | background geometry | Yes |
| Dark matter | Untouched | supplied thermal history | background expansion | Yes |
| Clocks | Uniform loss rescales count clock | calibrated event count | fixed diamond boundary | Yes |
| Distance | Overlap ratio cancels common loss | count clock, aligned starts | overlap records, metric conversion | Yes |
| QFT | Dressed mean pole conditional, cap fails, positive alternative depends on window | order, supplied null coordinates | ranks, box and density | Yes |
| Gauge/charge | Face choice controls locality. Charge normalization free | directed paths with supplied orientation | marked ranks or background chords | Yes |
| Particles/masses | Massless color probe only. Masses untouched | supplied spin and null frame | prescribed displacements | Yes |
| Quantum measurement | Saturated recombination and marker test | ordered arm records | path records and calibrated ports | Yes |
| Stat mech | Count covariance and divergent full pure-jump thermal trace | external thermal scale, count records | fixed area or count proxy | Yes |
| Strong/nuclear | Finite area-law obstruction, representation split, 3+1 background response. No nuclear prediction | external window and order | counted area or supplied metric | Yes |
