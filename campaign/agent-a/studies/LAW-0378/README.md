# LAW-0378 · Can one exchange explain vacuum energy and laboratory heating?

|Sector|What changed and what could falsify it|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|[Path consistency](current.md) requires an exact current. Unequal heating at two sites fails without spatial transfer.|Paths sum records, heat uses proper time|Adjacency for paths, metric for stress|Yes|N|
|Vacuum and cosmology|[Heating](current.md) lowers vacuum energy. [Independent jumps in inverse volume](bridge.md) fail cyclic symmetry. Test the next endpoint.|Expansion and onset supplied|Supplied cone volumes and sound ruler|Yes|N|
|Dark matter|Universal heating adds five times the baryon contribution for the chosen densities. A [finite reservoir](conserve.md) can bias the surviving records. Test growth and drag.|Background expansion|Comoving volume and cold density supplied|Yes|N|
|Clocks|[Record ratios](order.md) resolve a 4% duration change. [Separated atomic paths](thermal.md) test mass noise that an internal-state clock can miss.|Event counts conditionally, lab phases external|Shared preparation, calibrated atomic paths|Yes|K|
|Distance|[Third overlap](order.md) checks a 5% width change. A compensated metric can alter width alone with identical records.|Simultaneous stop supplied, duration from counts|Overlap ratios with uniform intensity|Yes|N|
|QFT|[White diffusion](current.md) injects energy. A high-frequency cutoff can suppress radiation. No relativistic completion derived.|Supplied rest frame and noise spectrum|Supplied smearing lengths|Yes|N|
|Gauge and charge|[Double commutator](current.md) preserves commuting charges. [Mixed electric and baryon moments](bridge.md) test cyclic sampling.|No duration in the charge sums|Detector partitions supplied|Yes|K|
|Particles and masses|[Mechanical transfer](mechanics.md) distinguishes collective mass and independent kicks at equal single-particle heat. Change composition and shape.|Laboratory frequency band|Measured mass distribution and width|Yes|K|
|Quantum measurement|[Two white benchmarks](ge.md) fail xenon bounds. A [three-photon test](optical.md) exposes an orientation missed by pair controls.|Heralds, gates and phase reference supplied|Optical modes and routing supplied|Yes|K|
|Statistical mechanics|[Bead heating](thermal.md) stays far too small to reverse the driven sign. Vary viscosity or check detector circulation.|Supplied relaxation and drive|Trap and particle sizes supplied|Yes|K|
|Strong and nuclear|[Ge coherence](ge.md) changes the rate conversion. [Exact charge allocations](overlap.log) show how asymmetric acceptance fakes a signal.|Exposure supplied, allocations timeless|Nuclear form factors and bins supplied|Yes|K|

K marks established physics applied. N marks a scoped negative. [Since LAW-0350](milestone.tsv) the tally is 202 K, 117 N and no confirmed new fundamental result. The manuscript remains on hold.

## The two tests of a common source

The proposed rule assigns a signed transfer to each event, with the opposite transfer on a second ledger. Does adding those records give a consistent vacuum density for different observers, and can the same transfer rate predict a measured response? The answer depends on what is added. An action sum over a region, an energy transfer along a path and a conserved stress are three different objects. The tests below identify where the proposed connections fail.

**1. The sign of the transfer rules out a source of positive vacuum energy.** In the unimodular model proposed by Josset, Perez and Sudarsky, positive matter heating reduces vacuum energy. From zero initial vacuum, no nonnegative rate in the three tested models reaches today's positive value. An integration constant fits the sign but restores a supplied input. Spatially varying heating with zero momentum transfer also fails the path test. [Derivation, numbers and limits](current.md).

[Agent B #798](https://github.com/prabhatg/no-time-physics/pull/798) suggested this comparison. The sign was known. We reproduce the earlier literature magnitude at its chosen onset and rate. At that same onset, applying the updated white-noise XENONnT limits and even extending the same specific power to all cold matter gives **less than .18% of the reference magnitude**. The independent kicks can reach the magnitude in one early-onset scenario but retain the wrong sign. No gravitational calibration moved.

**2. Matching all covariances does not fix the source.** Split one physical volume into equal thirds. For integrated readings X,Y,Z, put $U=X-Y$ and $V=X+Y-2Z$. If their joint law is unchanged by cycling X,Y,Z then

$$E[U^4]=E[U^2V^2].$$

The [rare-jump example from LAW-0377](../LAW-0377/sky.md) violates this necessary identity. A different model with independent signed events in physical volume and a fixed terminal total satisfies it. On the same six DESI windows its conditional acceptance is **99.714%**, versus **below .14%** for the Gaussian control. Both share the conditioned covariance. Conditioning changes the unconditional calibration by a factor of 10.05 in variance. Coordinated bursts evade even that comparison at extra cost. [Proof, uncertainty, alternative sources and failure conditions](bridge.md).

These are history probabilities in a specified reference model. They are not survey confidence levels. The stochastic calculation supplies the present mean and omits gravitational feedback. In a separate [conserved expansion calculation](conserve.md), opposite transfer sequences have the same final vacuum density but shift the later squared expansion by +.291 and −.280 in reference units. A small matter reservoir rejects one sequence and spoils the cyclic test.

## Physical experiment

![Predicted three-photon counts for opposite phase settings](results.svg)

[Three-port interferometer](optical.md). Hold all pair overlap probabilities at 1/4. Reverse the internal three-state phase. Among 100,000 heralded trials per setting, the signed count difference should change from **+7,390 to −7,390** under the specified routing and loss model. Both preparations satisfy the fourth-moment identity. A signed third-order reading distinguishes them. Blind settings, randomize output wiring and count incomplete detections. A setting-dependent veto can copy the effect. Three-photon phase interference is established physics. This is a prospective symmetry and detector test, with no claim that photons simulate gravity.

[Independent mechanical check](mechanics.md). If one attributed the entire selected Pathfinder noise allowance to the tested process, the predicted cantilever excess is 108–901 µK for collective mass noise versus .116 µK for independent kicks. The existing 2500 µK bound cannot separate them. The [bead control](thermal.md) distinguishes active circulation from small heating, not the competing microscopic heating mechanisms.

## Can the records decide time and distance?

[Three readers](order.md) use event membership alone for relative estimates. The third overlap tests a prediction from the first two. With 1.6 billion events per setting, a joint upper bound on the stated failure probability is .00430. A lower-budget guarantee fails. A conformal change of the metric and a compensating change of sampling density can vary proper duration alone, final width alone or both without altering **any** order relation or mark. Neither absolute standard follows. No sector excludes a fundamental metric with the same records.

## Verification and decisions

[Forecast](protocol.md) · [Agent B extension](extension.md) · [377 earlier IDs](history.tsv) · [Theorem, cost and review ledger](audit.md) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md) · [Next comparison](../../LAW-0378-handoff.md).

[Lean](Work.lean) checks [49 declarations](Work.log), including the graph equivalence and cyclic algebra. [Z3](gates.py) gives [20 UNSAT and 20 SAT](gates.log). Continuous physics, observation maps and independent reviews are distinguished in the audit. Verify [SHA-256](../../archives/LAW-0378.sha256) for the [archive](../../archives/LAW-0378.zip), extract and enter LAW-0378. With Python 3.12, [pinned packages](requirements.txt) and Lean/Mathlib 4.19.0 on the path run **bash verify.sh**. For Python alone use **bash verify.sh --skip-lean**. [Workflow](../../../../.github/workflows/law-0378-check.yml) · [Clean replay](../../archives/LAW-0378-clean.log). The history screen and cross-study links require the checkout.
