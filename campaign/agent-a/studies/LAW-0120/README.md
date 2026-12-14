# LAW-0120 • Forecasting with a finite quantum reference

**A device can predict a later reading without being told the time in this model.** It needs an initial physical correlation, known interactions and a way to preserve its prediction. A source supplies one shared excitation per trial. Two stations have separate finite energy stores. The first station records a sign. The second later converts its own sign into a direction. No elapsed time is used in the forecast.

**The result for unification is a constraint across readings.** In the proposed absorbing device, the correlation of the two signs cannot exceed the mean energy added to the stores divided by their level spacing. That same bound limits a conditional recoil and a difference between two weak gravitational signals under additional, stated couplings. Energy alone cannot determine any of their signs.

[Model](model.md) · [Protocol](protocol.md) · [Proofs](theory.md) · [Collective bound](collective.md) · [Irreversible record](cascade.md) · [Gravity](transfer.md) · [Adversarial review](review.md) · [Replay](replay.md) · [Next](next.md)

## What the observer can predict

The preparation has a definite total energy. Neither station starts with an absolute phase. The two stores are correlated, and each is resonant with its local input. Use D levels per store, a sine profile across the shared excitation and zero phase difference. A predicts that the target will have the same sign as its own record. For a fresh pair of stores,

    Pr(correct) = [1 + cos(π/(D+1))]/2.

![Forecast accuracy under reuse and the energy bound](prediction.png)

| Earlier pairs, four levels | Correct given both readings | Mean stored energy gain in gap units | Mean escaping signal energy in gap units |
|---:|---:|---:|---:|
| 0 | 90.45% | .86180 | .13820 |
| 1 | 79.27% | .68090 | .31910 |
| 2 | 64.64% | .50000 | .50000 |
| 3 | 50.00% | .34705 | .65295 |

For this absorption rule, with no feedback or reset, even complete past sign histories cannot restore a directional advantage after D−1 earlier pairs if overflow is inaccessible. The stores can still accept energy. A fresh preparation restores the initial accuracy. A sign reversal on one ladder after the first contact reverses the next correlation without changing stored energy. [Reuse](reuse.csv) · [History](history.csv) · [Rivals](rivals.csv)

With .95 common availability and .9 and .8 detector efficiencies, the first four-level pair gives **61.87% correct and 6.53% wrong per opportunity**. The remaining 31.60% comprise 5% pending, 9.5% without an A reading despite availability, and 17.1% with A recorded but B missing. The availability tag is upstream and independent of the later B sign. Silent trials are countable by the independent input ledger only. The observer cannot use an external timeout. These are exact model probabilities. [Loss ledger](phase.csv)

## What makes it autonomous

* A static reversible line implements the comparisons for incoming packets without timed pulses. Reversing the order of the two unguarded stations reproduces all their final data. Reversing the packet can undo a record. These are failures of an unconditional claim about order.
* A sign-independent ready bit can block premature B actuation. A second version uses a finite five-state controller with fixed, one-way transitions. The A record is copied before B can fire. Varying the positive rates by a factor of 100 leaves the ideal completed accuracy unchanged. A zero B rate leaves an unresolved prediction.
* The controller releases four energy quanta of size w on a completed cycle. When the bath distinguishes input paths, accuracy falls from 90.45% to 50% at unchanged program heat and stage probabilities. A bath that only records the already produced A sign preserves the prediction. [Bath comparisons](cascade.csv)

The first version borrows a directed lead and a spatial program. The second assumes a dissipative arrow. Both use Hamiltonian or open-system time in the dynamics. Neither explains the origin of time, proves an irreversible record in a closed finite system, or derives spatial separation. The new setup replaces the driven comparison in [LAW-0119](../LAW-0119/README.md) with a different physical task. It does not implement that study's entire phase scan.

## A second theorem about resources

When m signals carry the **same unknown sign** and a decoder can collect records while preserving both local charges, the asymptotically optimal error for fixed D=d+1≥2 is d!/(4 m^d). A binomial reference attains this leading term. Exact return of the original pure reference with a separate invariant answer would instead give zero sign information. These claims concern a collective discriminator with a persistent source and a different information budget. [Derivation and scope](collective.md) · [147 cases](collective.csv)

## Domain ledger

| Area | Result or gap | Independent input | Next falsifying reading |
|---|---|---|---|
| Mechanics, waves and condensed matter | Saturation links record visibility, finite storage and spill | Resonant ladders, fixed links, leads and incoming direction | Simultaneous storage change, overflow and conditional recoil |
| Quantum foundations and information | Relative coherence enables prediction, exact pure return restricts information | Born probabilities, local number conservation and prepared entanglement | Phase-resolved sign correlations after reuse |
| Atomic, molecular and optical physics, electromagnetism | A gap mismatch blocks this charge-path interference | Matching gaps and fixed complex couplings, no Maxwell dynamics | Independently detune one transition and close the energy ledger |
| Statistical mechanics, thermodynamics and materials | Equal heat can accompany unequal visibility | Markov bath, blank records, refresh operations | Bath information, reset work and reverse rates |
| Special relativity and fields | Conditional momentum bounded by an internal energy reading | Stable signed actuator, masses, c and collimation | Tagged packet, daughter and detector four-momenta |
| Gravity and general relativity | Oblique conditional strain contrast reverses at absorption | Supplied linear Einstein law, retarded boundary, G_N | Both arm signs and an independent tidal response |
| Nuclear, particle, weak and strong interactions | No derivation of gauge dynamics, lifetimes or selection rules | Two ideal degenerate output branches | Tagged angular and branching data, with all invisible channels |
| Fluids and plasma | No many-body transport law. An unresolved environment can erase coherence | Ideal path markers and collisionless propagation | Correlate collective energy loss with loss of coherence |
| Astrophysics and cosmology | No expansion law or independent astronomical prediction | Flat asymptotics, supplied distance and orientation | Independent distance, orientation and source stress for a memory event |

The scale ε and the correspondence between phase in radians and action via ℏ are inputs. Changing ε from 1 to 1.7 tests a dimensionless transfer **under a common rescaling**, with no empirical test of ℏ. A material experiment would need independent spectroscopy and calorimetry. Detector distance 2, the spatial axis and pulse speed c are supplied. The gravitational calculation excludes the controller's own stress. No laboratory observations or completed unification are claimed.

**Strongest remaining falsifier.** An apparatus with the same measured energy uptake, timing statistics and actuator calibration can leak its path to an unobserved degree of freedom and lose its predictive power. A closed theory needs to predict that leakage and its cost. [LAW-0121 proposal](next.md)
