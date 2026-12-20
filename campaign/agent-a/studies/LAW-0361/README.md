# LAW-0361 · Can the order's wave operator determine Newton's constant?

|Sector|What changed and the falsifier|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|[Induced coupling](gravity.md) near 1.38 for one field choice fails scale independence. A [sink swap](instrument.md) gives signed tidal contrast. Test another material and curvature coupling.|External evolution, prepared clock|Metric, spacing, smoothing and trap radii supplied|Yes|
|Vacuum and cosmology|The Einstein moment can converge while the volume moment diverges. Fixed volume removes the latter from restricted variations. A free Λ and a curvature ambiguity remain. Test stress with support.|Externally specified state and histories|Metric four-volume supplied|Yes|
|Dark matter|A fourth light singlet keeps the Einstein sign positive through conformal coupling. Test stability, abundance and clustering. No new population. [Universal diffusion transfer](../LAW-0360/diffusion.md) still fails.|External thermal history|Density and mass scales supplied|Yes|
|Clocks|[Separate phase detector](instrument.md) realizes both signs at high resolution. Sixty-four time bins reverse them. Test trigger bandwidth.|Relative durations from order counts. Rotations from calibrated phases|Supplied host and collection paths|Yes|
|Distance|[Boosted diamonds](geom.md) can have equal spans and centers but only half overlap. A remote tip signal breaks the ambiguity. An independent density standard repairs the earlier six-ruler example.|Incidence and relative clock records|Relative radar or interval lengths from records, supplied null speed and axes|Yes|
|QFT|[Finite log moment versus spectral positivity](gravity.md). A second path construction has a [growing pole](links.md) when its scales coincide. Test the inverse response and residue signs.|Retarded ordering, supplied frequency convention|Metric momentum and smoothing length|Yes|
|Gauge and charge|Vector and ghost weight −4 under the stipulated response. [Ordered loop](color.md) distinguishes trace orientation from commuting controls. A neutral device survives.|Calibrated phase pulses|Given oriented rails|Yes|
|Particles and masses|Compute field counts and threshold errors. Hidden Weyls change the sign. A negative-residue massive pole defeats a stable dispersion fit. No mass ratios derived.|Assumed gap to frequency map|Supplied mass units|Yes|
|Quantum measurement|[Two signed meters](instrument.md) use all starts without reading event counts. Memory changes joint statistics. The earlier [64-setting test](../LAW-0360/attack.md) still admits a joint analyzer.|External launch and analyzer records|Engineered paths|Yes|
|Statistical mechanics|Poisson thinning produces the spectral weights. A [dependence bound](rival.md) protects signs but leaves magnitudes free. Three outcomes carry about 1.04 nats. Test split windows.|Ordered contacts with external reset|Supplied exposure regions|Yes|
|Strong and nuclear|Quark plus gluon heat weight +4. SU(3) orientation contrast −.04237 in a prescribed loop. Neutral qutrits copy it. The [pion radius](../LAW-0358/probes.md) discrepancy and binding remain open.|Externally supplied phases|Loop geometry and hadronic scales supplied|Yes|

**Decision.** The same four signed layer weights can drive an independent detector and define a calculable integral for the Einstein term. The [integral](moment.md) lies between **6.830807869 and 6.831372182**. The interpretation as an absolute prediction of gravity fails. The sign and normalization still depend on the curved operator, field content and scale assignment. More fundamentally, the finite individual moment is incompatible with an ordinary positive scalar spectrum plus a constant contact under the stated determinant prescription.

![A relay changes a signed response. The spectral integral for a positive pole has a nondecaying tail.](transport.svg)

## What to test next

1. [Spectral derivation and field table](gravity.md). At three extra Weyls, minimal scalar coupling and equal lengths, the conditional BD value of $G\hbar/(c^3\ell^2)$ is 1.37963–1.37975. A second inverse response at unit Planck momentum would be .62270–.62398 relative to the local value. The free-pole rational alternative gives .81588 but has a negative spectral weight. Doubling the smoothing length changes the inferred coupling by a factor of four. These are model comparisons, with no Planck-scale data.
2. [Detector and active source](instrument.md). The direct prediction +.068172 and −.152597 appears in a receiver driven by the same marks as the clock. With an added coherent route the second reading moves to −.171393 or −.137340. The [collector](physical.md) makes locality and cost explicit. This measures an engineered interval coefficient. Establishing the response of an autonomous field remains open.
3. [Constructive alternative](gravity.md#an-exploratory-escape-by-cancellation-between-species). A cancellation between two sectors with positive scalar-type poles requires a relative contact scale 13/12 in one minimal example. The second ratio is then .90057. An [auxiliary-field counterexample](gravity.md#a-measure-counterexample-to-the-cancellation) restores the divergence with identical Gaussian probe statistics. The next test is whether any symmetry fixes the relative scales and gauge measure and produces a separated-source observable insensitive to contact changes.

## Evidence and scope

[Independent challenges and input ledger](audit.md) · [Detector design](protocol.md) · [Additional gravity design after #763](gravityplan.md) · [Lean](Transport.lean) · [Z3](gates.py) · [Next checkpoint](../../LAW-0361-handoff.md).

Use Python 3.12 with [pinned packages](requirements.txt), Lean 4.19.0 and Mathlib v4.19.0 on LEAN_PATH. Run **bash verify.sh** from the extracted directory. **--skip-lean** skips the kernel rerun. The [script](verify.sh) verifies the manifest, regenerates 12 outputs, checks the [comparison policy](compare.py) and matches 37 Lean axiom lines exactly. The figure and solver log must match exactly. Other numeric outputs allow 2e−6 relative or 2e−10 absolute. The earlier research links resolve in the repository. No external downloads are needed by the tests once dependencies are installed.

[Archive](../../archives/LAW-0361.zip) · [Checksum](../../archives/LAW-0361.sha256) · [Clean replay](../../archives/LAW-0361-clean.log). Manuscript held.
