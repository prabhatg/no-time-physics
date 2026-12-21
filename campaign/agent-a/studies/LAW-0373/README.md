# LAW-0373 · What can clocks, rulers and missing energy test together?

|Sector|Change and falsifier|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|A finite radiation moment tests the orbital coupling. The naive proper cutoff exceeds an interaction-scale estimate.|Foliation supplied|Metric and cutoff supplied|Yes|N|
|Vacuum and cosmology|Conditional expansion ratio survives BBN. Change thermal history to retest. One subtraction, cosmological constant free.|Cosmic time supplied|Background metric|Yes|K|
|Dark matter|An unpaired spectator can defeat protection. Require relic density and portal transfer. No abundance derived.|Thermal history supplied|Background propagation|Yes|N|
|Clocks|Detect a 200 ppm change in tagged tick duration. Unobserved density drift can hide it.|Interval counts, assigned tick roles|No ruler needed for tick ratio|Yes|K|
|Distance|Reconstruct spacelike length without clock ticks. A prompt independent return defeats the old path rival.|No clock ticks for Gram test, local counts for echo|Order counts, geometry and guide assumptions|Yes|K|
|QFT|Full leading three-body amplitudes retain a positive spin difference. A new derivative vertex doubles the projected excess.|Vacuum evolution supplied|Momentum units supplied|Yes|K|
|Gauge and charge|Ward check needs the photon contact. The finite moment removes mean massless tensor radiation. Charge unchanged.|Pulse protocol supplied|Direction from order tags, metric in dynamics|Yes|K|
|Particles and masses|A 1% mass ratio already leaks tensor background. No spectrum predicted.|Hamiltonian supplied|Supplied dispersion|Yes|N|
|Quantum measurement|One energy and a reconstructed angle suffice conditionally. Mass calibration can conceal action slopes.|Detector records, optical standard supplied|Direction from counts, optical lengths supplied|Yes|N|
|Statistical mechanics|Continuous generation competes with damping. Vary bath motion and temperature separately.|Equilibrium dynamics supplied|Supplied cutoff and volume|Yes|K|
|Strong and nuclear|Stress improvement can imitate an integrated spin weight. QCD leaves a lepton mismatch.|Bound evolution supplied|Supplied form factors and scale|Yes|N|

K is known physics reconstructed. N is a scoped negative. [Cumulative ledger](milestone.tsv) since 0350 gives 175 K, 89 N and no established discovery. Manuscript on hold.

## Decision

**Keep the preferred frame as a benchmark. Move the primary test to what could enforce a common local sampling and matter scale.** The ordinary gravitational model and a causal order with the same record statistics remain observationally equivalent here. No derivative of the order alone has produced the required protection.

1. [A finite radiation observable](signal.md). In the specified preferred scalar theory, weighting two decay channels cancels the average massless tensor background. At leading order the predicted contrast is
$$
 \langle W_D-W_\gamma\rangle
 =-\frac{11G_N M^2\alpha_1}{6144\pi}.
$$
This adds a conditional finite reading to the 0372 coupling chain. It is not the virtual logarithm measured in flight. Even an idealized 1 PeV example needs roughly $4\times10^{40}$ ordinary decays per channel for a signal five times the counting noise. [Efficiency and backgrounds](limits.md) further reduce sensitivity.
2. [Independent time and distance](geometry.md). In the high-density synthetic grid, the reader separately recovered relative tick durations and a spacelike baseline in 16384/16384 trials. Counts also reconstruct a direction for the missing-energy comparison. A local density change can hide **both** changes exactly. [Order-only reconstruction](order.md) · [Detector ambiguity](recorder.md).
3. [One scale or two?](hierarchy.md) In the older forward model the two leading lower limits on the scale ratio are about 539423 and 570249 under extra identifications. In the proper model one cannot safely run the low-energy calculation up to the naive inverse smoothing length. A lower scale tied to the coupling passes selected screens in a worked example. Its numerical fraction is chosen. [Protection audit](shield.md) · [Experimental recoil interpretation](recoil.md).

![Finite-window spin contrast and independent clock and ruler recovery](results.svg)

## Evidence and replay

[Agent B #788](https://github.com/prabhatg/no-time-physics/pull/788) · [Initial plan](protocol.md) · [Finite extra tests](finiteplan.md) · [Scale plan](protectionplan.md) · [Previous 372 IDs](history.tsv) · [Audit, failures and literature](audit.md) · [Next decision](../../LAW-0373-handoff.md)

[Lean](Work.lean) checks [40 declarations](Work.log) on positivity, moments, clock and geometry algebra, calibration rivals and scale boundaries. [Z3](gates.py) returns [32 UNSAT and 31 SAT](gates.log). The continuum field calculation, numerical reconstruction, physical transfer assumptions and observations are outside those proofs.

Use [the archive](../../archives/LAW-0373.zip), [hash](../../archives/LAW-0373.sha256), [manifest](MANIFEST.sha256) and [clean log](../../archives/LAW-0373-clean.log). Extract, enter LAW-0373 and run bash verify.sh. Use Python 3.12 and [pinned packages](requirements.txt) plus Lean and Mathlib 4.19.0 as in the [workflow](../../../../.github/workflows/law-0373-check.yml). The --skip-lean option runs fifteen Python studies and a figure. [Replay script](verify.sh) checks exact and [toleranced](compare.py) text and all internal assertions. The earlier study inventory rebuild needs the checkout. Links to earlier work resolve within the repository.
