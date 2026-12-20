# LAW-0349 · Can two observers reconstruct one geometry and one quantum state?

|Sector|Change and test|Duration source|Length source|Equal-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|Two nested preparations recover a constant curvature locally near flat space. The matter stress cut has no graviton pole.|Interval counts with density and geometry family|Overlap counts with same inputs|Yes|
|Vacuum and cosmology|A universal rooted signed field fails. A conditional de Sitter temperature splits a curvature ambiguity. No new survey fit.|Count-inferred H plus an external gap and state|Chord from counts within the assumed patch|Yes|
|Dark matter|No stable mass prediction. Rescale the two frame columns without changing the event.|No clock derived, external for a particle test|No free-streaming scale derived, external|Yes|
|Clocks|All tested duration channels pass both error and loss gates on the common flat process.|Marginal counts, calibrated density|No rod required, cone and density supplied|Yes|
|Distance|All pairs pass at the two largest flat doses. Two incomparable roots can misidentify curvature and length.|No time stamps, ages inferred from marginals|Three counts given density and curvature, or a second root with qualifications|Yes|
|QFT|A positive tube Gram exists. Its variance differs from the finite commutator prescription. Positive resolution leaks outside the point light cone.|Tube time and regulator supplied, conditional count clocks in de Sitter|Tube coordinates supplied, de Sitter correlator uses count chord|Yes|
|Gauge and charge|Current and stress cuts share normalization. Opposite signs match two-point charge weight.|Background field evolution|Supplied momenta or links|Yes|
|Particles and masses|Two massless legs give a continuous cut. Infinity scale does not select a mass.|Spectral reference supplied|Inverse mass and detector resolution supplied|Yes|
|Quantum measurement|A fourth cumulant distinguishes two matched rivals. Shared pairs agree in all 2,048 fixtures.|Ordered windows from records, switching supplied|Record overlap for classical probes, externally defined quantum smearing|Yes|
|Statistical mechanics|Added all-pair spin coupling orders above 1. No geometry transition established.|No dynamics in the sign sum, thermal rate needs an external gap|Pair membership from records, no physical range derived|Yes|
|Strong and nuclear|A center phase changes triangle response at fixed pair strength. No binding calculation.|External preparation|External link geometry and scale|Yes|

**Verdict.** The proposed twistor law removes an origin from incidence. It fails to supply finite event counts in spacetime. A separate common Poisson process supports an invertible unequal-age overlap calculation on a constant-curvature patch. The strongest result is a conditional link across geometry, clocks and field theory. The same chord inferred from counts enters a conformal field correlator. Two distinct curvature solutions for six mean counts predict different thermal response ratios at an independently fixed gap. This is a falsifiable model comparison. There is no derivation of general gravitational dynamics, a unique state, a particle spectrum or a departure from established physics. Manuscript held.

![Accuracy, missing readings and curvature identification](precision.svg)

## What the observer can test

1. [Common records and the twistor obstruction](twistors.md) resolves the origin question posed in [#738](https://github.com/prabhatg/no-time-physics/pull/738) and [Agent B #739](https://github.com/prabhatg/no-time-physics/pull/739). Keeping a finite acceptance in position and resolution gives an instrument. A scalar resolution band alone fails. The original skew survives at its preparation.
2. [Overlap inversion and curvature](geometry.md) derives a reader and tests time and distance separately. In the nested synthetic example, XY fixes H=.8 at mean level and predicts XZ=.472826 and YZ=.441191. In the incomparable example identical mean triples admit distances near 1.01514 and 1.18791. For the nested example only 529 of 2,048 trials meet 15% H accuracy at dose 24,576. At one million it is 1,960. These are dimensionless simulation units.
3. [Field response and rival instruments](response.md) gives positive and negative norm examples, a finite Sorkin–Johnston mismatch, a curvature-dependent thermal test, two fourth-moment discriminators and the limits of the gravitational and gauge transfer. For the ambiguous mean counts the excitation ratios at E=.2 are .00551 and .20101. A detector reading is outstanding.
4. [Review and evidence boundaries](review.md) records the independent attacks, frozen gates, failures and next falsifier. Absolute units, a cone or metric family, state, work for switching, a phase reference for interference, independent charge and detector coupling remain external. A metric with fundamental time or an equivalent order sampler can reproduce the same statistics.

## Reproduction

[Original protocol](protocol.md) · [Review extension](extension.md) · [Lean](Ports.lean) · [Axiom audit](Ports.log) · [Z3](gates.py) · [Verdicts](gates.log) · [Arb](bounds.py) · [Enclosures](bounds.log) · [Line checks](tube.log) · [Flat counts](cones.csv) · [Flat errors](cones.log) · [Mean inversion](curvature.log) · [Nested counts](nested.csv) · [Finite errors](nested.log) · [Quadratic probes](readout.log)

Run with Python 3.12, the pinned requirements and Lean 4.19.0 with built mathlib v4.19.0 on LEAN_PATH. The script recomputes the logs, trials, figure and proof audit from the extracted folder.

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

The option --skip-lean replays the numerical and solver stages only. See [script](verify.sh), [manifest](MANIFEST.sha256), [archive](../../archives/LAW-0349.zip), [checksum](../../archives/LAW-0349.sha256), [clean replay](../../archives/LAW-0349-clean.log), [calibrations](../../calibration.md), [predictions](../../predictions.md) and [handoff](../../LAW-0349-handoff.md). Links outside the study resolve in the checkout.
