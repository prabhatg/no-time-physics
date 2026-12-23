|Sector|Result and test|Time source|Distance source|
|---|---|---|---|
|Gravity|Induced scale removes the mass response. Test the opposite spin sign in density-sourced modes.|Static congruence|Einstein metric and curvature radius|
|Vacuum and cosmology|Stiff charge or radiation. Test dilution and homogeneous stability.|Expansion history supplied|Scale factor|
|Dark matter|No isolated minimum for the free charged profile. Test confinement and lensing before assigning halo mass.|No abundance clock|Gradient energy in supplied space|
|Clocks|Two phases give a neutral beat. A uniform lapse drive must leave the radius unchanged.|Count cycles between maxima|Local probe|
|Distance|Measure a static amplitude ratio then change the spacing. Counts admit a dilation.|Settled state|Response length and graph|
|QFT|Compare radial gap and sound with force strength and enthalpy. Extra derivative terms can spoil the identity.|Prepared excitation|Wave vector calibration|
|Gauge and charge|Six common quark phases shift the determinant sixfold. Reverse one set of phases to test cancellation.|Angle comparison|No independent ruler|
|Particles and masses|Equal couplings fail the muon ratio. Test double charge with no refit.|Rest frequency conversion|Charge per volume|
|Quantum measurement|A definite conserved charge hides the one-point phase. Compare a partner correlation.|Reference and event counts|Contacts supplied|
|Statistical mechanics|Closed evolution conserves energy. Test heat, missed turns and work on resetting the pair.|No arrow derived|Container and bearing geometry|
|Strong and nuclear|QCD sets a range bound. Test the annual neutron and mercury combination and the static residual budget.|Ephemeris and Ramsey clocks|Source profile|

# LAW-0455 · Can a rotation supply its own reference?

**Two counterrotating components can read a relative phase without an external phase mark. They do not by themselves make a stable isolated particle.** The strong proposal that the same rotation generates mass, gravity and the unit clock-dependent spin shift fails. The model leaves a measurable relation between four independent quantities.

[Local rule and conservation](model.md) · [Gravitational response and strong CP](gravity.md) · [Measurements and laboratory plan](experiment.md) · [Reviews and older laws](review.md)

## The surviving calculation

At fixed angular charge density the radius of a quartic rotor settles at $F_0=(|j|/\sqrt\lambda)^{1/3}$. A coupling $y_iF_0$ gives a mass. Let the field spread and the energy falls. Let the same radius generate the Planck scale and the physical angular radius in Einstein units becomes constant. In neither case does the rotational energy select the absolute particle mass. Even with an independent gravity scale, the simple universal choice of equal Yukawa couplings predicts equal masses.

For a common dynamical radius with a canonical radial mode and two-derivative action, we find in natural units

$$
\Delta^2(1-c_s^2)=\frac{2\alpha(\rho+p)}{M^2}.
$$

Here $\Delta$ is the massive mode frequency, $c_s$ the low-frequency sound speed in light-speed units, $\alpha$ the short-distance scalar force relative to tensor gravity, and $M$ the reduced Planck scale. This conditional relation allows one channel to be predicted from the others. A completely independent coupling of matter to a second radius would break it.

**Gravitational response.** Dropping the matter source produces the desired phase shift in a prescribed lapse, but also erases the leading orbital acceleration of universally coupled probes. Including the conserved material source in the closed static control reverses the measured spin response for every physical inhomogeneous scalar harmonic under the stated assumptions. Ordinary tensor gravity still comes from an assumed Einstein term.

**The sharpest observational test.** Following Agent B [#964](https://github.com/prabhatg/no-time-physics/pull/964) and [#965](https://github.com/prabhatg/no-time-physics/pull/965), distinguish an imposed phase from a dynamical one. Six identical quark phases predict an annual neutron dipole amplitude of $2.376\times10^{-25}$ e cm under a unit imposed lock. This exceeds the approximate annual limit by 3.49 at the central conversion. A single effective phase is below it. Allowing the strong interaction to restore the dynamical phase near its minimum suppresses direct solar driving. The equal-force benchmark then has a range of 19.9 km and conflicts with inverse-square tests. These failures apply to different branches.

![Annual signal versus the published sensitivity](response.svg)

**Laboratory choices.** Reanalyse time-stamped neutron data with a solar template. If needed, use the [36-month design](experiment.md) targeting the smaller one-phase amplitude. A complementary air-bearing experiment distinguishes two internal potentials that agree on all specified small-excitation calibrations. Neither experiment has been run here.

**Emergence ledger.** Relative turns and static attenuation are separately readable. Phase preparation, time ordering, a boundary, the gradient scale and a geometric action remain inputs. A conventional spacetime model with the identical scalar action, a timed graph with the same responses and a relational accounting of those events coincide on the specified records. Equal likelihoods and matched priors give Bayes factor one for time and one for distance in every row. No empirical origin preference. The logarithmic slope, alignment, charge density, species couplings and gravitational normalization are additional assumptions. No new measured constant follows. The portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Replay and review

[Decision record](gate.md) · [454-law index](prior.tsv) and [builder](prior.py) · [Agent B handoff](../../LAW-0455-handoff.md)

[Rotors and field modes](rotor.py) and [checks](rotor.log) · [Finite sources and bounds](gravity.py) and [values](gravity.log) · [Likelihoods and power](bench.py) and [scores](bench.log) · [Figure](plot.py)

[Lean](Work.lean) · [22 declarations](Work.log) · [Kernel](https://github.com/prabhatg/no-time-physics/actions/runs/51456247265) · [Z3](solver.py) · [20 exclusions and six witnesses](solver.log)

[Archive](../../archives/LAW-0455.zip) · [Checksum](../../archives/LAW-0455.sha256) · [Clean replay](../../archives/LAW-0455-clean.log) · [Manifest](MANIFEST.sha256) · [Environment](requirements.txt) · [Verification](verify.sh)

Extract on Linux, use a Python 3.12 virtual environment, run **python -m pip install --no-deps -r requirements.txt** then **bash verify.sh --skip-lean**. Run **bash verify.sh** for the complete local check with Lean and Mathlib v4.19.0 on the search path. Hashes, solver, proof lines and figure use exact comparison. Numerical tokens allow relative 0.000003 or absolute 1e−90 plus internal assertions. Cross-study links and prior indexing need the full checkout.

**Next falsifier.** Can an anomaly-free relative phase bind a finite particle at fixed total charge and retain a nonzero, calculable axial signal? Demand that the same exchange select the compensating quark signs, pay for the confining stress and predict a measurable spin ratio before using a new field or an adjustable counterterm.
