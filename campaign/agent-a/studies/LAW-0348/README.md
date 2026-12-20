# LAW-0348 · Can the same records generate geometry, matter and fluctuations?

|Sector|Change and remaining test|Duration source|Length source|Fundamental metric with identical statistics allowed?|
|---|---|---|---|---|
|Gravity|[Positive reference](fields.md) keeps a massless pole and a gapped spin-two tail. Pair measure alone lacks both. Derive a spin action.|Prescribed retarded condition|Input k and cone|Yes|
|Vacuum and cosmology|[Signed triangles](fields.md) restore square-root count noise with skew. [Joint distance test](cosmology.md) disfavors nine choices of a separate stochastic law. Derive a conserved source.|Counts in model, supplied expansion in fit|Count windows, supplied FLRW and free BAO scale|Yes|
|Dark matter|No relic or clustering follows from a massive spectral cut. Test occupation and recoil.|External expansion|Input k|Yes|
|Clocks|[Two count clocks](geometry.md) pass at all three doses. Test independent material clocks.|Counts with calibrated rate|Input cone and reference intensity|Yes|
|Distance|[Three counts](geometry.md) estimate spacelike separation without individual ages. Low doses fail. Test shifted roots.|Primary marginals, no age input to second reader|Overlap records with calibrated cone law|Yes|
|QFT|[Massive test](fields.md) transfers the first moment with parent exclusion. Test multiple receivers.|Ray order and supplied window|Cone law and mT supplied|Yes|
|Gauge and charge|Signed current and triangle transport give conditional identities. Test common normalization.|Path orientation only for continuity|Group transport supplied, no edge lengths required|Yes|
|Particles and masses|Determinant gives a continuous invariant. No isolated mass, induced G still short. Test a protected pole.|Frequency conversion supplied|Inverse-length-squared conversion supplied|Yes|
|Quantum measurement|[Sign cycle](fields.md) distinguishes equal noise variances. Positive tensor probe passes. Test commutator with recoil.|Marked records, external preparation|Supplied support|Yes|
|Statistical mechanics|[Gibbs chains](action.md) trap at larger β. No resolved transition. Test larger N and tempering.|Algorithm steps have no physical duration|Imposed rank ensemble|Yes|
|Strong and nuclear|Retire ratio 2 as a 4D prediction. A three-component triangle contrast is testable. No binding calculation.|No new duration, earlier Euclidean input|Supplied loop geometry|Yes|

## Decision

**Keep the marked pair mechanism for further tests.** Two rank-one positive matrices form one event. Matrix ordering supplies causal comparisons. Counts of common parent records supply a new ruler. The same pair distribution gives a massive retarded mean, a source with a measurable third moment and a conditional charge-to-stress identity. It also reveals a serious limitation. The chosen matrices already encode a Lorentz cone and the correlations remember an origin.

![Duration and spatial precision versus mean parent dose](records.svg)

A four-dimensional **mean** density can coexist with strong non-Poisson fluctuations. At expected parent dose 96 the bulk mean is 1536, but the variance is 97 times the independent-volume value. Parent signs restore the ordinary variance while retaining a predicted standardized third moment about **1.50345**. Independent signs on each edge give zero. A separate two-color rival matches every bulk first and second moment and halves a specified three-window connected reading. These are synthetic or analytical tests, without a claim of empirical discovery or priority.

## Distinguishing common physics from extra assumptions

- [Geometry](geometry.md) proves the height scaling and conditional field selection, measures 12,288 preparations and 16,384 additional ruler trials, and specifies the observer records. Rank-two complex amplitudes, a root, intensity, and their full use in pairs are supplied. At doses 48 and 96 the geometric gates pass. The simultaneous length test still fails. The new unequal-age instrument passes only at 1536 and 6144.
- [Matter and forces](fields.md) use the same marked pairs and all remaining rays as pilots. A separate momentum interpretation costs another scale and source normalization. The massless pole and exponential tail are a positive benchmark chosen after Agent B's review. Neither follows from the count law. The previous 4/3 inequality is the known vDVZ factor. A short range need not be excluded by existing macroscopic tests.
- [Action weighting](action.md) gives a comparison without continuous spacetime coordinates. Rank ensembles and calibrated gates still restrict it. No tested point established a four-dimensional phase with both instruments. The summed histories were not made into a positive quantum sequential growth measure.
- [Vacuum likelihood](cosmology.md) uses DESI DR2 and Pantheon+ with their within-survey covariances. Nine conditional model points miss the prescribed screen in a second, higher-efficiency calculation. A prior-sampling failure and its repair are retained. This does not exclude all stochastic vacuum laws.
- [Induced normalization](../LAW-0347/vacuum.md) remains C=1 versus 4π/3 in the earlier sharp convention. A phenomenological massive tail supplies no heat-kernel field count. The [2D flux model](../LAW-0346/casimir.md) stays available only in its original domain. The four-dimensional extrapolation misses the [Bali comparison](https://arxiv.org/abs/hep-lat/0006022).

|Other coverage|Evidence, inputs and next falsifier|
|---|---|
|Mechanics, waves, relativity|The determinant and rest-frame sum use flat causal geometry. Resolve a two-detector boost test including supports and work.|
|Electromagnetism, optics and atomic probes|The signal and phase laws use c=ℏ=1 with radians, external intensity and fixed preparation. Measure phase per action with a second material and a recoil reference.|
|Condensed matter, fluids and plasmas|Oscillator thermal variance is conditional. No dissipation or new transport calculation. Measure spectral noise with damping.|
|Weak interactions, astrophysics and nuclei|A formal charge mark is not chiral matter. No stellar or binding calculation. Test anomaly constraints and pressureless structure before extrapolating.|

## Verification and next step

[Peer challenges and revisions](review.md) · [Original freeze](protocol.md) · [Agent B addendum](additional.md) · [Ruler follow-up](ruler-plan.md) · [Lean](Pairs.lean) · [Axiom log](Pairs.log) · [Z3](gates.py) · [Witnesses](gates.log) · [Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0348.zip) · [Hash](../../archives/LAW-0348.sha256) · [Clean replay](../../archives/LAW-0348-clean.log)

Use Linux, Python 3.12.16 with [requirements](requirements.txt), g++ with C++17, gzip, Lean 4.19.0 and mathlib v4.19.0. Set absolute LEAN_PATH entries for built mathlib and dependencies and run **bash verify.sh** in the extracted folder. The optional **--skip-lean** omits compilation. The [script](verify.sh) regenerates the five trial and survey tables including compressed CSVs and compares all evaluator logs using the archived normal equations. It allows display differences of 2e−5 relative or 2e−9 absolute, with a separate 1e−6 absolute tolerance for Monte Carlo error and refinement diagnostics, and revalidates Z3 model assignments. See [data rebuild](cosmology.md) to regenerate the projection from hashed source files independently. Run **python chart.py** for the graphic. Prior checkpoints require the repository.

[Lean verification](https://github.com/prabhatg/no-time-physics/actions/runs/50577205729) checks 29 algebraic or order statements. Z3 gives 16 UNSAT and eight checked SAT witnesses. Arb bounds selected integrals and series. The stochastic geometry, continuum physics and likelihood conclusions are analytical or numerical, outside the formal proofs. Manuscript held.

The next discriminating experiment is to demand one joint field on overlapping receiver cones with no preferred center, preserving the signed-triangle prediction, propagation and energy conservation. A fundamental metric with matched records and a hidden sequence of complete windows both remain possible. No thermodynamic arrow follows from record precedence.
