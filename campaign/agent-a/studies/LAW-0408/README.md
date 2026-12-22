|Sector|Test and movement|Time supplied|Length supplied|
|---|---|---|---|
|Gravity|Moved. Independent .2 inverse-coupling offsets still separate the two hypotheses in the box check.|Inertial standard|Reduced Planck scale|
|Vacuum and cosmology|Moved. Both orbit potentials have positive normal Hessians. The standard tree hierarchy fails the opposite-sign test.|Static minimum|Uniform vacuum|
|Dark matter|Control. Combined spin and matter parity gives no new odd relic in the stated content.|Lifetime unknown|No halo model|
|Clocks|Control. Rescaling an exposure changes expected counts linearly. No absolute clock prediction.|Live years|Energy standard|
|Distance|Control. Varying the shared ratio by a factor two changes the inferred inverse vector scale by under 7%.|Energy clock|Z reference|
|QFT|Moved. Both spectra have gauge coefficient 73/6. An unstable renormalizable branch receives no lifetime.|RG scale only|Effective cutoff|
|Gauge and charge|Moved. Three-coupling fits and an exact cancellation of most scalar threshold dependence. Majorana mass removes charge freedom.|No duration derived|Matching scale|
|Particles and masses|Moved. Top-like neutrino Dirac mass fails the ordinary seesaw control by six orders in 3221.|Spectral standards|VEVs fitted|
|Quantum measurement|Moved. Hyper-K discovery power in the surviving model is at the background rate.|Detector live time|Fiducial target|
|Statistical mechanics|Moved. Independent scalar prior broadens the lifetime, with negligible evidence preference for shared stiffness in 3221.|Sampled exposure|Mass prior|
|Strong and nuclear|Moved. Super-K rejects aligned 421. A lepton rotation can erase the e channel alone.|Decay clock|Lattice and target calibration|

# LAW-0408 · Can proton decay distinguish two stages of Spin(10) breaking?

**Yes for the two frozen spectra. No for the proposed mass relation by itself.** A 45 that first selects the right-isospin direction (421) predicts far too many positrons. A 45 that first selects B−L (3221) puts gauge-mediated decay far beyond a decade of Hyper-K. Super-K cannot tell whether the surviving heavy scalar masses share the new ratio. The same neutron charge follows in both chains.

[Timestamped freeze](https://github.com/prabhatg/no-time-physics/commit/c9c586eb089badcd7090af02758ab4d83e0dd76b) · [Action and proof ledger](model.md) · [Score](score.md) · [Literature and cross-sector challenges](links.md) · [Register and ledger](register.md) · [Updated emergence table](emergence.md) · [Agent B brief](../../LAW-0408-handoff.md)

![Proton partial lifetimes and Super-K lower limit](results.svg)

## New proposal

Suppose every heavy scalar oscillates away from the symmetry-breaking vacuum at the same multiple of the corresponding gauge-boson mass, even after the symmetry changes. The [potential](model.md) realizes this rule as a common restoring force in canonical field coordinates. It ties 18 or 12 threshold ratios to one. An exact trace identity makes the fitted unification scale unusually insensitive to that ratio. The one-loop logarithmic slopes are −2/23 and −2/35. The data can reject the predicted lifetimes even when the shared ratio is uncertain.

This is a **local effective theory**. The familiar renormalizable tree potential has tachyonic directions in these hierarchies. Published loop corrections can reopen some cases, but no verification of this full spectrum in that theory is available here. The local effective construction assumes renormalized curvatures. Neither their radiative origin nor asymptotic freedom of every interaction follows. A scalar contribution to the decay amplitude is also omitted.

## Frozen decision

|Intermediate group|Median MI, GeV|Median MU, GeV|Median partial lifetime in years|At the 95% prior-mass gate|
|---|---:|---:|---:|---|
|SU(3) × SU(2)L × SU(2)R × U(1)|1.39×10⁸|5.92×10¹⁶|5.68×10³⁸|Survives, conditional waiting test|
|SU(4) × SU(2)L × U(1)R|1.22×10¹¹|2.04×10¹⁴|7.05×10²⁸|Fails, closed|

No draw out of 16,384 shared-ratio draws per chain fell on the opposite side of the Super-K limit of 2.4×10³⁴ years. [Intervals](box.log) verify the separation throughout the frozen scalar and hadronic boxes with gauge inputs within five standard errors. The 3221 shared/free Bayes factor is 1.00025. The enormous formal odds within 421 depend on unmeasurable Gaussian tails and should carry no physical weight. The [statistical report](score.md) explains the reconstruction and its limits.

Three issues keep this from being a model-independent proton prediction.

* The 126 leaves ordinary gauge matter parity. The additional **external** reflection in 0407 forbids the Majorana mass. This LAW explicitly chooses the ordinary parity branch, as required for the requested seesaw. [Agent B #866](https://github.com/prabhatg/no-time-physics/pull/866) independently verified the index budget.
* The low intermediate scale calls for a Dirac neutrino mass near 83 MeV, far below a top-like mass. A [three-family challenge](vac408.md) also identifies a flavor obstruction for direct matching to SM-extrapolated data. Realistic flavor running and the charged-lepton alignment are open.
* The benchmark convention assumes aligned effective Yukawas and gauge exchange. Rotating the leptons can exchange the electron and muon signals. Intermediate thresholds outside the box, extra matter, another chain or independent baryon violation require new predictions.

**Decision.** Record the conditional 3221 forecast and close the frozen 421 branch. No independent number has been derived from emergence. The existing portfolio stays at 15 supplied, 20 inclusive, one earlier conditional and zero unconditional. Manuscript held.

## Reproduction

[Archive](../../archives/LAW-0408.zip) · [Digest](../../archives/LAW-0408.sha256) · [Manifest](MANIFEST.sha256) · [Clean run](../../archives/LAW-0408-clean.log) · [Workflow](../../../../.github/workflows/law-0408-check.yml)

Verify `sha256sum -c LAW-0408.sha256`, unzip, enter LAW-0408 and run `bash verify.sh` in a Python 3.12 environment with [pinned libraries](requirements.txt), Lean and Mathlib 4.19.0. The `--skip-lean` option runs all other checks. The two standard-library audits [coeff408.py](coeff408.py) and [flavor408.py](flavor408.py) run alone. The [comparator](compare.py) permits small platform differences in the rare-event optimization and large inverse-Poisson counts. The other logs and figure compare exactly. Relative links outside the archive use the repository checkout.
