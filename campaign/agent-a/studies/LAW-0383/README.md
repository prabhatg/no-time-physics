# LAW-0383 · What can a finite event order tell us about a quantum field?

|Sector|What changed and how to challenge it|Duration source|Length source|Same-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|[Radiation patch](sectors.md) retains a 16.54% amplitude deficit. Newton normalization still missing.|Background expansion|Conformal distance and density supplied|Yes|N|
|Vacuum and cosmology|[Divergent site variance](limit.md) coexists with a finite smeared state. No vacuum stress prediction.|Order plus externally chosen boundary|Density and background diamond|Yes|N|
|Dark matter|[No new relic](sectors.md). A seesaw decay contradicts stability of the same triplet.|External thermal history|External mass and recoil scales|Yes|N|
|Clocks|[247 trials](sectors.md) resolve a 4% step change with half the marks lost under the tested design. Drift mimics it.|Order counts, laboratory clocks external|Lab geometry supplied|Yes|K|
|Distance|[197 trials](sectors.md) resolve a 5% radar change under prompt reflection. Test dwell separately.|Reader ticks|Return records plus assumed speed and reflection|Yes|K|
|QFT|[Two-density limit](limit.md) for fixed sources. [Finite data](resolution.md) cannot select stable layers at unrestricted degree.|Order for propagation, background for limit|Physical density and flat benchmark supplied|Yes|K|
|Gauge and charge|[Cancellation](sectors.md) survives refinement. Phase references still needed.|Path order|Inherited transport and external paths|Yes|K|
|Particles and masses|[Fixed mass feedback](limit.md) survives. [Spectral sign](experiment.md) excludes the positive particle interpretation at finite scale under stated assumptions.|Order with external frequency standard|Mass and density supplied|Yes|N|
|Quantum measurement|[Purity .383](sectors.md) for a reduced Gaussian mode. The 512-event SJ reading fails its accuracy gate.|Event order plus external switching|Probe support supplied|Yes|K|
|Statistical mechanics|[Reverse martingale](resolution.md) at fixed physical scale. [Thermal control](sectors.md) needs one bath.|Resolution order, no elapsed time derived|Physical base density supplied|Yes|K|
|Strong and nuclear|[Clock discrimination](sectors.md) costs two years in a specified drift model. No new binding law.|Laboratory clocks|Hadronic and nuclear matching supplied|Yes|K|

K denotes recovery or application of established physics or mathematics. N denotes a scoped negative. [Milestone history](milestone.tsv). Manuscript held.

## What changed

One retarded path rule on a random order sets a field response, a commutator and two candidate positive covariances. In a bounded flat four-dimensional diamond, **both covariances approach the same continuum reading on fixed smeared probes** as the physical and sampling densities grow. At the same time the mean site variance for sharp links grows as density to the three-quarter power in probability. Resolving ever smaller regions and measuring a fixed region are different experiments.

![The response error falls while mean site variance grows](results.svg)

The strongest limitation concerns selection. With no bound on layer number or coefficient size, stable and unstable mean equations can agree on every finite prefix of interval weights. No bounded-size order test alone can settle stability in that class. Adding a positive particle spectrum instead excludes all the regular finite-layer inverses considered here. The quantitative delay test is a proposed way to challenge the direct rule, subject to a known signal channel and timing controls. These are mathematical results and synthetic tests. No unified dynamical theory or new empirical law has been established.

[Limit proof](limit.md) · [Fixed-scale statistics and indistinguishability](resolution.md) · [Numerical results, detector and likelihood](experiment.md) · [Other sectors and separate emergence tests](sectors.md) · [Review of prior work, literature, assumptions and challenges](audit.md)

## Replay

[Protocol](protocol.md) · [First correction](normalization.md) · [Response to B #808](extension.md) · [382-ID screen](history.tsv) · [Lean](Work.log) · [Z3](gates.log) · [384 rows](trials.tsv)

Verify the [archive](../../archives/LAW-0383.zip) using its [checksum](../../archives/LAW-0383.sha256). Extract, enter LAW-0383 and run `bash verify.sh` with Python 3.12, [dependencies](requirements.txt) and Lean/Mathlib 4.19.0. Use `--skip-lean` only for the Python portion. The history screen and cross-checkpoint references need the parent checkout. [Workflow](../../../../.github/workflows/law-0383-check.yml) · [Clean log](../../archives/LAW-0383-clean.log) · [Handoff](../../LAW-0383-handoff.md)
