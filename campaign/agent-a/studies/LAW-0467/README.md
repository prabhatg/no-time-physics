|Sector|What changed and how to test it|Clock input or record|Length input or record|
|---|---|---|---|
|Gravity|Self-gravity neglected. Check compactness before using a bulk limit.|External expansion|Supplied metric|
|Cosmology and vacuum|Thermal ordering requires a bath and a stable vacuum. Change the two bath temperatures independently.|Temperature history supplied|Comoving volume|
|Dark matter|Two droplet profiles exchange energy preference. Measure charge loss and the central field.|Phase counted|Radius in inverse mass units|
|Time|One transition marks an event. Vary expansion at fixed transition temperature.|Rates and Hubble law supplied|No ruler derived|
|Distance|Profiles at equal charge have different radii. Compare with a separate scattering probe.|Frequency supplied|Gradient coefficient supplied|
|QFT|Real scalar production survives symmetry restoration. Check the inclusive spectrum.|Energy reference|Local action assumed|
|Gauge and charge|The diagonal charge survives. Look for even versus odd spectator channels.|Transfer order matters|Integral on a slice|
|Particles and masses|The bulk energy per charge shifts by 14%. Test finite charge and both mass thresholds.|Free mass calibration|Input field scale|
|Measurement|Tag missing mass or a nuclear de-excitation. Test neutron tails and dark final states.|External coincidence gate|Target survey|
|Statistical mechanics|The order parameter and reaction rate vanish at different stages. Vary the bath and reaction strength.|Collision history supplied|Thermal cell assumed|
|Strong and nuclear|An effective neutron vertex replaces geometric capture. Measure the nuclear response first.|Lifetime supplied or bounded|Hadronic matching assumed|

# LAW-0467 · Does cooling protect matter from a dark droplet?

This is a variant of [hylogenesis](https://arxiv.org/abs/1008.2399), [Q-ball induced nucleon destruction](https://arxiv.org/abs/hep-ph/9712212) and [inverse thermal symmetry breaking](https://arxiv.org/abs/hep-th/0506131). We ask if a single neutral field can turn off the reaction that created matter. **Cooling fails to select the abundance.** The same field instead creates a quantitative prediction about the interior of a charged droplet.

## Strong hypothesis and first failure

Multiply the LAW-0466 exchange by a neutral field S which changes sign under an internal symmetry. A hot bath favors a nonzero S. The cold vacuum favors zero. A dense charged field favors nonzero S again. This puts cosmic cooling and the response inside a particle into one action. The [hypothesis](gate.md) was [committed](https://github.com/prabhatg/no-time-physics/commit/6b670e0aadb039a1a844ad53d861740f34b9367e) before quantitative runs.

The leading common-bath transition is $T_c=\sqrt{12}\,v$, where v is the field scale inherited from LAW-0456. Equating the portal cutoff to v makes the transition inaccessible to that effective theory. With a larger independent cutoff the reaction depth depends on its inverse tenth power. Emitting an actual S particle remains possible even when its average field vanishes. **There is no derived 20.6% reversal, absolute relic abundance, lifetime or observational Bayes factor.** The remaining calculations are conditional tests of the mechanism. No data score follows the failed first gate.

## Two thresholds inside the droplet

![Two distinct numerical profiles at the same charge](response.svg)

The original droplet has $S=0$. A second stationary solution has a large neutral field in its interior.

|Normalized charge|Result of the radial calculation|
|---:|---|
|1,277.456|The LAW-0465 reference has a positive lowest squared S frequency of $0.14258\mu^2$.|
|2,153.805|The two stationary solutions have equal energy per charge.|
|3,000|The ordered solution costs 0.89% less. The original still resists infinitesimal S disturbances.|
|14,624.4|The lowest S mode on the original branch passes through zero.|

This separation allows a test of history dependence. An initially unordered ball might persist above the energy crossing. A barrier, nucleation time, global minimum and actual hysteresis have not been established. In the infinite bulk the favored energy per unit charge becomes $0.859135\,\mu$ instead of $\mu$. The old cold calibration cannot be retained without a new test. The charges above are normalized. Physical counts are larger by $(v/\mu)^2$.

## What could be measured?

- A neutron encounter can release about **1.77 GeV** at the illustrative finite-ball point. Almost all of it can go into invisible particles. A calculation using the same illustrative coupling in the hot and cold phases gives only $8.7\times10^{-15}$ reactions per 22.5 kiloton water year, before nuclear corrections. This estimate depends on a fitted coupling and a supplied population. Super-K's repeated-pion search cannot be applied directly.
- A tagged photon on deuterium tests a changed missing-mass threshold. Its conditional rate is also extremely small. A programmable array of oscillators can test the **35.5% softening** of the neutral mode at accessible cost. That would test the equations in an analogue only.

[Thermal selection and transfer](thermal.md) · [Two-field profiles](interior.md) · [Nucleon contact](contact.md) · [Experiments](lab.md) · [Agent B, prior laws and challenges](review.md)

No observer derives an absolute time or length here. A fixed metric with the same records remains possible in all eleven sectors. No gravitational dynamics, CP source or quantum measurement rule is derived. Manuscript held.

## Evidence

[Handoff](../../LAW-0467-handoff.md) · [ZIP](../../archives/LAW-0467.zip) · [Checksum](../../archives/LAW-0467.sha256) · [Clean replay](../../archives/LAW-0467-clean.log) · [Lean](https://github.com/prabhatg/no-time-physics/actions/runs/51516572222).

Use Python 3.12 with requirements.txt and run **bash verify.sh --skip-lean** in this directory or the extracted archive. For both checks run **lake env bash /absolute/path/to/verify.sh** from Mathlib v4.19.0. The prior search needs the earlier checkout. [24 Lean statements](Work.lean) with [axiom reports](Work.log) and [20 unsatisfiable challenges plus 5 witnesses](solver.log) check the algebra. Thermal matching, differential equations, detector acceptance and observed abundances are outside the proofs.

**LAW-0468 proposal.** Do two equal-charge droplets prepared through different growth histories really have different neutron responses? Compute the lowest transition path at fixed charge, the decay or switching time and the inclusive odd spectral weight for both interiors. Compare against rapid equilibration and a dark final state before assigning any astrophysical signal.
