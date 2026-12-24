|Sector|Result and next test|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|An internal triplet has no tensor pole. Check continuum weight versus an isolated pole.|Hamiltonian evolution|Supplied spatial gradients|
|Vacuum and cosmology|Uniform cost is orientation independent. Add a constant density and test curvature with supplied GR.|Expansion law supplied|Vacuum boundary and metric|
|Dark matter|Massless waves redshift as radiation in a free isotropic gas. A massive rival must pass lifetime and clustering tests.|Expansion history|Background momenta|
|Clocks|Compare a spin beat to a second transition and measure decay or lost turns.|Phase counts, supplied action scale|Localized texture|
|Distance|Doubling separation divides static contrast by eight. Check by independent echo timing.|Wave travel time|Pitch and measured speed|
|QFT|Two quanta have shear weight proportional to invariant mass to the fourth power at zero gap. Test threshold exponent.|Frequency reference|Momentum scale|
|Gauge and charge|The scalar triplet cannot be a transverse photon. Test longitudinal response and the missing Gauss constraint.|Probe clock|External gauge geometry|
|Particles and masses|Two masses calibrate the texture. Compare the next gap with five thirds of the first under rigidity.|Spectroscopic beat|Calibrated size|
|Quantum measurement|Compare hidden loss and independently recorded outward flux. Retain silent shots.|Gated arrivals|Detector surface|
|Statistical mechanics|Test power balance and reverse the drive. Radiation needs outgoing boundaries.|Preparation order and duration|Bath and boundaries|
|Strong and nuclear|Pressure reverses at 0.603 fm in the chiral model. Test the same inertia on matched lattice replicas.|Splitting and phase convention|Breit momentum transfer|

# LAW-0459 · Can a conserved rotation generate gravity and particle stress?

**Verdict.** A uniform rotation can be exactly free. Its wave has the wrong spin and force law for gravity. A finite winding texture restores a negative pressure moment missing in LAW-0458. The stronger hypothesis that one rotational inertia accounts for both that stress and the spin spectrum fails a test across three momentum intervals.

[Decision record](gate.md) · [Addendum](addendum.md) · [Prior tests and independent reviews](review.md) · [Handoff](../../LAW-0459-handoff.md)

![The massless pressure crosses zero, while effective inertias miss the shared spectroscopic target](response.svg)

## What one exchange buys

An equal and opposite internal torque conserves angular momentum. The interaction depends on relative orientations, leaving an exact common zero mode in an ordered phase. The [model](model.md) uses a separate cost for noncommuting gradients to prevent a winding configuration from shrinking. The same transverse stress that resists distortion now contributes to rotational inertia. The [gravity test](gravity.md) finds only dipolar static exchange. Pair transitions have tensor spectral weight that vanishes at threshold. A massless graviton requires further physics.

The [nuclear test](data.md) sets the units with the proton and Delta masses. It predicts static D = −2.749 in the massless case and one pressure zero at 0.603 fm. The demanded inertia is 5.107 per GeV. The physical-mass interval estimates from two representations of the same lattice calculation span 1.978 to 3.580. Both miss in the same direction. The apparent agreement of a pressure radius with a quark-sensitive reconstruction is weaker evidence. The failed test concerns rigid local spin transport in a static approximation. A statistical exclusion of interacting solitons would need a common spectrum, boost prescription and full covariance.

**What survives.** In the massless limit a dipole tail determines both the leading nonanalytic pressure and spin slopes and the power radiated by a driven orientation. The proposed [laboratory test](lab.md) measures a static work difference, then predicts outgoing power with the coupling eliminated. The dimensionless ratio $9v^3P/(\Omega^4d^3\Delta V)$ should be one. A positive result would support an analogue wave law. No experiment is claimed.

## Time and distance separately

- **Time.** The ordering of emissions and phase turns is recorded. The duration per turn needs a Hamiltonian, a prepared coherence, $\hbar$ and a calibration. Rescaling all energies and inverse durations together preserves all pure phase records. An indexed event program can advance the same phases by supplied increments. Reversing the outgoing boundary condition changes the arrow without changing the local exchange law.
- **Distance.** Ratios of separations follow from the cube root of inverse static contrast at fixed coupling and orientation. An echo measures $v\Delta t/2$. Varying density or propagation speed can move one estimate relative to the other. The continuum dimension, adjacency, speed calibration and apparatus geometry enter independently. A fundamental time with an inferred distance remains possible.
- **Rivals.** In every row a fundamental background with identical record statistics is allowed. Ordinary fields on fixed spacetime reproduce the phase and distance records separately. A dynamical GR metric with an added aether or orientation field can reproduce the same weak laboratory background when its effects are negligible. For identical record distributions and matched nuisance priors the Bayes factors for emergent time and emergent distance are each exactly one. General aether models can make different predictions. No hidden direction is scored as a detection.

## Accounting and reproduction

Zero unconditional constants of nature derived. Two calibrated scales, one chosen dimensionless explicit gap in massive variants, a group, ordered phase, spatial graph or continuum, kinetic law, quartic term, spin quantization and phase scale are supplied. The stress profile, threshold power, work ratios and finite-momentum equality are conditional consequences. G, matter couplings, cosmological constant and the nonlinear metric action remain independent. The manuscript stays on hold.

[458-law screen](prior.tsv) · [Builder](prior.py) · [Profiles](profile.py) and [output](profile.log) · [Lattice comparison](transfer.py) and [output](transfer.log) · [Gravity and laboratory checks](tests.py) and [output](tests.log) · [Lee table](lee.tsv) · [Figure](plot.py)

[Lean](Work.lean) · [22 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51471798583) · [Z3](solver.py) · [17 exclusions and six witnesses](solver.log)

[Archive](../../archives/LAW-0459.zip) · [Checksum](../../archives/LAW-0459.sha256) · [Clean replay](../../archives/LAW-0459-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

In a Python 3.12 Linux virtual environment in the extracted directory run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. For the proof too use **bash verify.sh** with Lean and Mathlib v4.19.0 configured. Numerical tokens allow relative 0.000003 or absolute 1e−90. The solver transcript, figure, manifest and proof transcript use exact comparisons. Cross-study links and rebuilding the prior index require the full checkout.

**Next falsifier.** Can a second, independently calibrated spin current account for the interval deficit while preserving the soft-tail transfer? Demand its normalization from a different measurement before seeing the finite-bin integrals. Gravity still requires an independent mechanism that produces an isolated helicity-two pole and universal energy coupling.
