|Sector|Result and falsifiable check|Duration source|Distance source|
|---|---|---|---|
|Gravity|Two lossless helicities, but slower modes survive. Test their intensity after one wavelength and the return force on the source.|Update cycles and wave phase|Cubic shifts and prepared wave vector|
|Vacuum and cosmology|Frozen boundaries lose the distance fit. Test coarsening and radiation-era stability before any alternative.|FLRW history supplied|Sound horizon and supernova ratios|
|Dark matter|Compare growth at matched early amplitude. No dark particle or abundance prediction.|Expansion and growing mode|Calibrated smoothing radius|
|Clocks|An inserted rest mixing angle sets the beat. Test curvature mass against its gap.|Counted phase with a common step|Recoil wave number|
|Distance|Test axial return counts against a spatial fringe pattern and diagonal propagation.|Round-trip count or steady state|Adjacency and reference wavelength|
|QFT|A finite-range passive contraction cannot rapidly erase long-wave contaminants. Look for a true gap or gauge identity.|Discrete generator|Momentum near the zone center|
|Gauge and charge|The common ordered photon rule fails a directional polarization bound. Compare reversed orders.|Phase difference|Crab line of sight supplied|
|Particles and masses|Both tested rest angles fail the 1% inertial test. The previous cycle spectrum has no identified triplet.|Supplied mixing phase and ℏ|Calibrated hop length|
|Quantum measurement|Record rejected and retained intensity separately. Close the ports to expose reservoir dependence.|Reset and detector cycles|Port and pickup geometry|
|Statistical mechanics|Exported norm needs a sink. Test recovery, heat and noise in resonator arrays, solids, fluids and plasma analogues.|Readout and bath scales|Mode spacing|
|Strong and nuclear|No nuclear or weak dynamics. Compare composite and elementary source vertices at matched energy before claiming universal coupling.|External spectroscopic standard|Independent size and scattering calibration|

# LAW-0447 · Can directional exchange isolate gravity's two waves?

**The proposed microscopic rule fails.** It has exactly two lossless channels at generic momentum. These approach helicities ±2 in the long-wave limit. But the same limit makes the other channels almost lossless during any fixed journey. A helicity-one disturbance keeps **94.38%** of its intensity after one wavelength of 512 hops. The target was below 1%. This failure extends to any finite-range passive linear step that becomes unitary on its whole stored space at zero momentum. [Derivation and spectra](walk.md) · [Older-law and literature review](review.md)

**What survives.** Requiring first-order local tidal equations to preserve specified source constraints ties their static coefficient to the radiative pole. With a metric trace completion this recovers the conserved spin-two exchange numerator of LAW-0446 on 256 source pairs. The rule itself fails to supply the constraints, the Newton pole and the mechanical energy law. A local curvature store and a gravitational wave agree at one calibration yet predict different oscillator splittings when the wave number doubles. [Matter coupling](source.md) · [Proposed lab tests](lab.md)

![Unwanted intensities increase with wavelength, while two work models separate at the second wave number](response.svg)

**Other predictions fail independently.** For the frozen axes, length and photon convention, the predicted polarization splitting exceeds the Crab scale by about 42 million. Reversing the order within a coherent pair cancels the odd splitting but leaves the long-wave obstruction. No known particle masses are predicted. Phase and range are operational, with the common cycle and spatial graph supplied. For every row above, a fixed-background apparatus can reproduce the corresponding records. At matched record laws the origin likelihood ratio is one separately for time and distance.

**Cosmological test requested in [#947](https://github.com/prabhatg/no-time-physics/pull/947).** Pinned domains with fixed interface tension give a conditional equation of state of −2/3. Neither tension nor pinning follows from the walk. Even granting flat GR, the [DESI DR2, compressed Planck and Pantheon+ comparison](cosmology.md) gives a natural log Bayes factor of 123.22 favoring ΛCDM over this endpoint. The matter prior matters for the CMB-only result but barely affects the joint score. No inference against other evolving dark energy models. No hardware run, new sky data or fundamental number derived. The portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce and challenge

[Protocol](gate.md) · [446-entry screen](prior.tsv) · [Walk code](ports.py) · [Walk results](ports.log) · [Source solver](sources.py) · [Source checks](sources.log) · [Cosmology implementation](cosmos.py) · [Scores](cosmos.log) · [Data hashes](inputs.sha256) · [Figure](plot.py)

[Lean](Work.lean) · [16 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51418543128) · [Z3](solver.py) · [10 exclusions and five witnesses](solver.log). Formal scope includes algebraic survival, a scalar iteration bound, coefficient identities and the bench decision margin. The representation argument, analytic extension, gravitational field analysis and observations are outside these formal checks.

[ZIP](../../archives/LAW-0447.zip) · [SHA-256](../../archives/LAW-0447.sha256) · [Clean replay](../../archives/LAW-0447-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0447-handoff.md)

On Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** in the extracted study then **bash verify.sh --skip-lean**. With Lean and Mathlib v4.19.0 on the search path use **bash verify.sh**. The [script](verify.sh) verifies hashes, compares proof, solver, source and figure outputs exactly and permits relative error .00003 or absolute error .000003 for rounded cosmology tokens and 10⁻³⁰ for small walk results. Internal numerical checks use the tighter registered criteria. Cross-study links and regenerating the prior ledger require a repository checkout.

**Next test.** Can local reversible constraints on the *allowed matter sources* prevent excitation of unwanted modes at every wavelength while allowing a Newton pole? Demand a local positive energy, universal recoil and a propagating constraint identity before comparing cosmology. Try to defeat the claim with the derivative-filter rival and a material pulse that exchanges momentum. First check 0206, 0288–0293, 0420–0421 and 0441–0447.
