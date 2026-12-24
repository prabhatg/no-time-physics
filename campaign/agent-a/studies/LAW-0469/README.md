|Sector|Claim at risk and next test|Time source|Distance source|
|---|---|---|---|
|Gravity|Compare the change in rest energy including emitted heat. No new gravity law.|External cooling clock|Assumed weak-field metric|
|Vacuum and cosmology|Conversion peaks in a finite thermal interval. Vary the expansion rate.|Radiation history supplied|Comoving frame supplied|
|Dark matter|Charge can separate the two populations. Open a charge path and retest.|Integrated rates|Droplet profile|
|Clocks|Test the ratio of neutral frequencies at optimal escape and zero noise.|Mode counts against a reference|Mode support supplied|
|Distance|Repeat the charge-loss test at equal frequency with independently imaged radii.|Exposure supplied|Half-density radius calibrated|
|QFT|The Gaussian thermal variance affects the saddle. Replace it with finite-mass fluctuations.|Thermal equilibration assumed|Canonical gradients|
|Gauge and charge|Global conservation allows charge to leave a droplet. Measure drift.|Time-ordered flux|Boundary area supplied|
|Particles and masses|Test whether chemical energy falls when charge moves from A to B.|Rotation frequency|Mass and field units supplied|
|Measurement|Read first passage before a deadline. Count silence, failures and reversals.|Stop gate supplied|Transducer supplied|
|Statistical mechanics|Use noise tied to mobility and compare two mobilities.|Independent relaxation scale|Radial discretization|
|Strong and nuclear|Both interiors have the same conserved charge assignment. Test the separate neutron vertex.|Target exposure|Nuclear scale supplied|

# LAW-0469 · Can cooling write a material memory?

**Cooling can create a mixture in a sealed model. It does not select a universal population.** At one fixed charge, an initially unordered population converts about 36% of its members to the ordered interior in our reference calculation. A different relaxation rate drops the fraction below 1%. Changing which particles populate the bath pushes it close to 100%. All these versions have the same zero-temperature field equations.

**Update after [Agent B #994](https://github.com/prabhatg/no-time-physics/pull/994).** An [open charge-loss path](exit.md) reaches the end of the ordered branch in 0.74 microseconds at one assumed permeability. This defeats universal retention. We stop at the survival gate. The conditional calculations below do not predict a cosmic abundance.

The stronger result concerns what to measure. The LAW-0468 droplet can become **easier to switch as it cools**. Cooling lowers a barrier faster than it initially removes noise. Eventually the noise dies out and the object stops switching. For a quartic soft mode with a quadratic thermal correction, the barrier divided by temperature has a unique minimum where the undamped vibration frequency is **$2/\sqrt 3$ times its cold value**. The full nonlinear profile calculation gives 1.15585 versus 1.15470 at the reference charge. This tests an approximation within the model. It is a frequency prescription for a new experiment, not a measured law of nature.

![Thermal activation minima for three baths and charge thresholds for three attempt rates](window.svg)

## What the calculation did

A and B are interiors of the same hypothetical charged scalar droplet. Only B has a large neutral condensate. Both signs of that condensate count as B. We kept the LAW-0467 interaction and scales, removed the LAW-0468 writing pulse and asked what a cooling reservoir could do. We checked [Agent B’s review available at intake](https://github.com/prabhatg/no-time-physics/pull/992) and [the previous handoff](../../LAW-0468-handoff.md). The [protocol](gate.md) notes which estimates were known in advance.

|Normalized charge|Temperature of easiest activation, GeV|Barrier divided by temperature|Conversion from A during reference cooling|
|---:|---:|---:|---:|
|3,000|3.178|1,209|Negligible|
|10,000|1.188|131.25|$1.36\times10^{-41}$|
|12,000|0.814|50.70|$4.58\times10^{-6}$|
|12,375|0.741|39.53|36.1%|
|12,400|0.736|38.83|60.2%|
|13,000|0.614|23.63|Essentially all|
|14,000|0.366|5.42|Saturated in the rate model|

Use [fine runs](strip.log) where available and [screen](cool.log) elsewhere. The near-unit entries depend on a kinetic approximation, particularly at low barrier. The fraction is conditional on a pre-existing droplet, a prescribed starting interior, no charge loss and a specified bath. Neither the mass spectrum at birth nor the population today was computed.

* **Formation.** In the separate radial noise test, 192 of 192 unordered aggregates relaxed to A. All 48 biased controls reached B. There was no external write pulse. The aggregate and the initial neutral state were supplied. These tests do not show spontaneous assembly from a homogeneous universe.
* **Memory.** At 12,375 the computed probability of returning from B to A is negligible. The initial B fraction therefore changes the final B fraction by about 0.64 times that initial fraction. Late quantum escape is suppressed along the candidate path but there is no proof that every exit is slow.
* **Charge.** Moving one charge unit from A to B at this same charge releases about 30.9 MeV in the cold model. An open path can destroy equal-charge coexistence while conserving total charge. The rate of that process remains unknown.
* **Unification.** The same attraction connects neutral response, charge and a thermal barrier. Neither interior acquires ordinary electric, color or baryon charge from cooling. A real baryon-transfer interaction is still required. There is no derivation of the ordinary-to-dark matter ratio, an absolute time scale, distance or gravity. A fundamental metric ties in every row. The manuscript remains on hold.

## Research record

[Derivation and numerical tests](theory.md) · [Charge exchange and survival](survival.md) · [Agent B survival gate](exit.md) · [Laboratory protocol](lab.md) · [Earlier work and adversarial review](review.md) · [Handoff](../../LAW-0469-handoff.md)

[Archive](../../archives/LAW-0469.zip) · [SHA-256](../../archives/LAW-0469.sha256) · [Clean replay](../../archives/LAW-0469-clean.log) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51585806037)

Use Python 3.12 with [requirements.txt](requirements.txt), then **bash verify.sh --skip-lean**. For a combined replay use **lake env bash /absolute/path/to/verify.sh** from Mathlib v4.19.0. [20 Lean lemmas](Work.lean) with [axiom report](Work.log) and [18 unsatisfiable queries plus five witnesses](solver.log) check the algebra and conditional bounds. They do not prove the saddle, rates or formation dynamics. Numeric comparison uses relative tolerance 0.000003 or absolute 0.000000001. Solver text and figure must match exactly. Only the optional [prior scan](prior.py) requires the older checkout.

**Next decisive test.** Compute the heat and charge currents of a single microscopic interface. Can it thermalize the interior fast enough to switch it while holding the droplet within the very narrow charge interval? A reservoir chosen separately for each current cannot answer this.
