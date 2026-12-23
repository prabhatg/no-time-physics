|Sector|Result and discriminating test|Duration used|Length used|
|---|---|---|---|
|Gravity|A transverse sum fixes the two shear amplitudes and conditional quadrupole power. A fixed 3D total instead fails solar delay and binary loss.|Update count with common conversion, orbital timing|Static response and external orbits|
|Vacuum and cosmology|Compare attenuation at matched frequency across independently measured redshifts. No vacuum stress prediction.|Bath rest frame and supplied expansion|Redshift integral with supplied cosmology|
|Dark matter|A quarter of static attraction in an unscreened scalar violates solar delay. Test spatial variation of lensing relative to dynamics. No galactic halo law.|Orbital or lens delay clock|Externally measured impact parameter|
|Clocks|The same delay for two receiver paths should survive dividing out a common emitter. An individual phase slope can diverge.|Hop count, relaxation time and phase reference|Difference of visit ranges|
|Distance|In three spectral dimensions the model ties attenuation to inverse visits. Change the port memory gap at fixed static response.|Mean hop count|Commuting graph, assumed grain|
|QFT|Test the two helicities and front velocity separately. No microscopic spin-two quantum field or common high-frequency cone derived.|Preferred clock and infrared wave phase|Graph and supplied low-energy metric|
|Gauge and charge|A first directional moment can carry a vector. Test transverse current response under rotation. Common tensor damping on photons fails the sunlight check. No gauge or weak dynamics.|Optical clock|Calibrated paths|
|Particles and masses|Exchange source compositions at fixed energy and compare the shear. Universal coupling is supplied. No spectrum.|Independent source reference|Common graph and laboratory baseline|
|Quantum measurement|Look for returned energy from finite storage. A reversible continuum matches linear response. Compare phase per action in two matter probes.|Controlled launch, phase and readout window|Calibrated probe paths|
|Statistical mechanics|The energy ledger requires a heat reservoir. Measure power and noise of a relaxation bank against a reversible emulator. Viscous fluids and plasmas can mimic loss.|Relaxation schedule|Circuit or medium supplied|
|Strong and nuclear|Compare a neutron star and white dwarf with two compact stars at matched orbital parameters. No internal binding or scalar sensitivity derived.|Pulsar timing|Supplied stellar and orbit scales|

# LAW-0441 · Can directional exchange generate tensor gravity?

**The cleanest prediction is a paired change in wave amplitude and phase.** If directional stress relaxes according to the return spectrum of the three-dimensional network, then for a fixed emitted wave and a static path

$$
\ln |H/H_0|=\Delta\phi\simeq
-0.0575923\left(\frac{D}{400\,\mathrm{Mpc}}\right)
\left(\frac{f}{100\,\mathrm{Hz}}\right)^{3/2}.
$$

Phase is in radians with the outgoing convention in the [protocol](gate.md). This is a hypothesis with a chosen microscopic clock, unit coupling and a continuum of slow modes. It predicts a 5.6% amplitude loss at the reference point. Its phase coefficient exceeds the positive endpoint of the GWTC-4 phase-only 90% interval by a factor of 4.62. That is a significant problem for the proposed scale. A joint amplitude and phase analysis is needed to test the full signal. No detection is claimed.

[Directional model](tensor.md) · [Memory, energy and clocks](memory.md) · [Observations](observations.md) · [Laboratory protocol](lab.md) · [Prior work and review](review.md)

![Predicted gravitational-wave amplitude remaining over 40 and 400 Mpc and analogue losses for three matched systems](transfer.svg)

## Decisions

1. **Reject the simplest counting mechanism.** A batch with a fixed total over nine directions, isotropic through fourth order and with response proportional to its covariance, gives an unwanted scalar carrying 1/4 of Newtonian attraction. It predicts $\gamma=0.5$ and about 79% of standard binary radiation. Cassini and two pulsar summaries reject those transfers.
2. **Keep the transverse constraint as an open hypothesis.** At fixed sum across the wavefront there are exactly two shear components. Given universal coupling to conserved stress and a covariant massless response at leading order, static G fixes the radiation coefficient $G/(5c^5)$. This recovers the usual linear tensor result. The local message total cannot enforce the needed constraint. Microscopic universality and graviton emergence are unresolved.
3. **Separate time from distance.** A calibrated count can label elapsed time. A static visit statistic can supply asymptotic range. Under the extra memory rule the spectral dimension sets the propagation exponent. The same event order with changed waiting times need not predict the same loss. A prescribed spacetime carrying the same records matches every row, giving a matched-origin likelihood ratio of one. The physical clock, grain, metric input and symmetry assumptions are explicit.
4. **Preserve the implementation failures.** The inherited single-step scheme is unstable. A half step restores the energy inequality. Extending the continuum response gives a front at 1.586 times the low-frequency speed. A reversible oscillator continuum reproduces the entire linear response. Energy can be conserved without fundamental erasure. A self-gravitating bath, a strict common cone and a local mechanism preparing the required source constraints remain missing.

No new fundamental constant is derived. The earlier portfolio stays at 15 supplied, 20 inclusive, one conditional and zero unconditional. No raw strain fit or physical bench data. The manuscript remains on hold.

## Reproduction

[First protocol](gate.md) · [Supplement after review #935](direction-gate.md) · [Lean](Work.lean) · [18 declarations](Work.log) · [Successful proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51371040741) · [Z3](solver.py) · [13 exclusions and 4 witnesses](solver.log) · [Angular and statistical results](tensor.log) · [Memory](memory.log) · [Propagation](propagate.log) · [Bench](lab.log) · [Injection](inject.log).

[Archive](../../archives/LAW-0441.zip) · [SHA-256](../../archives/LAW-0441.sha256) · [Clean replay](../../archives/LAW-0441-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0441-handoff.md). Use Python 3.12 with [pinned modules](requirements.txt) and Lean with Mathlib v4.19.0. In the extracted directory run **bash verify.sh** with Mathlib on the Lean search path or **bash verify.sh --skip-lean** if verifying proofs separately. The scripts include deterministic inputs and a seeded injection study. Solver and figure must match exactly. Floating output tokens use relative tolerance 0.000002. Links outside the study require the repository.

**Next decisive test.** Use a blinded injection study to determine whether a phase-only analysis can exclude a signal with equal log-amplitude and phase shifts. Then compare the fixed joint transfer to calibrated strain while fitting the source and distance. Independently seek a local constraint that eliminates the breathing response for every wave vector without projecting by hand.
