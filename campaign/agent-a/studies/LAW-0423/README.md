|Sector|Result and possible falsifier|Time input|Distance input|
|---|---|---|---|
|Gravity|The five-site test needs a trusted upper signal reach. Recheck light travel, gravity and synchronization before interpreting an excess.|Supplied deadlines|Flat lab and surveys|
|Vacuum and cosmology|A cold local mode still needs a calibrated ground state. Change bath temperature and check the excitation ceiling. No cosmological state selected.|External thermal history|Reservoir boundary supplied|
|Dark matter|An unexplained source of excitation could defeat the budget. Compare shielded and unshielded preparations with matched thermometry. No relic prediction.|External drift monitoring|Detector separation supplied|
|Clocks|A finite resonant meter can return to blank at twice the write time. Delay the stop and look for revocation.|Gate time and phase supplied|Local supports supplied|
|Distance|Readout losses cannot be removed by conditioning on surviving five-site shots. Reverse the layout and independently survey the late pair.|Launch and latch windows supplied|Minimum center distance supplied|
|QFT|A two-level energy constraint fails if omitted states carry labels. Probe population outside the doublet and the drive ladder.|Frequency reference supplied|Mode support assumed|
|Gauge and charge|A hidden relative phase changes joint guesses at fixed energies. Rephase both the reference and source as a control. No gauge coupling derived.|Phase standard supplied|Shared phase transport supplied|
|Particles and masses|An excitation Δ carries rest-energy equivalent Δ/c² in the stationary system. Track the opposite battery change, including carrier recoil in a real device.|Energy standard supplied|Laboratory rest frame supplied|
|Quantum measurement|At mean .0001 excitation the adaptive 17/24 tail exceeds .05. Random checks and a separate contrast test can bound it under stated assumptions.|History and switch order|Independent inputs and latches localized|
|Statistical mechanics|Pinching energy, reset heat and retention barrier differ. Check history of flips against final snapshots.|Thermal duration supplied|Memory cells supplied|
|Strong and nuclear|A nuclear implementation must bound additional hyperfine and nuclear levels before using a qubit witness. Resolve off-resonant transitions. No nuclear parameter inferred.|Nuclear gap supplied|Nuclear structure supplied|

# LAW-0423 · Can a finite source create a fresh bit and keep a record?

**A trusted quantum source can generate a bit unpredictable to a specified exterior. A low mean energy and a stable-looking readout do not establish that guarantee.** A finite apparatus can preserve a label over a protected interval. The energy-conserving example here can also undo the write. We did not derive a permanent record, a clock-free stopping rule or information creation inaccessible to every possible exterior.

**Origin decision.** No guessing probability, delay, rate or heat cost was found that the proposed emergent model fixes while an equally equipped fixed-spacetime rival must fit. Both can use exactly the same source, energy-conserving gates, memory, bath and intervention policy. The origin comparison therefore closes at **likelihood ratio 1 and matched-prior Bayes factor 1** for time, for distance and jointly. The remaining calculations concern the reliability of a proposed physical test. No experimental score for emergence was opened.

[Protocol](protocol.md) · [Bound and attack](mechanism.md) · [Random checks and storage](audit.md) · [Published measurements](evidence.md) · [Physical review](phys423.md)

## Why averaging fails

The earlier [five-site protocol](../LAW-0422/fivecheck.md) asks each site to guess the four other measured bits before a deadline. A perfect round means all twenty guesses are correct. At least one pair is too far apart to exchange a new signal in time under the specified flat geometry. A pre-existing correlation can still help them guess.

At a trusted single-qubit readout, preparation in the exact ground state gives probability 1/2 for guessing the complementary outcome from outside. With excited-state population e, the best possible probability is at most **1/2 + √[e(1−e)]**. This controls one round. For 17 or more perfect rounds in 24, a source with memory can save excitation for the histories where it has the greatest effect.

![Comparison of worst-case rejection probabilities](memory.svg)

At mean excitation .0001 the independent strategy gives 3.963% false rejection. The adaptive optimum is **5.06043%**, beyond the planned 5% limit. The construction preserves public input uniformity. The critical expected population is about .00009403. Imposing the same bound after every possible history would require a different calibration. An exploratory threshold of 18 lowers false rejection to 2.31% at .0001, with lower power.

## Three distinct experimental conclusions

1. **Check the preparation.** If a trusted random switch permits signals on 5% of attempts and tests excitation on the rest, aborting the whole campaign on a bad audit, the worst false rejection is 4.28341%. No population promise is needed for that result. The flag must be independent and the meter must implement the declared observable. At .0001 independent bad audits per site the illustrative power falls from .911 to .726. These are design calculations.
2. **Check the apparatus.** Two [finite meters](phys423.md) have identical visible classical instruments and the same ground-state energy increase Δ/2. An observer with a hidden apparatus label guesses with probability .5000 or .52236. The exploratory mixed energy and contrast check yields a conservative 4.13% bound at 1% signals. It needs trusted replacement probes and protected settings.
3. **Check feasibility.** A [published acoustic reset](evidence.md) gives a mean near .000083. The reported uncertainty extends beyond the adaptive .05 cutoff. The 2015 Delft Bell tally provides an independent statistical benchmark, not a five-site observation. No device here has been certified from a published mean alone.

## What is assumed and what is priced

For all eleven sectors a metric with the same apparatus remains allowed. The time label is supplied by the phase reference, stopping rule, oscillator, reservoir and deadline. Counting attempts provides a history index. The arrow is associated with preparation and reset. No period or one-way arrow follows from the count. Distance enters through surveyed supports and signal speed. Equal return times can still combine a shorter span and extra endpoint delay. The calibration must supply the independent range measurement.

Conditional on the same history the matched accounts give identical probabilities for the next controls, outputs, losses, heat and any overwrites. Multiplying those kernels proves equality for every full record on shared support. Integrating the same nuisance prior preserves it. A continuous origin mixture has zero score and Fisher rank zero. Power equals size. A theory that changes one of the kernels needs to derive that change before the comparison can reopen.

Keep the [reviewed ledger](https://github.com/prabhatg/no-time-physics/pull/898) at 15 supplied, 20 inclusive, one conditional and zero unconditional derived constants. This checkpoint selects **zero** new constants. One gap and complementary axes, ground preparation, timing, localization, charge sector, meter, switch and recording rules are supplied. A scalar mean e or a per-history bound is a calibration input. The adaptive class admits a policy at each history. Its optimum needs only round and score counts, with at most 300 pre-round nodes. No parameters are fitted to a five-site outcome. The illustrative hardware numbers, stopping counts, detector efficiency, independent failure fractions and priors are listed in [the calculations](audit.md). A measured population alone has rank one. At fixed e two scalar observations, population and ideal mean pinching energy, still have rank one when Δ is known. A hidden meter tilt direction has zero information in the restricted averaged records. Giving access to the exterior sign or the environment changes that comparison.

## Adversarial review and verification

|Source|Finding and status|
|---|---|
|[Agent B #898](https://github.com/prabhatg/no-time-physics/pull/898)|No review was visible at the initial checks. It arrived after the [protocol commit](https://github.com/prabhatg/no-time-physics/commit/117b65c3c4c4520295234d4177dec5c476ab6b62). Applied the stop rule for the origin question. Prior energy and Bell results are baselines.|
|Independent mathematical review|Given the qubit premise, previous statistic and penalty idea, without author scores. Constructed the tight pair and [integer brackets](math423.md). With the proposed audit recurrence, separately verified [short and unlimited horizons](audit_check.md).|
|Independent physical review|Given the same source and previous latch assumptions. Built the [meter counterexample and visibility criterion](phys423.md) with exact finite matrices. This limits the ideal test.|
|Author|Forward and backward checks, 6,000-attempt cap, mixed-audit extension and published-summary comparisons. The latter two are exploratory. The first two-setting Bell bracket was too narrow for the chosen rounded win-rate bracket. Z3 found a witness, so the lower endpoint was widened from .00001089072 to .00001089071. The zero-failure completion case now uses a direct binomial calculation to avoid subtraction roundoff.|

Use the [replay archive](../../archives/LAW-0423.zip) with Python 3.12 and [pinned packages](requirements.txt). Run **bash verify.sh --skip-lean** to check the [manifest](MANIFEST.sha256), seven deterministic calculations and figure from a scratch directory. For full replay run **bash verify.sh** with Lean and Mathlib v4.19.0. The [proof job](https://github.com/prabhatg/no-time-physics/actions/runs/51182550189) verifies [13 reductions](Work.lean) including finite-vector guessing, the budget and renewal bound. [Axioms](Work.log) · [Z3](solver423.log) with six satisfiable and thirteen unsatisfiable checks. The probability-to-vector representation, independent switch, full multi-round physical model and asymptotic assumptions lie outside Lean. Solver output and figure replay exactly, other numeric tokens to relative 2×10⁻⁶ with absolute floor 10⁻⁶⁰. No random trials or empirical rescue fit.

## Decision and options

Close the current origin comparison. The manuscript remains on hold. **Recommended LAW-0424** is a laboratory-facing test of the hidden network from LAW-0422. Before attempting hardware, derive which timing and phase errors can mimic its seventh-order reversal and require that the distinction survive a measured transfer function, finite bandwidth and a blind wiring choice. This tests how an intervention recovers hidden geometry. It earns no origin credit by itself. A second option is to build the energy-and-contrast audit with explicit finite switching and loading. For fundamental theory, reopen only with an independently derived restriction on matter, state or geometry that changes a dimensionless measurement.
