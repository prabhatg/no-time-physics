|Sector|Result and discriminating test|Time source|Distance source|
|---|---|---|---|
|Gravity|Compare the far field of a finite droplet with the conical deficit of a long flux tube. Tensor dynamics supplied.|Supported lapse|Einstein metric|
|Vacuum and cosmology|Shift the potential by a constant. Binding relative to vacuum survives, cosmic curvature changes. Test three common-phase vacua and wall survival.|Expansion history supplied|Horizon supplied|
|Dark matter|Four profiles beat the free threshold. Require survival against fission, evaporation and visible decay before assigning a halo fraction.|Lifetime calibration|Halo profile and droplet radius|
|Clocks|Count relative turns per radial cycle. Gauging the angle removes the local clock.|Correlation counts and ordering|Local contacts|
|Distance|Compare static tail attenuation with a pulse echo. Change frequency and test the predicted decay length.|Settled state or return count|Graph and inverse mass scale|
|QFT|Trace-free compression predicts a gap twice the free mass. Test wall energy after calibrating the spectrum.|Radial beat|Wave vector supplied|
|Gauge and charge|Right-handed signs cancel anomalies in the restricted field list. Measure mixing and pinned double-flux work.|Phase comparison|Penetration depth|
|Particles and masses|Equal Yukawas fail the muon ratio. A hadronic tension fails the heavy top operator test.|Rest energy conversion|Cutoff supplied|
|Quantum measurement|A charge eigenstate hides the phase. Test two signed spin contrasts with independent reversals.|Ramsey phases and reference|Co-location and vertical supplied|
|Statistical mechanics|Test reversible merger work against heat and hysteresis. No thermodynamic arrow follows from opposite motion.|Order and preparation|Cell and wall geometry|
|Strong and nuclear|Relative phases preserve the strong angle. Challenge the common mode with an allowed sixth-order potential and test isotope projections.|EDM and spin clocks|Nuclear matrix elements and source geometry|

# LAW-0456 · Can opposite rotations bind mass and cancel strong CP?

**The same pair cannot do all five jobs in the two realizations tested.** A rotating droplet can bind energy. Gauging its relative motion can instead produce a line of magnetic flux, but removes the phase as a local clock. Opposite quark rotations leave the strong-CP angle unchanged, including any initial error. A second angle could erase the error only if its potential is protected. The gravitational test produced an unexpected cancellation.

[Bound object and gravity](lump.md) · [Magnetic confinement and strong CP](flux.md) · [Measurements and experiment](experiment.md) · [Agent B, earlier laws and independent challenges](review.md)

## A quantitative hypothesis and its failure point

Postulate that the interior of a cold, self-bound pair has zero incremental stress trace at zero pressure. In a canonical sextic scalar model that single condition predicts a sound speed $c/\sqrt3$, a radial excitation at twice the free mass in energy units, and **18.35% binding per charge** in the large-charge limit. The energy includes both rotations and the surface. Four of seven finite profiles lie below breakup into free quanta. None establishes a stable fermion. A rival with identical small oscillations changes the planar wall energy by **18.08%**.

Suppose a spin reads the logarithm of the internal amplitude $F$ as a mass phase. The interior response to a clock lapse $N$ has exactly the desired unit slope at the chosen point. The same test on the entire object gives, for proper charge density $j=\omega F^2/N$ and a uniform spin projection on a flat static slice,

$$
\int N j \nabla \ln F\,d^3x=\frac{\omega}{2}\oint F^2\,d{\bf S}=0.
$$

**The wall cancels the interior.** Changing where the spin lives changes the answer. This makes the spatial distribution of the axial current a deciding physical input. A scalar charge profile alone does not fix a spin signal.

![Computed droplet thresholds and predicted two-channel contrasts](response.svg)

The local gauge version has a distinct falsifier. At critical coupling the work to merge two parallel unit vortices is zero. A second potential that preserves the single-vortex calibration gives **−3.2725%** of the single tension. Long strings can link external magnetic endpoints. They do not confine ordinary color charges. A finite lump sources ordinary weak gravity if an Einstein action is provided. A straight critical string curves the exterior into a cone. Neither calculation creates the tensor kinetic term.

## Which phase moves the strong angle?

With three generations of opposite signs, $\bar\theta=\theta_{\rm bare}+\arg\det(Y_uY_d)+6\phi$. Only the common phase $\phi$ appears. The right-handed signs follow in a restricted anomaly-free gauge model with three right-handed neutrinos. That model permits an interaction proportional to $(S_uS_d)^3$ even under additional anomaly-free Abelian rephasings with the specified Yukawa operators. In the weakly coupled light-axion example, a generic misaligned Planck-suppressed coefficient misses the old strong-CP tolerance by more than 33 orders of magnitude. The interaction is allowed. Its size is unknown.

## Laboratory decision

Test the separate hypothesis that the opposite quark phases directly follow $\ln N$. In the isovector approximation it predicts $k_p=+0.6377$ and $k_n=-0.6377$, or free gaps with opposite signs and magnitude **6.640 nHz**. Existing spin summaries give essentially equal likelihoods for this benchmark and zero. A first field-reversal experiment pairs liquid xenon-129 and protons. A second pairs xenon-129 and helium-3. With one nuclear spin map their magnetic-subtracted signals are **−2.400 and −2.066 nHz**. The joint inversion tests the signs. The complete object and a pure gauge gradient predict zero under their stated assumptions.

The [design](experiment.md) targets size at most 0.01 and a conservative two-stage power above 0.991 under the tested transfers. It requires a pilot standard error of 0.22 nHz and then two independent means each at 0.03 nHz with bias no larger than 0.015 nHz. These are unverified requirements. A successful result would test a new axial interaction. Its gravitational origin would require separate source and acceleration controls.

## What an observer can reconstruct

* **Time.** Count $2/\sqrt6$ relative turns per small radial oscillation in the large core. Compare independent correlation peaks. A phase reference, state preparation and causal ordering are supplied. Changing the launch spacing can alter the record without changing the law. Reversing the rotation leaves the energy invariant.
* **Distance.** Infer a separation from the calibrated static decay and check an acoustic return count. Each exchange arc still needs a gradient coefficient or a propagation calibration. Scale all lengths together with the decay length and no dimensionless reading changes. The two tests can fail separately.
* **Model comparison.** A fixed spacetime with the same axial background can reproduce the laboratory records and leaves the locking mechanism unexplained. A timed graph with matched propagation or an event description recording the same coincidences gives the same conditional likelihood. **Bayes factor 1 for time and 1 for distance in each row** under identical record distributions and corresponding priors. This is an identifiability statement. Dynamical gravitational backreaction beyond those matched records would require a new comparison.

The scalar dynamics assume locality, a relativistic cone, scales $\mu,v$, interactions, and an initial charge. Gauge kinetic energy, gravity, Yukawa matrices and the axial conversion require separate inputs. Planck's constant converts energy to phase, with $2\pi$ radians per cycle. A transfer test compares the energy ratio of the radial mode to the dilute threshold with their frequency ratio using independently calibrated work and spectroscopy. Optical readout, nuclear spin transfer and plasma screening receive no new microscopic law. In a medium, vary density to test screening before interpreting a change of vortex tension as intrinsic. The portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. No new measured constant derived. Manuscript on hold.

## Reproduce and challenge

[Decision record](gate.md) · [Prior index](prior.tsv) and [builder](prior.py) · [Agent B handoff](../../LAW-0456-handoff.md)

[Profiles](lump.py) and [values](lump.log) · [Strings](vortex.py) and [values](vortex.log) · [Phases](phase.py) and [values](phase.log) · [Likelihoods and design](bench.py) and [scores](bench.log) · [Figure generator](plot.py)

[Lean](Work.lean) · [28 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51461052564) · [Z3](solver.py) · [18 exclusions and 11 witnesses](solver.log)

[ZIP](../../archives/LAW-0456.zip) · [Checksum](../../archives/LAW-0456.sha256) · [Clean replay](../../archives/LAW-0456-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Extract on Linux with a Python 3.12 virtual environment. Run **python -m pip install --no-deps -r requirements.txt** then **bash verify.sh --skip-lean**. For the full check run **bash verify.sh** with Lean and Mathlib v4.19.0 available. Hashes, solver labels, proof output and figure use exact comparison. Numerical logs use relative tolerance 0.000003 or absolute 1e−90 plus internal checks. Rebuilding the earlier-law index and following cross-study links require the repository.

**Next falsifier.** Can a quantized spin-carrying wall produce a nonzero axial integral fixed by its dynamics while preserving strong-CP protection? Compute the spin distribution and the allowed symmetry-breaking operators before fitting any spin data. A freely chosen weight or counterterm would leave the central prediction undetermined.
