# LAW-0363 · Does the same causal order give a wave equation and its inverse?

|Sector|What changed and what to test|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|[Composition](bulk.md) depends on null focusing even at R=0. Test two drives. The wrong induced sign in 0362 stands.|Background conformal evolution|Given metric and smoothing length|Yes|
|Vacuum and cosmology|[Four-event test](null.md) separates radiation expansion from conformal transmission. Expansion history and Λ remain free.|Supplied expansion and trigger history|Supplied conformal distances|Yes|
|Dark matter|A [massive mediator](phys.md) can copy constant-curvature spectroscopy. Test a varying background. No relic abundance.|Background dynamics|Range and cavity supplied|Yes|
|Clocks|[Separate count calibration](phys.md) needs two independent hosts for a .2% design target. Test inter-mode drift.|Relative duration from counts, given density|Host geometry supplied|Yes|
|Distance|[Independent radar inversion](phys.md) exposes curvature bias. Test reflector dwell with another mark.|Return records, supplied propagation rule|Relative span from counts and null records, density and shape supplied|Yes|
|QFT|[Finite inverse obstruction](rival.md) survives all link powers. [Positive projection](carrier.md) works in radiation but fails across histories.|Order for retarded composition, external phase law|Spacing and metric supplied|Yes|
|Gauge and charge|A number-preserving hidden channel can conserve charge only with compatible ports or compensating support. Check missing charge.|Phase and launch records with external reference|Prescribed paths|Yes|
|Particles and masses|[Three modes](phys.md) test dispersion. A curvature-dependent mass remains ambiguous. No spectrum derived.|Mode records and calibrated clock|Cavity and gap scale supplied|Yes|
|Quantum measurement|[Arrival test](carrier.md) gives 1 versus 140/201 at equal coherent amplitudes. Count all heralds.|Ordered launch and receiver records, external gate|Given optical path|Yes|
|Statistical mechanics|[Same-order ensemble means](bulk.md) factor along strict chains. Fixed counts need a different law. Distinguish shared phase memory from reset.|Order records and external resets|Specified exposure volume|Yes|
|Strong and nuclear|Scalar attenuation commutes with prescribed color transport. No new confinement or binding prediction. Test tagged versus inclusive channels.|External pulse sequence|Externally assigned paths and hadronic scales|Yes|

**Decision.** Reject the direct empty-link propagator as a universal inverse of the geometric layer equation. The decisive case is an expanding radiation geometry. It has zero scalar curvature, yet the two driven continuum residuals are **−1.0054% and −0.5417%** of a unit source. Adjusting the scalar curvature coupling cannot change either. The failure concerns this particular transfer rule. It leaves the existence of other order-based field theories open.

![Residual of the equation applied to the direct response for two drives](inverse.svg)

## Why the discrepancy matters

A single matter action should predict both how a field propagates and which source its measured response reconstructs. [LAW-0303](../LAW-0303/README.md) and [0362](../LAW-0362/README.md) had already identified a difference of curvature couplings. Their constant-curvature argument misses the variation of the volume near a light ray. In flat spatial FLRW the relative direct amplitude is
$$
 H(t,s)=\frac{a(t)a(s)}{\sqrt{6\int_0^1 u(1-u)a(s+u(t-s))^4\,du}} .
$$
Equality to one on **every** interval forces reciprocal-affine a in this smooth family. [Independent calculation](null.md). In the de Sitter test the original R/3 correction survives. In radiation the transport contribution alone survives. The [continuum repair](bulk.md) divides by H and adds the retarded R/3 interaction. A second-order differential solver agrees to $10^{-11}$ with the repaired integral equation for all eight drives and backgrounds. This needs a geometry history that a single empty link cannot furnish.

[Finite histories](sample.md) and [exact mean composition](bulk.md) agree within 1.43 Monte Carlo standard errors for six readings. At the coarse simulation scale a gain fitted in flat space recovers only .55155 ± .00191 in radiation. That number must not be substituted for the small-spacing limit. [Counterexamples](rival.md) show that even recording every endpoint link power, both mixed products and a second layer moment can leave the finite inverse ambiguous. One pair gives +2940 and −2304 at unit retention. The full order retains more information.

## A test with two possible outcomes

For four collinear stations with $a=1+t$ and conformal times 0, 1/3, 2/3 and 1, the [gain-canceling ratio](null.md) of normalized signed transmissions is **1.0360646** under direct links versus 1 for factorized transport. The error envelopes remain disjoint below .4428% per arm. This is a theoretical sensitivity requirement, with no demonstrated laboratory sensitivity to spacetime discreteness.

An [exact phase construction](carrier.md) matches every mean amplitude during radiation expansion with an unseen random phase. An equally calibrated unitary projection instead routes a fraction 61/201 away from the observed port when the scale doubles. Measure both arrival and coherence. On an expansion that comes to rest, three transmissions violate a necessary Gram inequality for a common normalized passive mode. This narrows the proposed quantum interpretation and does not exclude general retarded field responses.

**Time and distance.** A clock count and separate radar count recover conditional ratios. A simultaneous rescaling of density and geometry leaves both count laws unchanged. An unnoticed delay can imitate additional distance without changing the clock. [Cavity, energy and detector audit](phys.md). Temporal evolution with a fundamental metric, calibrated emergent spatial distances and a relational order description all remain compatible at matched record statistics.

## Review and replay

[100-study synthesis, challenges and inputs](audit.md) · [0263–0312](early.md) · [0313–0362](recent.md) · [Design](protocol.md) · [Lean](Inverse.lean) · [Z3](gates.py) · [Next study](../../LAW-0363-handoff.md)

Use Python 3.12 with [pinned packages](requirements.txt), x86-64 Linux with extended long double, g++ with C++17 support, Lean 4.19.0 and Mathlib v4.19.0 on LEAN_PATH. Run **bash verify.sh** after extracting. The [script](verify.sh) checks hashes and regenerates nine outputs including the figure and a transient compiled sampler. [Comparison](compare.py) requires identical solver output and SVG, with 2e−6 relative or 2e−10 absolute tolerance for other numeric tokens. The 42 Lean dependency lines must match exactly. **--skip-lean** omits only the kernel rerun. Replay uses no network once dependencies are present. Historical links resolve in the repository.

[Archive](../../archives/LAW-0363.zip) · [Checksum](../../archives/LAW-0363.sha256) · [Clean replay](../../archives/LAW-0363-clean.log). Manuscript held.
