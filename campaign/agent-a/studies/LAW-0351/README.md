# LAW-0351 · Can one scalar fix the spacing of events and the response of matter?

|Sector|Test and result|Duration source|Length source|Equal-record metric allowed?|
|---|---|---|---|---|
|Gravity|Scalar slip, drift, growth and GW attenuation share one exponent. The normalization of G stays free.|Supplied metric and clocks|Supplied propagation and lens geometry|Yes|
|Vacuum and cosmology|Dust tracking breaks under pressure or a Jordan vacuum shift. Fits prefer zero coupling.|External redshift history|Standard candles and BAO with profiled scales|Yes|
|Dark matter|One smooth GR remainder cannot match both force and lensing at positive coupling. No abundance predicted.|Background expansion|Supplied subhorizon scales|Yes|
|Clocks|Recoil recovers a Coulomb gap. The old order test still misses 227/512 durations on A.|Line records with calibrated gaps or counts with supplied intensity|No ruler used in the recoil inversion|Yes|
|Distance|Additional overlap counts at known curvature reach 2% in 998 and 974 of 1,024 trials at the 4.19 million dose.|Precedence for counts|Overlap counts with supplied curvature and density, or calibrated scattering|Yes|
|QFT|The neutral derivative bilinear yields the fourth channel. Gaussian current data can separately check the switching alias.|Controlled gates and gaps|Supplied conformal geometry|Yes|
|Gauge and charge|Projection changes local commutators. Two scalar copies cannot establish Maxwell entropy.|Supplied field evolution|Link order with a supplied region and residual gauge choices|Yes|
|Particles and masses|The dimensionless 3/8 test passes exactly, leaving masses and spacing free.|Recoil frequencies|Two elastic form-factor moments with calibrated momentum|Yes|
|Quantum measurement|Two disjoint gain equalities exclude a capped flat replica. Universal transport alone is degenerate.|Recorded phases plus supplied standards|Signed chord measurements with controlled gains|Yes|
|Statistical mechanics|The inferred area slope changes sign with spectral cuts. The target 1/36 fails.|Order orientation only|Background diamond boundary and density|Yes|
|Strong and nuclear|An unknown nuclear moment spoils the inferred radius. No hadronic binding prediction.|External spectral reference|Point-nucleus model and scattering units|Yes|

**Decision.** Keep the passive model as a comparator. The scalar extension offers linked ways to falsify it, costs one additional coupling, and has no detected advantage. Neither gravity nor the entropy calculation removes the sampling intensity. The manuscript stays on hold.

![Area slope intervals and calibrated ranging](tests.svg)

## What can be tested together

* [Gravity and data](gravity.md). The same scalar charge fixes the exponents for local drift, cosmic redshift, GW propagation and growth. If spacing tracks the local Planck length, two equal physical four-volumes must have mean count ratio $(d_L^{GW}/d_L^{EM})^{-4}$. At the Cassini endpoint this is a 33.38 ppm deficit at redshift one. A constant Jordan density predicts zero. There is no demonstrated counter for the microscopic events. The distance comparison favors zero coupling, with only +.00149 in χ² at the endpoint after fitting B.
* [Matter and active source](matter.md). Infer two masses from recoil and two lengths from scattering. A parameter-free combination gives 3/8 in the supplied Coulomb model. At finite momentum it can be grossly ill-conditioned. A prescribed spherical source passes its low-frequency test. Another conserved stress with the same density and energy flux can eliminate the scalar wave. The source requires an independent stress measurement. A Gaussian switching check uses the constant term of the charge response to expose a hidden bandwidth error.
* [Entropy and geometry](scale.md). Changing only a regional spectral cut at 1,024 sites can move the four-copy slope from +.0601 to −.3544. Interval occupancies reduce the curvature and dimension ambiguity in the population means. Single-order estimates are weak. [Raw slope intervals](entropy.log) and [ranging trials](transfer.log) give both figure series.

## Count of inputs

Keep [LAW-0350's accounting](../LAW-0350/candidate.md). The four local physical inputs are intensity, curvature, G and charge. With ordinary matter included, 21 baseline constants plus recording intensity give 22 before neutrino extensions. Replacing the cosmological term by the dust potential normalization and adding β gives at least 23 on the selected branch. The initial scalar mode, state and boundary conditions need specification. This count excludes independent laboratory settings and cosmic matter density. Adding a new charged species or untuned vacuum term can cost more. The conditional count relation fixes relative evolution only. The 3/8 identity, area benchmark and channel coefficients yield no reduction of the baseline parameters.

## Reproduce

[Protocol](protocol.md) · [Supplement](supplement.md) · [Agent B follow-up](review-plan.md) · [Independent review and scope](review.md) · [Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0351.zip) · [Hash](../../archives/LAW-0351.sha256) · [Clean log](../../archives/LAW-0351-clean.log) · [Next](../../LAW-0351-handoff.md)

Use Python 3.12, the [pinned packages](requirements.txt), and Lean 4.19.0 with compiled mathlib v4.19.0 and its dependencies on an absolute LEAN_PATH. From a fresh extraction in LAW-0351 run

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

With --skip-lean only the Lean rerun is skipped. The archive includes the compressed survey projection. To rebuild that input separately, run python compress.py DATA_DIRECTORY in a copy with the four parent data products or network access. Cross-study links refer to the repository.

[38 Lean statements](Trace.lean) · [Axiom log](Trace.log) · [Z3 models and exclusions](gates.py) · [18 UNSAT, 11 SAT](gates.log) · [Growth and survey](gravity.log) · [Detector and material results](probes.log) · [Intervals](dimension.log) · [Entropy reviewer](reviewer.log)
