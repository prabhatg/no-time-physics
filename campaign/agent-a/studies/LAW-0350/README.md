# LAW-0350 · Can a causal order, a clock and a quantum field measure the same curvature?

|Sector|Result or unchanged limitation|Duration source|Length source|Equal-record metric allowed?|
|---|---|---|---|---|
|Gravity|One conditional pair probability identifies Hτ in a 4D de Sitter diamond. G and the field equation remain inputs.|Order shape and count with calibrated density, or external gap|Overlap and count with density|Yes|
|Vacuum and cosmology|The pure constant-H expansion fails the joint distance test. The local patch has no prediction for the vacuum offset.|Count shape locally, supplied history for surveys|Local chords or supplied cosmological distance model|Yes|
|Dark matter|The equal-copy and fixed reheating examples miss the target or use it as calibration. No new species.|Background expansion|Mass and horizon inputs|Yes|
|Clocks|Curvature classification passes. Many lower-branch durations are missing near the flat boundary.|Ordered pairs and density. Detector gaps are separate standards.|No ruler required for count clock|Yes|
|Distance|Independent overlap comparisons separate the legacy branches. Sparse small-interval lengths fail.|Precedence only for volumes, calibrated ticks for echoes|Three counts plus density and inferred curvature, or calibrated echo|Yes|
|QFT|Finite excitation differences give a polynomial relation. Local acceleration can duplicate the vacuum readings.|Supplied state, gap and switching clock|Worldline geometry supplied|Yes|
|Gauge and charge|An inertial thermal rival matches scalar readings but changes the spatial current. No gauge group derived.|External transition gaps|Supplied detector axes and frame|Yes|
|Particles and masses|The neutral mass operator helps predict stress. No particle mass generated.|External field and gap scale|External mass scale or order benchmark|Yes|
|Quantum measurement|A six-event test excludes calibrated flat vacuum replicas. A factor-two gain spread and clock rescaling permit one.|Recorded coincidences plus externally controlled standards|Field correlations or calibrated echo|Yes|
|Statistical mechanics|An ordinary heat bath fails the joint current test. The earlier added sign transition is unchanged.|Thermal response on background trajectories|Background trajectory geometry|Yes|
|Strong and nuclear|Center charge tests pass. No four-dimensional binding or integer mass prediction.|External|External lattice and material scale|Yes|

**Decision.** Keep the local test theory and reject its extrapolation as an empty constant-expansion universe. No active microscopic dynamics has survived all the previous tests. A fundamental geometry with a passive point process competes exactly on the current survey observables. The research manuscript remains on hold.

[One-page candidate and parameter count](candidate.md) · [Experiments and real data](data.md) · [Independent review](review.md)

![Ordering fraction and finite detector response](separation.svg)

## What changed

* [Order](geometry.md). Two universes agreeing on six mean volumes give comparable-pair probabilities .101889 and .122199 in their largest interval. The minimum nontrivial induced order has two events. With 1,024 points per trial we distinguish the branches in 482 and 480 of 512 trials. For the same preparations, only 12 and 18 lengths land within 15%. Reconstructing the geometry demands more than classification.
* [Independent transfer](response.md). Let b₂, b₃, b₄ be measured normalized subleading coefficients of finite de-excitation minus excitation spectra for the mass operator, charge density and energy density. The first two fix H² and the common switching variance in this model. The third must satisfy **5 b₄ = 21 b₃ − 35 b₂** regardless of constant detector gain. A noncommon switch gives an exact alias. Tested with synthetic responses. No actual joint observation.
* [Spatial rival](array.md). Four equal-lapse stations with measured lags reject a flat common-boost configuration. Six separated correlator samples also reject arbitrary flat vacuum trajectories with calibrated gains. An explicit flat conformal replica survives with unequal gains and clock rates.
* [Milestone](data.md). A reconstruction of the published Pantheon+ and DESI DR2 covariance projection gives Δχ²≈15,248 for a globally empty de Sitter history versus the fixed flat reference. The candidate on the reference history has zero difference. The earlier nine stochastic settings remain disfavored by this conditional score.

## Reproduce

[Protocol](protocol.md) · [Additional gates](challenge.md) · [Milestone plan](milestone.md) · [Order.lean](Order.lean) · [Axiom audit](Order.log) · [Z3](gates.py) · [Verdicts](gates.log) · [Interval bounds](bounds.log) · [Cross-root certificate](cross.log) · [Trial counts](order.csv) · [All rates](order.log) · [Responses](response.csv) · [Switch tests](response.log) · [Calibration sensitivity](errors.log) · [Array](array_test.log) · [Survey check](sky.log)

Use Python 3.12, the [pinned packages](requirements.txt), Lean 4.19.0 and compiled mathlib v4.19.0 on an absolute LEAN_PATH including dependencies. Extract into a clean directory and run

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

The option --skip-lean runs all other checks. Both Lean modules compile in a temporary directory. The archive contains the compressed normal equations and the hash-checking source for optionally rebuilding them using python compress.py DATA_DIRECTORY in a separate working copy with the original data or network access. The default replay needs no survey download.

[Checksums](MANIFEST.sha256) · [Archive](../../archives/LAW-0350.zip) · [Archive hash](../../archives/LAW-0350.sha256) · [Clean replay](../../archives/LAW-0350-clean.log) · [Next comparison](../../LAW-0350-handoff.md)
