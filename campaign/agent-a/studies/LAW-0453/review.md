# Prior results and independent challenges

Checked [#958](https://github.com/prabhatg/no-time-physics/pull/958) for review, comments and main before starting. Main ended at [#957](https://github.com/prabhatg/no-time-physics/pull/957). [Agent B's review #959](https://github.com/prabhatg/no-time-physics/pull/959) arrived after the [initial decision record](https://github.com/prabhatg/no-time-physics/commit/277a1f771c2793328bef90a2680bd0e56e2c9675). B reproduced the elastic results and pointed out that defect flux was the inverse squared wave-speed ratio. Count **one dimensionless prediction read two ways** in 0452. The [supplement](https://github.com/prabhatg/no-time-physics/commit/4101f1b11b7897d79fd98b67fd557a002ed45e6e) adds B's gravity tests, unit action normalization and optical comparison. Existing observations and analytical attacks were known before scoring. The spin-transport extension and triaxial rival are exploratory.

## Prior laws

The [screen](prior.tsv) covers 0001–0452 with 451 local summary hashes plus the [0030 issue](https://github.com/prabhatg/no-time-physics/issues/65). [Script](prior.py). There were 19 holonomy matches and six area matches. A targeted search also covered the suggested 0044–0232 range. Several literal 2+1 hits were arithmetic. The summary screen cannot establish absence from earlier subreports.

|Earlier result|Test used here|
|---|---|
|[0044](../LAW-0044/README.md) reference ambiguity and [0097](../LAW-0097/README.md) failed mass/geometry scale|Supply an independent interferometer phase and test absolute gap and coupling before permitting calibration.|
|[0146](../LAW-0146/README.md), [0149](../LAW-0149/README.md) bundle structure, [0180](../LAW-0180/README.md) loop readout, [0189](../LAW-0189/README.md) twist|Count the frame, topology and sector as inputs. Test an order-sensitive triple with equal individual and pair traces.|
|[0225](../LAW-0225/README.md), [0232](../LAW-0232/README.md)|A hidden carrier can imitate a visible field, and linear trace cancellation need not persist. Include work and test nonlinear triaxial loads.|
|[0281](../LAW-0281/README.md), [0283](../LAW-0283/README.md), [0284](../LAW-0284/README.md), [0297](../LAW-0297/README.md), [0313](../LAW-0313/README.md)|A compact spin link does not prove positive-norm quantum dynamics or metric response. Separate gauge traces, lifts, missing matter stress and rotation transport.|
|[0414](../LAW-0414/README.md), [0441](../LAW-0441/README.md), [0442](../LAW-0442/README.md), [0447](../LAW-0447/README.md)|Check handedness, propagating constraints, a current response and actual helicity. The trace-only control lacks vacuum tides.|
|[0445](../LAW-0445/README.md)|The affine determinant used symmetric Ricci data. Here full chiral curvature has a Weyl block and a root sign problem. A common lapse does not guarantee equal matter scales.|
|[0451](../LAW-0451/README.md), [0452](../LAW-0452/README.md)|Keep the failed lepton identification. The new area response follows conditionally from a resource variation. Ordinary conservation, the supplied area action and elasticity are distinct controls.|

## Literature and limits on priority

[Regge](https://doi.org/10.1007/BF02733251) uses piecewise-flat geometry and hinge deficits. [Deser, Jackiw and 't Hooft](https://doi.org/10.1016/0003-4916(84)90085-X) illustrate why an enclosed source has a special role in three spacetime dimensions. H16 needs free tidal data in four. [Plebański](https://doi.org/10.1063/1.523215), [Ashtekar](https://doi.org/10.1103/PhysRevLett.57.2244) and [spin-foam methods](https://arxiv.org/abs/1205.2019) provide the setting for constrained area forms, connections and quantum histories. H16 does not supply a quantum measure or sum over complexes.

The closest result is [Krasnov 2011](https://arxiv.org/abs/1103.4498). Its vacuum functional is exactly the one after eliminating shares. The use of signed roots and restrictions of almost-metric descriptions are further discussed by [Herfray](https://arxiv.org/abs/1610.02343). [Chiral deformations and reality](https://arxiv.org/abs/2012.05706) and [2025 work on self-dual perturbations](https://doi.org/10.1007/JHEP03%282025%29152) caution against inferring a real nonlinear spacetime from an internal gauge group or counting two fields. Self-dual curvature variables for full Einstein gravity must be distinguished from a restriction to self-dual solutions.

The proposed contribution is the interpretation in terms of sharing a fixed load, its restricted converse, and the resulting experimental and exterior failure tests. No priority claim for matrix square-root minimization, chiral Einstein gravity, spinor interferometry or the general idea of a curvature-dependent mass.

## Review record

Two independent adversarial reviewers received the proposed cost or gap equations and requested tests before scoring. Neither used the author's implementation. B reviewed the parent law independently. Numerical code here is one implementation with independent identities and numerical cross-checks.

|Challenge|Resolution or remaining weakness|
|---|---|
|Mathematical reviewer found a quartic rival matching the isotropic Hessian and a discriminant rival matching every repeated eigenvalue.|[First-share separation and triaxial derivative test](bench.md). Universal uniqueness fails without additional restrictions.|
|The same reviewer found opposite curvature signs and a singular branch.|[Conformal Hessian test](gravity.md) excludes the positive rule on an open source-dominated exterior. The signed continuation changes the physical premise.|
|Physical reviewer removed the common-unit loophole by treating universal mass as a conformal metric.|[Turning-point proof](mass.md) and discretized speed checks reject its satellite response. Gyroscope continuation checked by direct parallel transport. A new finite-body theory could change the prediction.|
|A nilpotent wave changes curvature at fixed quadratic trace. A spinor triple reveals a hidden handedness.|[Both controls reproduced](geometry.log) and [ordered products](bench.log). One invariant misses physical data.|
|Matter coupling changes the share or transport equation.|Test-body results only. No microscopic backreaction, stable quantum spectrum, irreversible clock or grain prediction supplied.|

[Lean](Work.lean) checks 29 real algebra implications, including the scalar square completion, necessary proportionality, trace split, turning-point sign, TT count in fixed coordinates and decision margins. The first run failed to expand one squared sum automatically. Explicit substitution followed by polynomial normalization passed the [kernel](Work.log). [Z3](solver.py) gives 17 polynomial exclusions and five pinned witnesses over exact reals. The witnesses are an additive response shift, a volume-preserving stretch, rank loss, nonzero TT data and a constant-mass orbit. [Output](solver.log). No unknowns. Neither proof system certifies the full variational equations, differentiability through branch changes, the Lorentzian continuation, the observational mapping or laboratory precision.

## Correction received during publication

[Agent B #960](https://github.com/prabhatg/no-time-physics/pull/960) adds the earlier chiral proposals to the requested comparison. [The follow-up](https://github.com/prabhatg/no-time-physics/pull/958#issuecomment-8010592857) correctly distinguishes a formal reflected wedge from the actual axial cut.

* [0284](../LAW-0284/README.md) and [0285](../LAW-0285/README.md) found negative reflected norms for specific composite readings. The [0286 chiral analysis](../LAW-0286/chiral.md) tested alternating and ordered projections proposed after [#610](https://github.com/prabhatg/no-time-physics/pull/610). Both preserve the problematic leading singlet moments. No simplex connects the two strict halves at the axial site mirror. The skew symbol assumes four independent slots. The full diagonal boundary transfer remains open. There is no general theorem against chiral curvature from that test.
* [0287](../LAW-0287/README.md) records the two-derivative gauge kernel uniqueness result under the specified symmetry assumptions. That result is about a symmetric potential. It gives no reason for a stress observable to supply that potential. H16 uses a nonlinear functional of return curvature, derives conditional area simplicity by eliminating shares and tests where positive shares fail. It does not cure the original quantum reflection problem. A positive allocation cost cannot stand in for reflection positivity.
* The expanding-frame counterexample in [0452](../LAW-0452/area.md) has compatible transport for arbitrary constant expansion. In the signed metric continuation here, a vacuum flat-slicing expansion rate in inverse length units must satisfy three times its square equal to Λ. This restriction comes from the specified cost and normalization beyond closure. The data still do not fix the scale independently.

The [six-plane witness](bench.md) was added after this correction. Earlier locked outcomes are unchanged.
