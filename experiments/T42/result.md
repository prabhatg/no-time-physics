# T42 · Delivering energy and phase with a finite quantum mediator

A constant, local, resonant interaction delivered **0.9216** of a two-unit source excitation’s probability to a receiver at the π cut. The mediator had carried **0.64** probability at π/2. A new source preparation used T32’s measured 0.65/0.35 population split as its internal label weights. For three preparations with those same weights, the receiver’s plus analyzer counted **0.900375**, **0.021225** and **0.460800** per launch for opposite coherent phases and an orthogonally marked source, respectively. An energy-only receiver sees the same transfer in all three cases. T32’s original recorded excitation did not supply this coherence.

| Reading | π/2 cut | π cut |
|---|---:|---:|
| Source excitation probability | 0.1296 | 0.0784 |
| Mediator excitation probability | 0.6400 | 0 |
| Receiver excitation probability | 0.2304 | 0.9216 |
| Source momentum | −0.8704 | −0.9216 |
| Receiver momentum | +0.2304 | +0.9216 |

The single-excitation calculation predicts a receiver amplitude proportional to gh[cos(Ωt)−1]/Ω² with Ω²=g²+h². Independent isolated dimers gave g=0.8 and h=0.6. The evaluator evolved excitation position and two recoil registers, then traced the source mark and applied a receiver analyzer. At π the mean source and receiver kinetic energies were 0.1152 and 0.2304, and their internal energies were 0.1568 and 1.4976. Together they give 2. The propagating mediator carries momentum +1 only when occupied. These finite recoil levels and compensating internal gaps were set so that the three legal configurations are resonant. The model acquires no spatial metric from them. [Local ledger](ledger.csv) · [Received internal state](channel.csv)

Reversing the interaction returned the excitation to its initial state. For a source-only launch the average work of switching its sign was zero. A separately prepared coherent source–mediator control stored interaction energy +0.8. Flipping the coupling removed 1.6 energy units and returning it to its original value restored 1.6. The external switch and preparation are supplied. The constant-H forward evolution is autonomous, but the cuts, inverse switch and phase-standard analyzer still require controls. This computation uses laboratory time and ħ in its generator.

The additional endpoint control found an inverse ambiguity. Swapping the two couplings leaves the entire receiver population history unchanged. The midpoint mediator occupation changes from 0.64 to 0.36, and its integrated occupation divided by the interrogation duration changes from 0.32 to 0.18. A source or intermediate readout can identify which bond is stronger. [Endpoint control and replay](endpoint_control/README.md) · [Predictions](forecast.csv) · [Measurements](observations.csv) · [Checks](checks.csv)
