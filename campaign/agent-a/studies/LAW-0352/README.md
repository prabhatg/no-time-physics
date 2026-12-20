# LAW-0352 · Can the same matter generate gravity, vacuum energy and a measurable wave?

|Sector|Result|Duration source|Length source|Fundamental metric with equal records?|
|---|---|---|---|---|
|Gravity|A joint lower bound excludes the unsubtracted fermion remedy under the stated assumptions. No value of G derived.|Metric and propagation time supplied|Metric and cutoff supplied|Allowed|
|Vacuum and cosmology|The four-extra-Weyl floor exceeds the reference by about 122 orders. Retire the dust scalar after the pulsar test.|Background expansion and timing records|Supplied cosmological scale|Allowed|
|Dark matter|One extra Weyl beyond three right-handed states fixes the sign. The frozen 1 keV relic badly overproduces matter.|Thermal history supplied|Background transport and temperatures|Allowed|
|Clocks|The quantized elastic mode gives a recoil clock. Its frequency changes with shear at fixed longitudinal speed.|Line and phase records with supplied Hamiltonian|Body geometry supplied to generator|Allowed|
|Distance|The first elastic scattering zero gives a radius independently of the transition gap.|No flight time required|Momentum records with shape, local flatness and ℏ supplied|Allowed|
|QFT|A scalar curvature improvement changes the bulk coefficient while its trace vanishes on the flat massless shell.|Background spectral and switching time|External momentum and curvature scales|Allowed|
|Gauge and charge|Each vector with ghosts contributes −4. A non-Gaussian charge detector mimics a different curvature.|Controlled gaps and waveform|Supplied field geometry|Allowed|
|Particles and masses|Strict positivity plus massless volume cancellation costs 57 hidden fields beyond the three singlets in the tested class.|Background fields|Mass scales and cutoff supplied|Allowed|
|Quantum measurement|The signed array with two disjoint gain equalities excludes a factor-two flat replica. Universal rescaling survives.|Phase, recoil and gain records|Calibrated chord or scattering records|Allowed|
|Statistical mechanics|Compatible regional restrictions still reverse the area slope. Close this entropy calibration.|Order only for the commutator, driven mode uses supplied time|Order restricted using supplied regions and density|Allowed|
|Strong and nuclear|Quark and gluon curvature weight is +4. Two nuclear equations of state give different radial scalar emission.|Mode frequency relative to asymptotic metric time|Supplied equation of state, mass and areal coordinate|Allowed|

**Decision.** The same matter action must pass three different tests. Its vacuum term sets the homogeneous source. Its curvature response sets the Einstein coefficient. Its dynamical stress drives the radiation. A spectrum that improves one test can fail another. The surviving reference remains GR and ordinary matter with an independent sampling intensity, 22 inputs in the earlier pre-neutrino ledger. There is no evidence for a new unified theory. The manuscript remains on hold.

## Main result

Let w count extra Weyl fermions beyond the 45 ordinary ones. With their squared masses in cutoff units bounded by $10^{-6}$ for the ordinary 45 only, the common positive proper-time cutoff, no independent volume or Einstein terms, and Higgs coupling $0\le\xi\le1/6$, [the bound](spectrum.md) for positive induced G is
$$
\rho_{\rm loop} G_{\rm ind}^2\ge\frac{9/2}{2401/(31-90\,10^{-6})+w}.
$$
The inequality allows arbitrary masses for the extra fermions. With three right-handed neutrinos and one additional dark Weyl the lower bound is .055247, compared with a reference near $1.13\,10^{-123}$. This excludes that **specific generation mechanism**. It leaves dynamical cancellation, additional bosons and independent renormalized terms open. The calculation does not derive a Euclidean regulator from the causal order.

![Numerical stellar transfer and paired entropy slopes](tests.svg)

## Independent physical tests

* [Elastic body and clocks](matter.md). The free-boundary stress has a calculable correction of order longitudinal sound speed squared at low speed. It also depends on shear. A uniform body transfers its radial frequency to an independent scattering zero. The finite pump control counts interaction and bath energy.
* [Relativistic radial source](star.md). For 1.4 solar masses the SLy and APR4 fits give 3.014 and 3.492 kHz. Per unit squared surface fraction the scalar power relative to a static scalar force scale is .635 and .942. Omitting the metric response increases the predicted amplitude by 14.7% and 13.6%. These are forecasts for a weak scalar comparator with prescribed stellar structure.
* [Independent timing and regional entropy](records.md). The held-out pulsar comparison does not support the extra scalar. Matched nested regions change slope sign in all 11 of 11 jointly finite hosts at each of the two larger sizes. No Maxwell entropy or universal spacing follows.

## Evidence and replay

[Agent B #745](https://github.com/prabhatg/no-time-physics/pull/745) · [Frozen protocol](protocol.md) · [Review and limitations](review.md) · [Lean](Source.lean) · [Audit](Source.log) · [Z3](gates.py) · [Models and verdicts](gates.log) · [Weights](weights.log) · [Elastic tests](ball.log) · [Energy and ruler](exchange.log) · [Stars](star.log) · [Regions](regions.csv) · [Intervals](regions.log)

[Archive](../../archives/LAW-0352.zip) · [SHA-256](../../archives/LAW-0352.sha256) · [Clean extraction](../../archives/LAW-0352-clean.log) · [Manifest](MANIFEST.sha256) · [Next comparison](../../LAW-0352-handoff.md)

Use Python 3.12, the [pinned packages](requirements.txt) and Lean 4.19.0 with compiled mathlib v4.19.0 and its dependencies on an absolute LEAN_PATH. From the extracted LAW-0352 directory run

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean option skips only Lean. Published observational summaries, synthetic seeds, stellar inputs, frozen decisions and the numerical tolerance rules are in the archive. No survey download is needed. Older study links refer to the repository.
