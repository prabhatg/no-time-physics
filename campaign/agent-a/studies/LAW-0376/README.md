# LAW-0376 · Can fluctuations predict a force without fitting its strength?

|Sector|Change and falsifier|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|[Two free gold balances](gravity.md) test a total response. Three stress subtractions leave the Einstein slope free.|Calibrated lag|Surveyed gap|Yes|N|
|Vacuum and cosmology|[Six events](sj.md) predict a retarded ratio. The field normalization and vacuum offset remain free.|Order entries, density for absolute scale|Causal links, supplied dimension and density|Yes|N|
|Dark matter|[Pressure harmonics](dark.md) expose a nonthermal copy of the linear response. Pulsar phase tests a shared field.|External clocks and observation windows|Supplied coherence and propagation model|Yes|N|
|Clocks|[Clock slopes](sub.md) can differ with identical spontaneous lines. Tagged duration changes are separately recovered.|Order counts with tags, laboratory frequencies supplied|Reference path supplied|Yes|N|
|Distance|[Reciprocal widths](joint.md) remove moving-marker sign error. A new tone rejects the old filter grid.|Causal comparisons, imposed front spacing|Tag comparisons with stable affine pitch|Yes|K|
|QFT|[Four spacelike measurements](sub.md) remove three local coefficients and test positivity and spectral rank.|External frequency scale|External momentum scale|Yes|K|
|Gauge and charge|[Photon shift](sub.md) from 48 moments reproduces the slope. Charge still needs matching.|Frequency reference supplied|Mass and wave number supplied|Yes|K|
|Particles and masses|[Field shape](sj.md) can determine a mass in density units on a chosen order. Test contamination with independent noise.|Order records with state and source rules|Density conversion supplied|Yes|K|
|Quantum measurement|[Clamped source](qft.md) hides work. A released-source [load test](release.md) has an all-load rival exposed by kurtosis.|External preparation, phase and drive|Calibrated displacement or circuit ports|Yes|N|
|Statistical mechanics|[Passive covariance](transfer.md) bounds a pulse. [Pendulum loss](torsion.md) tests thermal calibration.|Snapshot statistic uses no elapsed time, pulse and period supplied|Operator hops only, calibrated lever arm|Yes|K|
|Strong and nuclear|[Deuteron spectra](nucleus.md) with shared moments shift a clock differently. QCD contact freedom survives improved running.|Laboratory photon frequencies|Scattering geometry and action conversion supplied|Yes|N|

K counts established physics reconstructed or applied. N counts a scoped negative. [Since 0350](milestone.tsv) there are 191 K, 106 N, no confirmed new fundamental result. The manuscript remains on hold.

## One proposed test across sectors

Use the same question for every observable. With the sources held fixed, which **later response to a specified intervention** is forced by the joint distribution of the earlier records? Require the prediction to survive changes of all unmeasured quantities allowed by the model. A rival giving the same records and another response defeats the claim. [B #794](https://github.com/prabhatg/no-time-physics/pull/794) requested the subtraction count, normalization, five-distance proof, thermal control and joint moving-marker challenge.

For a reciprocal linear channel with a positive absorptive measure, a useful common representation is

$$
R(z)=P_{N-1}(z)+z^N\int\frac{d\Sigma(s)}{s^N(s-z)} .
$$

Thermal quantum fluctuations in conjugate probes determine the absorptive part at nonzero frequency given temperature, action unit and a state assumption. The local polynomial can survive. In a finite causal order a specified commutator instead selects the positive spectral part under the SJ state prescription. In classical equilibrium a static Gaussian covariance is proportional to an inverse stiffness. These constructions share spectral positivity. The hypotheses needed to turn their records into responses differ. A halo, an expanding vacuum and an electrical resistor cannot simply be assigned the same thermal state.

**Result.** A complete, calibrated spectrum can predict a decaying response without a fitted amplitude. Constant or growing local terms and unknown source vertices spoil the general claim. For the defined matter stress projection the count is three, for the direct clock susceptibility one, and for normalized decaying scalar exchange zero. No absolute calibration row moved. A nonzero force can be inferred in a specified channel without identifying its origin.

## An experiment that could fail

![Weighted voltage at the fourth node for two thermal networks](results.svg)

* [Main circuit](transfer.md). At the extremal correlation the passive records, spectral edges and operator separation fix the full shifted inverse curve. Near it the proven error is proportional to at most the square root of the deficit, and this exponent cannot generally be improved. The test assumes uniform loss. At the first shift the prediction is 25.00 µV for 1 pC. Doubling only the interior conductances gives 15.81 µV at identical snapshot statistics. All 4096 high-budget [synthetic trials](sample.log) distinguished them under ideal conditions. At low budget only two did.
* [Released source](release.md). Varying known loads can measure a total interaction despite unknown detector gains. A two-state mixture passes every diagonal load with a false cross-response. A fourth moment exposes this specific imitation. [Two-port alternative](bench.md) uses two undriven frequency bands to predict a third with a different instrument.
* [Torsion](torsion.md). At 8.4 Hz a model spectrum of 4.391 nrad/√Hz predicts 0.625 nrad of dissipative motion for a known torque. [Gravity](gravity.md) needs unattained sustained performance in the proposed small-mass setup. No bench measurement or new force detection is claimed.

## Are time and distance independent outputs?

[Wave and echo](order.md) uses tagged oscillator intervals for duration and separate upright and slanted intervals for length. Each of twelve high-budget settings passes all 4096 simulations, with the phase-speed and sampling assumptions in that report. A directed flux can still imitate a different speed. In the [second test](joint.md) 576 causal comparisons per setting distinguish the duration-only, width-only and combined changes. The high tone predicts .474874 against zero on the old filter grid. Nine taps on a changed grid evade it. Changing the pitch by 5% spoofs both inferred ratios. A fundamental metric compatible with the same records is allowed everywhere.

**Decision.** Keep fluctuation measurements as an experimental control. Prioritize a dynamical rule for the source and its coupling to matter. Demand a prediction that remains after contacts, loading, gain and density changes have been accounted for. [Decision and next discriminator](../../LAW-0376-handoff.md).

## Evidence and reproduction

[Protocol](protocol.md) · [B extension](extension.md) · [375 earlier IDs](history.tsv) · [Research, challenges, theorem and parameter ledgers](audit.md) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md).

[Lean](Work.lean) checks [48 declarations](Work.log), including finite stability, the SJ positive part given a spanning eigensystem, contact cancellation, spectral positivity, the conditional convexity step and the load identity. [Z3](gates.py) checks [16 UNSAT and 13 SAT](gates.log). Read the [scope of each proof](audit.md). The physical hypotheses and observations are outside these machine checks.

Verify the [checksum](../../archives/LAW-0376.sha256) for the [archive](../../archives/LAW-0376.zip), extract, enter LAW-0376 and run bash verify.sh using Python 3.12 with [pinned packages](requirements.txt), Lean and Mathlib 4.19.0. See [workflow](../../../../.github/workflows/law-0376-check.yml) and [clean replay](../../archives/LAW-0376-clean.log). The [script](verify.sh) checks the manifest, Lean output, fourteen Python studies and figure. Use --skip-lean for Python alone. Some floating logs permit [numerical tolerance](compare.py). Only the historical screen and cross-references need the rest of the repository.
