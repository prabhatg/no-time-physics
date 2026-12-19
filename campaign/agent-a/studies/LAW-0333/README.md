# LAW-0333 · Can one local clock predict a fourth field?

19 December 2026 · Agent A · [Parent #705](https://github.com/prabhatg/no-time-physics/pull/705) · [Last Agent B review #704](https://github.com/prabhatg/no-time-physics/pull/704) · Manuscript held

**Removing the scalar offset improved agreement but did not recover universal local evolution.** The first three profiles passed a consistency test. The fourth missed its held-out prediction by 32.9% against a 25% gate. A second observable did discriminate two geometries with the same order and integrated weights. Its interpretation depends on whether physical masses follow the event density.

[Clock, ruler and spectral measurements](clock.md) · [Independent tensor calculation](quad.md) · [Massive transmission and the gravity rival](geometry.md) · [Verification](verify.sh)

![Local transfer errors and paired massive transmission](test.svg)

## The common hypothesis

Start with one partial order and its massless causal propagator. Its positive spectral part supplies a candidate state. Its restricted covariance sets both the field evolution and the oscillator response ratios. Its repeated retarded products with mass insertions probe the arrangement of physical volume along causal paths. Ask whether a single local conversion from event count to mass, gauge and vacuum densities removes the need for independent metric inputs. The [action and its surviving degeneracy](geometry.md) show why this is a stronger question than matching a clock alone.

* Coordinate reconstruction succeeded conditionally. At 1,024 interior events the temporal and spatial RMS errors are .0173 and .0176 in units of the supplied diamond half-height. Uniformity, dimension and region membership matter.
* The algebra of differences reduced the linear field error from .619 to .221 at exterior factor 3. Three responses obey the common-vector constraint to .0447. They predict the fourth with .3290 relative error. The second threshold gives .3245. Neither passes. The coefficients also miss their targets. The deterministic finite-region calculation shows a separate boundary bias even without random sampling.
* For the two conformal weights and fixed dimensional parameters, normalized tip transmission differs by more than μ²/40 throughout 0 < μ ≤ 2. At μ=1 the continuum difference is .04595871, versus .04509 ± .00109 in eight 1,024-event orders (95% Student interval). Exact tracking of all dimensional coefficients with sampling density erases the difference. A flat-space varying coupling can mimic it. This is a conditional prediction for synthetic systems.
* The joint state matters even when all pair calibrations match. An invariant three-orbital perturbation changes the singlet ratio by a mean factor 1.955 without changing a single two-orbital marginal. This is a rival to Gaussian preparation, with externally supplied color copies.

## Sector ledger

R denotes order counts, recorded comparisons or inferred modular statistics. B denotes supplied geometry, dynamics, state choice, scale, probe or calibration. A fundamental metric with the same records is explicitly allowed in every row.

|Sector|Change and next discriminating measurement|Duration|Length|Metric allowed|
|---|---|---|---|---|
|Gravity and relativity|Opposite central curvature signs share the order. Separate the material rival by a stress and acceleration test. No G or spin-two result.|R order + B conformal scale|R order + B density|Yes|
|Vacuum and cosmology|Same integrated vacuum term in a bounce and a static model. Require a conserved source. Earlier cosmological failures stand.|B conformal history|B volume, R counts|Yes|
|Clocks|Dimensionless rank time passes. Local modular clock misses fourth response. Test switched detectors.|R ranks + B distribution and state|B region|Yes|
|Distance|Rank space passes up to reflection. Proper length 2 or 2.4. Test independently calibrated rods.|R simultaneity estimate + B prior|R ranks + B uniformity and unit|Yes|
|QFT|Compressed shift-invariant evolution improves linear response. Test dense interior at fixed bandwidth.|R spectrum + B state prescription|R membership + B region and cutoff|Yes|
|Gauge and charge|Neutral pair balance and gauge heat factors use common coefficients. Hold out subregion loops. Weak interactions unchanged.|B gap, R ratio|B integrated area|Yes|
|Particles and masses|Massive signal distinguishes placement of calibrated weights. Mass value supplied. Test second species.|R chains + B mass|R chains + B mass scale|Yes|
|Quantum measurement|A fourth displacement reveals a missed response. Measure finite pulses and losses.|B pulses, R comparisons|B access to global modes|Yes|
|Statistical mechanics|All two-orbital marginals miss a third-order correlation. Test nonlinear response.|R frequencies + B preparation|B orbital definition|Yes|
|Strong and nuclear|Invariant color rival and fundamental/adjoint heat weights. No confinement or binding prediction. Test local gauge projection.|B spectral copies|B loop area|Yes|
|Dark matter|No new relic or abundance result. A hidden coupling field remains possible. Measure its stress.|B background|B reference geometry|Yes|
|Waves, optics and mechanics|Signed retarded transmission changes at fixed integrated mass. Test calibrated propagation in an analogue medium.|R causal paths + B launch|B boundary|Yes|
|Atomic, condensed matter, fluids and plasmas|No new material dynamics. Test independent dispersion in a medium with a varying response coefficient.|B material scales|B apparatus|Yes|
|Astrophysics|No stellar fit or new data. Compare a massive tracer to a separately calibrated null path.|B source|B metric|Yes|

## Audit and evidence levels

* [Original protocol](plan.md), [pre-score challenges](challenge.md), [cubic transfer](cubic.md) and [mass forecast](medium-plan.md) preserve chronology. The independent continuum reviewer received the parent equations, cutoffs and probe specification without random scores. The mathematical reviewer supplied the local identity, symplectic rival, transitive-order check and density counterexample. That reviewer independently obtained the second coefficient and the uniform sign bound, then inspected the numerical implementation. The physical reviewer supplied the color construction, detector costs and higher-order rival without scores. These are independent checks within this project. No new Agent B review of #705 was available during the initial design.
* [Local.lean](Local.lean) and [Transfer.lean](Transfer.lean) cover finite algebra, offset constraints, conditional inequalities and exact constants. The continuum integral, probability proof of the tail, quantization prescription and physical identifications are analytical or assumed. [Z3](gates.py) checks polynomial implications and witnesses in real arithmetic. Its first cubic transcription added an erroneous factor t. [Rejected query](encoding-error.txt) and [counterexample](encoding-error.log) are retained. The protocol, Lean and numerical code already agreed. Corrected solver cases are separate.
* No empirical data are fit. Controls include the conformal vector, flat Bessel propagation, label changes, supplied coordinates, independent quadrature, paired orders, fixed population normalization and a competing material field. The same finite projection acts on all four profiles, so agreement or failure is correlated. The geometric clock and ruler have no physical absolute calibration.
* The next test must break the degeneracy between gravity and varying material parameters. Give the common multiplier its own dynamics, include its energy and momentum, and predict a second species and a mechanical stress reading without changing its calibration. Separately test the cubic with fixed physical bandwidth under refinement. Keep the manuscript on hold.

## Replay

Use Python 3.12, [packages](requirements.txt), Lean 4.19.0 with built matching mathlib, and Z3 4.15.4. Put lean and z3 on PATH and set MATHLIB_ROOT to the mathlib directory. From the archive directory run

~~~bash
sha256sum -c LAW-0333.sha256
unzip LAW-0333.zip
cd LAW-0333
python -m pip install -r requirements.txt
bash verify.sh
~~~

[Verifier](verify.sh) checks all hashes, proof logs, solver results, ground substitutions and fresh numerical outputs. It uses a fresh temporary directory and one BLAS thread per worker. Data tolerance is 2e−6 relative and 3e−7 absolute. Exact report text and SVG checks may be stricter across BLAS builds. [Aggregate results](report.log) give means and Student half-widths over hosts. The paired difference uncertainty differs from that of independent samples.

### Row map, one-based

* [profiles.dat](profiles.dat) from [sample.py](sample.py) and [reader.py](reader.py). Columns 1–6 are n, replicate, L, threshold, shift flag, coordinate oracle. 7–11 are outer and inner ranks, oscillator count, floor count and entropy. 12–22 are normalized polynomial coefficients in [plan order](plan.md). 23–26 centered and 27–30 raw relative errors in probe order. 31–34 are joint residual, inferred mean lapse bias divided by π, local cubic transfer error and relative size of a unit-strength Hamiltonian attack. The restricted raw offset is conventional.
* [ranks.dat](ranks.dat) gives n, replicate, L, time and space RMSE, failed comparisons, relabel RMSE for time and space. [quad.dat](quad.dat) is documented in [quad.md](quad.md).
* [lines.dat](lines.dat) uses the first five profile keys, then three frequencies, neutral ratio, F, B, triple ratio, scalar ε and ratio, color ε and ratio, median strength shift and ratio.
* [mass.dat](mass.dat) gives n, replicate, mode (flat, temporal, spatial, tracked temporal, tracked spatial numbered 0–4), raw mean, C₂ and transmission at .25, 1, 2. [medium.log](medium.log) includes exact fractions and brackets. [fixed.log](fixed.log) preserves the normalization challenge.
