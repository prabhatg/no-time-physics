# T97 · A finite battery changes the statistics of a stopping clock

The four-step counter triggered by deadline 16 on 0.829081 of starts, compared with 0.955130 for a continuously replenished battery calibrated to the same first step. Weighting by the inherited T84 mechanical gate gives 0.104647 triggers per original launch. An irreversible four-stage clock fitted to the finite counter's mean still missed its relative timing uncertainty, 0.500000 versus 0.725098.

A rate-one attempt selects one of 16 initially exchangeable cells. The battery begins with 12 excitations. At pointer height x its forward rate is (12−x)/16. Above zero its backward rate is (4+x)/16. Each real step exchanges exactly one energy gap with the pointer. Depletion increases the chance of backtracking. The generator absorbs at the first visit to the target. The independent calculation summed the conditional distribution after every possible number of Poisson attempts, including attempts blocked by the reflecting boundary.

The mean eventual first-passage time was 10.214141 inverse-attempt-rate units for N=4. Its coefficient of variation describes the full first-passage law. The observed completion fraction at deadline 16 includes late-start and backtracking histories. The finite and replenished counters passed the same one-step exponential calibration. They predicted different records on a longer run without changing that calibration.

This extends B25 by generating a distribution of delays from finite exchanges. Continuous kinetic time, the attempt rate, exchange gaps and a stopping latch enter the simulation. A local counter that naturally supplies its own ordering and irreversible readout is still needed. The master equation is a conventional continuous-time Markov benchmark. [Stochastic thermodynamics and jump dynamics](https://doi.org/10.1088/0034-4885/75/12/126001)

[Frozen protocol](protocol.md) · [Case readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
