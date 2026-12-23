# What was checked before proposing another bond

## Record

Checked [Agent B #951](https://github.com/prabhatg/no-time-physics/pull/951), [parent #952](https://github.com/prabhatg/no-time-physics/pull/952), then [Agent B #953](https://github.com/prabhatg/no-time-physics/pull/953) as it arrived before the [protocol](gate.md). B reproduced the optical rate failure and the echo limit and requested a coefficient that could be tested jointly by recoil and free fall. The [prior screen](prior.py) indexes 448 earlier report hashes and [0030 issue 65](https://github.com/prabhatg/no-time-physics/issues/65), [449 entries](prior.tsv). The broad bond and recoil search hit 147 reports. Targeted reading followed. This is a summary screen and selected technical comparisons, not a full independent reproduction of every prior result.

|Prior checkpoint|Decision for this test|
|---|---|
|[0072](../LAW-0072/README.md), [0083](../LAW-0083/README.md), [0106](../LAW-0106/README.md)|Keep the junction, recoil partner, support and separate derivatives of energy in view. A closed exchange energy can change locally.|
|[0206](../LAW-0206/README.md), [0288](../LAW-0288/README.md), [0289](../LAW-0289/README.md), [0291](../LAW-0291/README.md)|Static matching alone can miss a second vertex, recoil or a decay. Construct a filter with the same frozen spectrum and different outgoing rate. Check the actual band and allowed final states.|
|[0373](../LAW-0373/recoil.md), [0405](../LAW-0405/metrology.md), [0406](../LAW-0406/README.md)|0373 and 0405 already expose the recoil calibration ambiguity. 0406 concerns charge and neutron neutrality. Reuse the measured recoil contrast only as a veto and add an independent mass-defect and acceleration test.|
|[0419](../LAW-0419/README.md), [0420](../LAW-0420/README.md), [0421](../LAW-0421/README.md)|A common reference does not settle origin or the whole trace vertex. Measure phase and displacement of the same oscillator. Bare matter alone misses field energy.|
|[0437](../LAW-0437/README.md)–[0439](../LAW-0439/README.md), [0440](../LAW-0440/README.md)|No white-noise bath and no irreversible reset. Repeat the static ruler as a control. The additional reading is a collective emission contrast at nonzero frequency. Scalar gravity's existing binary problems remain.|
|[0441](../LAW-0441/README.md)–[0444](../LAW-0444/README.md)|An emergent causal order, common front and tensor constraints must be tested separately. The H13 field is scalar and the matter group velocity can exceed the wave speed.|
|[0445](../LAW-0445/fall.md), [0446](../LAW-0446/README.md)|The old extra charge multiplied small fractions of source and probe. Here the mass discrepancy already appears at first order in the probe's deficit. The old six-port oscillator and the new two-port bond both yield scalar attraction. Coupling the conjugate momentum to a flip gives a decay and momentum audit absent from a static fit.|
|[0447](../LAW-0447/README.md), [0448](../LAW-0448/README.md), [0449](../LAW-0449/energy.md)|Replace prescribed moving beams and clock noise by an energy-conserving recoil sector. Test the homogeneous field, the infrared behavior and propagation of the mass. The price of a real sink is loss of the upper mass state.|

## Literature comparison

* De Broglie's mass frequency motivated [Lan et al.](https://pubmed.ncbi.nlm.nih.gov/23306441/). [The clock critique](https://arxiv.org/abs/1402.6621) and [redshift analysis](https://arxiv.org/abs/1012.1194) motivate distinguishing a difference frequency from the global phase of an eigenstate. Our ports beat only when coherently superposed. There is an actual lower state with the same inertia. This makes the equality with rest frequency vulnerable to moving-clock tests.
* [Moving-emitter waveguide QED](https://arxiv.org/abs/2003.09221) already treats recoil and radiation in dispersive bands. [Distributed coupling](https://arxiv.org/abs/2511.01300) already exploits interference between ports. The familiar [spin-boson phase mechanism](https://arxiv.org/abs/quant-ph/0505153) also motivates the diagonal echo control. The specific hypothesis tested here ties the static source, the off-diagonal phase vertex, the hopping and the low-frequency wave speed. A fit to standard atom-optics data cannot establish this identification.
* [Parker](https://arxiv.org/abs/1812.04130), [Morel](https://doi.org/10.1038/s41586-020-2964-7), [the electron anomaly evaluation](https://cds.cern.ch/record/2933322/files/document.pdf#page=134), [direct mass-defect data](https://doi.org/10.1038/4381096a) and [isotope free fall](https://arxiv.org/abs/2005.11624) enter the [instrument analysis](data.md). A [December 2026 proposal](https://arxiv.org/abs/2612.16222) separates a rest-frequency estimate from the usual recoil mass. The [three-reading extension](lab.md) uses this as an independent check. No claim of literature priority.

## Independent attacks

Before scoring, two reviewers were given the same Hamiltonian, units, desired Newton normalization and recoil question. They received no numerical evaluator or answers from one another. Both derived the shell and angular factor. The implementing author wrote the computational replay. Agent B reviewed the parent work separately. No independent laboratory campaign.

|Objection|Disposition|
|---|---|
|Mathematical reviewer found homogeneous momentum drift and a momentum filter matching every uniform response|Exact [finite-volume bound](model.md) and [filter test](waves.md). Infinite volume and a dynamical compensator remain open.|
|Physical reviewer found a dark inertial partner, a beat without dilation and a four-site emission channel without a flip|All three follow analytically from the bands. They defeat universal mass and a common cone.|
|Both reviewers warned about soft dressing and the direction of energy flow|Bare and inclusive quantities separated. Interaction energy retained in [one-mode replay](bond.log). An asymptotic dressed-particle theory remains open.|
|Author challenged the recoil mapping and distance interpretation|The actual inertial reference cancels the leading contrast. Two equal Euclidean lengths have different shell readings. Fixed spacetime with the same records survives.|
|Another phase sign gives the same emission probability|A phase-calibrated interference measurement is needed. Arbitrary momentum filters remain unconstrained outside measured shells.|

**Formal scope.** [Lean](Work.lean) checks 16 algebraic implications covering port positivity in a reduced real form, mass lock, recoil root, threshold, swap work, finite budget, echo, recoil normalization, slope, filter and decision inequalities. The first run encountered a parser conflict in an unused positivity premise. Removing that redundant premise gave a clean run. [Z3](solver.py) checks 15 polynomial exclusions and four pinned witnesses. The joint query widens the two composition differences and tests the leading linear shifts. The operator bound, emission integrals, spectroscopy, graph interpretation and observational likelihoods extend beyond those certificates. No manuscript work.
