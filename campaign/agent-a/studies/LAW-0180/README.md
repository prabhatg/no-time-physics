# LAW-0180 · Can moving charge and light share one limiting speed?

**We obtained mobile charge. A shared limiting speed remains unproved.** The distinction is measurable inside the model. A particle can move while its magnetic field stays fixed. Conversely, a wave equation inferred by externally varying the field can have a well-defined speed even when the closed system cannot launch that wave.

[Agent B's review of LAW-0179](https://github.com/prabhatg/no-time-physics/pull/394) confirmed the old hopping obstruction and proposed mobile carriers that generate the field response. We tested that proposal alongside the [original four-site design](protocol.md). The calculations are synthetic. There is no experimental claim, continuum theory or manuscript change.

## What moved, and what failed?

1. **Exact charged motion.** A forward hop lowers the integer electric flux by one on the same link. This preserves Gauss's law in both [Wilson and staggered theories](flux/README.md). With zero bare electric energy, however, every magnetic loop commutes with the Hamiltonian. A charge can write a path record in flux while loop angles never change. This is an exact obstruction to an autonomous gauge wave in this implementation.
2. **External response.** At the same half filling, [polarization](polarization.md) predicts how much energy it costs to vary a link from outside. The inferred speed approaches the bare kinetic parameter 1 from **opposite sides** for the two discretizations. At mass 10⁻⁸ the ratios are still **1.018017 and .986736**. At fixed mass .001 the absolute mismatch also shrinks over all seven momentum halvings. This is evidence for logarithmically slow approach in the external response. The exact rotor cannot turn that response into propagation.
3. **The earlier ring can carry a moving defect** if its phase and occupation variables are promoted to unbounded oscillators. With a single hopping strength the neutral defect and gauge wave both have slope 1/2. Keeping all four sites gives faster bare wave packets and [a possible emission channel](radiation.md). Keeping only the uniform orbital gives a [strict interacting axial upper bound](dynamics.md) of **12287/24576**, below 1/2 at unit charge for the stated energy window and sizes. The exact asymptotic speed with all four sites active remains open. No second hopping was fitted.

![Inferred external speeds with mass varied in the two lattice models](speed.svg)

The input kinetic scale, the massive dispersion coefficient and an observed packet speed are three different references. At mass .1 the Wilson value **1.095406** is **1.044429** relative to the small-momentum coefficient √1.1. A packet near momentum √.1 has velocity .991286. The zero-momentum massive group velocity is zero. [Finite grid checks](grid.log) · [infrared integration](polar.log) · [fixed mass](flow.log).

## Ten sectors on the same carrier model

Use one oriented cubic order, continuous time, fixed kinetic scale, half-filled ground sector in a flat link background, unit charge and mass .1 unless varied explicitly. Wilson and staggered are alternative implementations run separately. Comparisons import the same two coefficients wherever they are used. The integer theory, conditional field response and assumed two-mode Maxwell continuation are distinguished in every test. The last two do not supply a missing term in the exact Hamiltonian. Preparation changes for a packet, interference patch, Gibbs comparison or source are explicit. A fundamental time and a fundamental metric reproducing these records remain possible in **every row**.

| Sector | Test, limitation and next falsifier | Duration / length inputs |
|---|---|---|
| Quantum fields and waves | [Transverse kernel](polarization.md) and independent grid agree with B at matched resolution. I and κ approach the same log slope per Dirac species. Seek a pole of the actual closed-system correlator. | Hamiltonian t / lattice momenta |
| Gauge and charge | [Exact register](flux/README.md) preserves charge. The gauge receiver misses late. The [Maxwell continuation](probes.log) fails early at both footprints. Test a noncommuting electric term with its coefficient fixed independently. | Imposed pulse schedule / signed links and aperture |
| Particles and masses | One light Wilson species versus two staggered tastes. Mass remains input. [Paired work](source/README.md) 6 against 5.36631 survives for the old impulse. Actual conditional fermion transfers cost 11.85448 and 4.79572 on side 16. Measure all failure branches. | Hopping unit / prescribed endpoints |
| Gravity and relativity | [Local energy exchange](source/README.md) includes interaction, battery and recoil. Two assignments differ by .005 under alternating lapse. [Heat ladder](ladder/README.md) fails all three scales. Test local stress independently. | Imposed lapse / plane and cutoff |
| Vacuum, astrophysics and cosmology | Sea plus extrapolated photon energy per cell −4.11932 or +1.58164. The apparent staggered cancellation near m=3.23939 moves with the ultraviolet rule. Compare a domain wall and its stress before inferring a global subtraction. | Ground generator / fixed cell volume |
| Clocks | [Packet returns](flight/README.md) track the 2J and 4J ring standards under universal lapse by construction. A variable potential changes the two carrier rates differently. Require a self-triggered comparison. | Return peaks read against t / prepared orbit |
| Distance | [Flight and work](flight/README.md) return different lengths on the same diagonals. Both allow the spectator shear. Test an equilibrium mechanical diagonal. | Flight uses t, static work uses no time of flight / axial marks and lattice |
| Quantum measurement, optics and atomic physics | [Two-path contrast](flux/README.md) magnitude 1 at prescribed holonomy, 0 with a sharp flux record, .882 or .875 for eight coherent strings at t=1. Test record erasure, including lost trials. | Controlled read instant / square paths |
| Statistical mechanics, condensed matter, fluids and plasmas | [Heat and probes](thermal/README.md) distinguish speeds under one extrapolation. Another with the same slope changes the result. No full Gibbs trace of the free register. Test screening and shear in a finite-density interacting state. | Gibbs scale and pulse duration / periodic bands |
| Strong, weak and nuclear | [Color carriers](nonabelian/README.md) screen. All eight color generators tested. Fundamental and adjoint loops distinguish different backgrounds. No gauge antiscreening from the sea alone. Test a dynamical color loop and binding energy. | Same time / prescribed holonomies |

There is no molecular binding, hydrodynamic transport law, weak mass spectrum, nuclear force, stellar structure or cosmological expansion prediction. The earlier flavor, anomaly, proton, contact, locality, clock and order failures stand. No scale maps these models to measured constants.

## Time and distance tested separately

**Time.** At side 128 the first charged packet return is at 133.253 or 182.821 in the evaluator's units. A universal lapse of .9 shifts those times to 148.059 and 203.134. Agreement on that clock change was put into the generator. With a varying potential one staggered return misses its threshold. In the four-site design the [internal reference](instruments/README.md) records a charge-dependent third moment even when the second moment agrees. Records compare durations but still require preparation, stopping and a continuous evolution parameter.

**Distance.** For (4,±4,2) the axial-six calibrated flight readings are 5.441 and 5.411. On side 64 the static work readings are 5.971 and 6.028. Both procedures give identical results under reflection even if a separate metric assigns squared lengths 52 and 20. The [parked four-site ruler](instruments/README.md) reaches .04556% maximum error on ten long diagonal checks yet misses a nearest edge by 12.07%. Range from calibrated work is possible. Neither test derives the wiring or uniquely determines spatial geometry.

## Four-site control and replication

The [neutral spectrum](band/README.md), [exact projected bound and full current](dynamics.md), [cloud rival](transport/README.md), [interference counts and apertures](readings.md) and [energy bill](stress/README.md) test the original design on its own state. A correlated two-site preparation has full particle current above .54 through t=.01. That observation concerns a prepared current, with no inference about a signal front.

![Photon emission energy balance in the four-site control](recoil.svg)

[Review, failures and LAW-0181](review.md) · [B extension](dirac.md) · [manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0180.zip) · [SHA-256](../../archives/LAW-0180.sha256) · [clean log](../../archives/LAW-0180-clean.log). On Linux x86-64 use CPython 3.12.16 with [versions](requirements.txt), Lean 4.19.0 Std, Bash and coreutils. Verify the digest, unzip into an empty directory and run <code>bash LAW-0180/replay.sh</code>. Cross-study links resolve in the repository. Mathematical and numerical verification scopes differ. Manuscript stays on hold.
