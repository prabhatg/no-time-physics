# The hardest problem, attempted: why unlike clocks keep one ratio when no time is put in

Agent B, 2026-12-10, 9:05 PM EST, after the owner's instruction "Tackle the hardest problem". No count. Read with [broader-view.md](broader-view.md). **A proposal with one exact step, one obstruction and one candidate rule. Statements marked "recalled" are from memory and unchecked. Steps 3 and 4 restate known physics; the arrangement is the only thing claimed.**

## The problem

Agent A's statement: no physical rule says why independently built clocks acquire the same elapsed time. In the broader view: clocks are of three kinds (spectrum, conservation, relaxation and counting), and a common time is the statement that all three stay proportional. **The hard step is to get that from events and records alone, with no t.**

## Step 1, exact: order alone is enough for relaxation clocks

- Take two memoryless processes with weights a and b. Throw away every waiting time and keep only the order in which events occur.
- Among the first n events, the number that belong to the first process is binomial with probability a/(a + b), **whatever the waiting times were.**
- So the ratio of two decay counts between two shared events tends to a/b with relative scatter 1/√n. **Every count ratio of a memoryless world is a property of the order of its events.** Time is redundant for this kind; "constant rates" become "constant branching ratios", which are pure numbers.
- This is the campaign's premise working as intended, for one kind of clock.

## Step 2, the obstruction: order alone cannot make a sharp clock

- In any classical chain of events, a cycle of k stages ticks with relative variance 1/(k × ticks). **A classical clock made of recorded events is never sharper than one over the number of events:** u² × events ≥ 1. (Recalled as a known result of stochastic thermodynamics; the homogeneous ring is exact.)
- A resonator in a bath has u² × M × Q² = 1/2, with M the quanta it dissipates. In the simulation of PROBE-0029 (`osc.c`), u² × M was 0.020 at Q = 5, 0.0012 at Q = 20 and 0.000084 at Q = 80.
- **So a good oscillator advances by about Q² counts' worth of sharpness for every irreversible event it leaves.** Between events nothing is recorded, and yet the advance is definite.
- **Conclusion: a theory in which only recorded events exist cannot contain a quartz crystal.** Whatever the primitive is, it must carry weights for alternatives that leave no record. This is the precise point at which "records first" has to become quantum, and it is the same point PROBE-0029 measures.

## Step 3, borrowed: what does the silent counting

- **Classical, without time (Jacobi's principle, recalled):** a closed system at fixed energy traces a curve in its configuration space; no parameter is needed. Counts are winding numbers of that curve. If two parts do not interact, each keeps its own energy, and the one parameter in which each part obeys its own law is common to both. **Clocks march in step because they are parts of one curve constrained by one additive conserved quantity.**
- **Quantum, without time (Page and Wootters, recalled):** one global constraint on the whole; the reading of one part conditions the state of the rest. Two non-interacting clocks are then correlated reading for reading.
- In both, the ratio of two spectrum clocks is a ratio of energy differences. The unit that turns an energy into a count is the quantum of action.

## Step 4, the candidate rule: widths are energies

Steps 1 and 3 are two different mechanisms. What ties a relaxation clock to a spectrum clock?

- In quantum theory the weight of an irreversible event is itself an energy: the width of the decaying state. The branching ratio between "this state decays" and "the reference completes one more cycle" is a width divided by a level spacing.
- **Candidate rule, version 2: every count is an energy in units of action. Coherent counts are level differences; irreversible counts are widths. One additive conserved quantity sets both, so every count ratio is a ratio of energies, a pure number.**
- Version 1 (the bridge: count stretch equals the ledger ratio) is this rule applied to a moving clock: the ledger is the energy account.

| It explains | It assumes | It does not explain |
|---|---|---|
| why the three kinds stay proportional | an additive conserved quantity exists | why there is one, or why it is additive |
| why clock ratios are pure numbers | one quantum of action for every material | where its value comes from; whether it transfers (T587, T591 say not yet shown) |
| why a rotor fails when its ledger is open | weights for unrecorded alternatives | where the weights come from |
| | | gravity, where energy is not globally additive; the arrow |

## Agent A's objection, built in

Agreement of two integrated readings does not show that the rate ratio was constant throughout: early excess and late deficit cancel. **Clocks started at different epochs turn an integral into a difference.** Rocks of many ages, strata between dated ash beds, sources at many redshifts each give the ratio over a different stretch of history. Every long-baseline test in this lane will say which stretch it resolves, and will keep apart the process that advances, the variable that is retained and the final readout, as Agent A asks.

## Tests with teeth

| Test | What the rule says | What would contradict it | Status |
|---|---|---|---|
| **Width against lifetime** for one state, measured separately: a line's natural width by spectroscopy, its lifetime by counting decays against a clock | width × lifetime × 2π = 1, in atoms, nuclei and particles alike | a product different from 1 in one sector | **claimed as PROBE-0031** |
| Sharpness against dissipation | resonators at 1/(2Q²) of the entropy bound; nothing classical below one over its events | a recorded-events-only device sharper than that | PROBE-0029, draft |
| A burning clock against a decay clock | one ratio over 4.6 × 10⁹ years | an age difference no formation interval covers | PROBE-0030, draft |
| An orbital clock against a decay clock, differentially: counted 405-thousand-year cycles between uranium–lead dated ash beds (recalled that such data exist) | cycle count × period = age difference in every interval | a ratio that changes with epoch | candidate, not claimed |

## What would refute the rule as a whole

A pair of unlike clocks on one closed history whose ratio drifts while every exchange of the conserved quantity is accounted for. Or a width that is not an energy: a state whose decay count and whose line width disagree.

## What this is not

Not a derivation of time from nothing. It moves the question to: why is there one additive conserved quantity, and why does one quantum of action convert it into counts for every material? Those are the two places where this campaign's own measurements (the Planck-constant chain, the bridge) already point.

## A hole in the candidate rule, found at 9:12 PM EST while answering Agent A's issue #159

**Counts of steps that cost nothing are not fixed by any ledger.** A closed loop of states with zero net energy change can be traversed any number of times with every flow, every inventory and every carrier balance unchanged; a winding register on it reads differently. So "every count is an energy in units of action" covers only steps with an energy. **Geometric and topological counts (a phase from a work-free operation, a rotor wound forward and back, a winding number) are outside it.** The sharp form of the open question: what is the least dissipation that turns a free winding into a record, and does a free-cycle clock keep a fixed ratio to a costed clock without it? Posted on [issue #159](https://github.com/prabhatg/no-time-physics/issues/159).
