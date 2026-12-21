|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Flat balls fix a conformal coefficient. Changing the curvature coupling survives.|Modular parameter|Ball radius supplied|
|Vacuum and cosmology|Control. Adding a constant to K cancels in Z. No vacuum offset measured.|Chosen vacuum|Fixed cut|
|Dark matter|Control. Smoothing halves a π/2 source response. No missing mass inferred.|External drive|Written grating|
|Clocks|Moved. L=6 rate and density transfer to L=10 with .00194 nat residual.|Exchange standard|Ring sites|
|Distance|Moved. At radius 64.5 the angular cutoff moves the fit from .16652 to .16036.|Wave speed input|Spacing supplied|
|QFT|Deep. Seven unique optima all shift the site density. Three scalar losses can tie.|Modular flow|Known supports|
|Gauge and charge|Control. Fixed normal flux has zero variance. A sum over distinct fluxes can fail this.|Static sector|Cut algebra input|
|Particles and masses|Moved. A dimer plus the first triplet leaves one scale. A pulse tests it.|Calibrated pulse|12-site ring|
|Quantum measurement|Data. Detection at .001 cannot explain the held-out bond shape.|Circuit settings|Ion labels|
|Statistical mechanics|Moved. Test eight-site Gibbs models in 1,389 ideal readouts at 90% power.|Repeated preparations|Measured sites|
|Strong and nuclear|Proxy only. Triplet excludes the spin-two parent direction. Nuclear binding untested.|Exchange unit|Four-site windows|

# LAW-0398 · Does vacuum entanglement pick the energy density gravity needs?

**It can distinguish local densities. It cannot identify how an independent metric perturbation couples.** Two scalar actions with different curvature couplings give identical flat vacuum data. The strongest positive result is a conditional conformal coefficient of 1/6. The inverse-Newton benchmark stays at 1.326% and the portfolio stays at **15 supplied, 20 including early inputs, zero independent constants derived**. Manuscript on hold.

[Predictions before scoring](protocol.md) · [Agent B review of 0397](https://github.com/prabhatg/no-time-physics/pull/841) · [Theorems](theorems.md) · [Parameter ledger](parameters.md) · [Challenges](audit.md) · [Review brief](../../LAW-0398-handoff.md)

![Interacting ring and scalar cutoff comparisons](results.svg)

## The proposed common law

Let one local energy h drive evolution, its weighted sum generate a vacuum interval's modular flow, and the same weighted density couple to a small imposed lapse. For a density change A_j−A_{j−1}, total energy on a ring stays fixed. Weighted sums see gradients. This gives three distinct experiments measuring total energy, the entanglement Hamiltonian and coupling to an external source. Agreement between two requires a test on the third.

**Correction to 0397.** B showed that the vacuum itself distinguishes the smoothed rival when each candidate is required to reproduce a curved modular profile. The state has the same intrinsic flow under a density relabeling, but the proposed local representations can be checked against it. A single divergence can contribute even for a linear weight. [Ten Lean results](theorems.md) give the precise boundary statement and counterexamples.

## What the vacuum selects

1. [Interacting chain](spin.md). At J₂=.20 all seven interval projections have a unique best fit within the full three-site SU(2) divergence basis modulo identity, conditional on verified numerical rank. None recovers the starting site density. At N=20, L=8 relative entropy falls from .005178 to .001028 nat. The weakest scale-profiled curvature rises from .112 to .193 across L=6 to 10. Training at six and freezing the rate and density reduces the ten-site loss from .006403 to .001935. An exploratory rival matches the three **baseline loss values** on the 20-site ring to 10⁻¹². That failure of identification by losses does not survive transfer to both smaller rings.
2. [Scalar ball](ball.md). The completed conformal stress obeys the interior stationarity equation with ξ_m=1/6. In the infinite-wall-distance radial s wave, n=128 gives .166666707. At a finite cutoff including angular modes through n the global projection drifts. A fitted surface term changes the answer again. The [flat-equivalent actions](scalar-audit.md) keep ξ_g free. Imposing equality on all four Higgs components would give −3.979% instead of +1.326% in 0173's proper-time convention.
3. [Parent cone](dimer.md). Frustration-freeness explains the surviving family. At twelve sites the exact axes are −1/2 < γ < 3 and η > −1, each with the other coefficient zero. The coupled boundary follows a Schur complement. A second dimer gives no further constraint. The first excited triplet leaves only the scale. A calibrated phase pulse recovers it with an external clock. Stationary mean currents alone fail.

## Real data and prospective tests

[The 600 global strings](readout.md) give a held-out shape −.11596 ± .02195 against an ideal zero. Even correlated detection errors at .001 per ion can move it by at most .00396. The authors' homogeneous channel plus that detection allowance has lower bound −.05345. The split reuses previously inspected data. Simple attenuation also cannot lower the population maximum-entropy projection by .493 nat. The actual published noise-mitigated estimation uses 243 bases. These three bases demonstrate a discrepancy while leaving the division between preparation and reconstruction uncertain.

[Experimental budgets](lab.md). At L=8 count at least 844 votes in 1,389 independent ideal Z readouts to reject smoothing. Power exceeds .90 over the specified ±1% rates. At L=10 the corresponding design uses 1,318. With separately calibrated 1% flips include the reference preparations. A π/2 spatial grating needs seven transfers in twenty trials at the stated control accuracy. It measures what the apparatus couples to. A programmable spin filter by itself gives no gravitational calibration.

## Decision and next comparison

The [earlier-work check](audit.md) rules out claiming a new derivation of conformal improvement. Both emergent and fundamental descriptions can encode the identical record law. The measured-ion likelihood ratio for that pair is one, whatever the detection nuisance prior shared between them.

**Proposed LAW-0399.** Test a spatially varying source with an independent reference for the metric perturbation. For a static lapse variation the physical scalar improvement contributes +ξ_g q² times the Fourier component of φ². Calibrate the source with a separate clock and the universal zero-momentum response. Hold out two nonzero momenta and a second matter species. Allow a rival with a spatial transfer function matched on the reference and a local curvature counterterm. If both still pass, identify which extra measurement is necessary. Without that reference, report a controller test. On the ion side repeat the full published estimator on a known target with blinded calibration labels.

## Replay

Use Python 3.12, [pinned dependencies](requirements.txt), Lean 4.19.0 and matching mathlib in LEAN_PATH. The [workflow](../../../../.github/workflows/law-0398-check.yml) gives an isolated setup. From campaign/agent-a/archives run

~~~bash
sha256sum -c LAW-0398.sha256
d=$(mktemp -d)
unzip -q LAW-0398.zip -d "$d"
cd "$d/LAW-0398"
bash verify.sh
~~~

The manifest covers the study files. For a Python-only replay use bash verify.sh --skip-lean. The comparison first checks identical text. Decimal entries alone permit 2×10⁻⁷ absolute plus 10⁻⁸ relative differences across platforms. Integer counts, nonnumeric fields, Lean axiom lists and SVG must agree exactly. This printing tolerance is separate from assertions inside the scripts. [Inputs and license](readout.md) · [Cumulative rows](milestone.tsv) · [Clean log](../../archives/LAW-0398-clean.log).
