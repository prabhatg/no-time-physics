# LAW-0515 · Can atomic line pairs separate cosmic photon transport from detector response?

|Sector|New prediction or falsifier from the same birth rule|Verdict|
|---|---|---|
|Gravity|A cold donor plus extra photon pressure lowers total comoving energy relative to transparency by .10690 initial active energy units at q=1.6503. Test the sign of δH²|Conditional GR response. Exactly unchanged geometry fails without compensation|
|Cosmology and vacuum|A temperature-tracking cutoff predicts a positive blue/red log jump increasing with redshift. Compare the two galaxy bins|[Spectral test](data.md). Vacuum stays dark by construction|
|Clocks|Serial no-birth probabilities multiply. Check the oxygen seed survival .60596 against the nitrogen .80014 after detection losses and observer boosts|Conditional exposure clock. H and the bath supply its rate|
|Distance|Blue inferred distance differs by a factor 1.28463 between two identical-color mechanisms. Check a geometric calibrator at the same redshift|Unresolved. Subdividing exposure preserves the ambiguity|
|Fields and waves|A single birth changes intensity and reduces vacuum–one coherence. Check interference and the independent response–dispersion product|Phase-sensitive test open. No field equation derived|
|Gauge forces|Reject any local charge imbalance or change of longitudinal Gauss flux in an active block|Neutral and transverse packet stipulated. [Finite bookkeeping](checks.py) passes|
|Particle content and inertia|At .01 of donor rest energy, recoil requires mass ratio .9899495. Check the missing energy line|Same-mass isolated donor excluded, actual spectrum unknown|
|Strong and nuclear|Singlet emission cannot independently convert singlet to triplet. Test a tagged nuclear emitter for new sidebands|Representation obstruction conditional on supplied symmetry|
|Quantum measurement|At the blue oxygen vertex a heralded photon gives exactly two outputs with probability .23877. Compare with passive thinning|Distinguishes ideal channels. No heralded astronomical sample|
|Statistical mechanics|Variance changes from .31217 to 1.07316 between nitrogen and oxygen. Test with resolved counts, including empty records|Poisson output per known seed fails. Thermal history open|
|Dark matter|If the cold reservoir is dark matter, the dark/baryon ratio falls by .50095 times initial active radiation/baryons. Compare early and late determinations|No independent density. [Sensitivity](sectors.md) only|
|Materials, fluids and plasma|Plasma line ratios should cancel across four matched measurements. Vary line widths and calibrate through the same pupil|Exact for matched point responses. Real profiles and blends limit transfer|

**Decision · The temperature-tracking step fails the conditional continuum test. The atomic-line test is inconclusive.** The [substitute DESI DR1 sample](data.md) yielded 1,394 continuum spectra across eleven sky regions. In five held-out regions, the higher-redshift blue/red ratio changed by −1.29% compared with a minimum predicted +17.29%. The two-sided 99% interval was −10.48% to +8.83% under independent Gaussian region errors and smooth within-window continua. A common population bias of .0749 log units could erase the margin. The independent four-line comparison lacks adequate oxygen signal. No evidence for new propagation.


![Predicted four-ratio contrast as the shortest wavelength changes](test.svg)

## Why the result matters

A color trend alone cannot identify a new interaction. For a fixed edge even an arbitrary change of rate with epoch can be absorbed by detector calibration. A cutoff proportional to inverse microwave temperature instead predicts a closed four-ratio contrast of −.27798, a 24.27% decrease in the product. This comparison eliminates arbitrary common wavelength response only with genuine endpoint matching. Losing a single match restores full freedom. Even with perfect matching, a complementary red absorber yields exactly the same mean colors. This is the central limitation on a mechanism inferred from spectra alone.

[Derivation and lab design](mechanism.md) · [Observed spectra and selection](data.md) · [Inputs, backreaction and emergence](sectors.md) · [Independent challenges and literature](review.md) · [Survey attribution](NOTICE.md)

No absolute Hubble rate was fitted. No reserved siren was opened. The earlier low-redshift standardized-candle failure remains. The new result links a conditional count law, spectroscopy, recoil and pressure work. It does not generate the expansion, a universal metric, time, distance or inertia. Fundamental geometry remains viable throughout. Manuscript held.

## Evidence and replay

The [original decision](https://github.com/prabhatg/no-time-physics/commit/0ebf00554ea6aa0b788c6f9b1492190249205354) and [DESI substitution](https://github.com/prabhatg/no-time-physics/commit/6f4838f70f6c465f67080f5f7771281845a6f33e) predate the respective retrievals. [Frozen tests](gate.md) · [Substitution](desi.md) · [Raw reduction](desi.py) · [Pixel fits](reduce.py) · [Recorded products](plates.jsonl) · [Source digests](sources.log) · [Scores](score.log) · [Synthetic controls](inject.log)

[Lean 4.19.0 / Mathlib](Work.lean) verified 16 declarations in [run 53200397211](https://github.com/prabhatg/no-time-physics/actions/runs/53200397211), with [axiom log](Work.log). [Z3](checks.py) returned 132 unsatisfiable checks and 7 satisfiable controls in 139 [queries](checks.smt2) with [results](checks.log). The controls include a broken loop, a population step and all five possible cuts in four ordered vertices. The remaining 11 cuts are impossible. The 96 neutral donor checks span occupancies 1–32 and labels −1,0,1. They check accounting under assigned charges, not microscopic gauge dynamics. The proofs do not verify astronomical data, causal interpretation or statistics.

[Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0515.zip) · [SHA-256](../../archives/LAW-0515.sha256) · [Fresh replay](../../archives/LAW-0515-clean.log) · [Workflow](../../../../.github/workflows/law-0515-check.yml)

Extract the ZIP and run **bash verify.sh --skip-lean** with Python 3.11+, NumPy, SciPy and libz3.so.4. In a configured Mathlib 4.19.0 environment use **bash verify.sh** for the kernel too. Five logs replay at relative tolerance 10⁻⁶ and absolute tolerance 10⁻⁹ or exactly for text. The figure and SMT inputs compare bytewise. The offline replay starts at the archived survey products. The online retrieval and reduction are separately documented in [data.md](data.md).

**[Next research question, LAW-0516](../../LAW-0515-handoff.md)** · Can a pair of photon counters distinguish active propagation from passive loss once the collection of related photons and unknown source noise are included?
