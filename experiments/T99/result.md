# T99 · The finite battery and pointer have a calculable reset cost

For four steps and deadline 16, restoring the battery and pointer to the preparation ensemble requires at least 2.513484 units of ideal isothermal work per counter start at kBT = Δ. The pointer alone accounted for 0.686467. The change in the battery's multiplicity accounted for 1.827017. With the original mechanical gate retained as side information, the corresponding joint lower bound was 0.317252 per original launch.

Every accessible battery microstate at pointer level x has 12−x excited cells, and its probability is pₓ divided by the shell multiplicity C(16,12−x). This follows from permutation symmetry of the initial shell, random cell selection and stopping rule. The initial battery-plus-pointer energy is conserved on every jump. At the held deadline the mean energies were 8.392928 in the battery and 3.607072 in the pointer. Summing over individual 16-bit microstates reproduced the entropy calculation. The joint entropy includes H(X) plus the mean conditional shell entropy. The free-energy cost of restoring the initial state with an ideal isothermal bath equals the entropy increase in gap units.

A run postselected on reaching level eight has moved from 12 to four excited cells. Those two shells have the same number of microstates and the same joint energy with their respective pointer levels. Their reversible free-energy difference is zero. The ensemble of complete and incomplete runs also has uncertainty about the pointer and occupies intermediate battery shells. Its reset budget is measured separately.

This is a lower bound under a supplied reversible control model. It omits the physical latch, scheduler, external deadline, any weak-probe measurement register and the preparation of the reset bath. No reset protocol attaining the bound in finite time was simulated. For the underlying free-energy and information accounting, see [Reeb and Wolf](https://doi.org/10.1088/1367-2630/16/10/103011).

[Frozen protocol](protocol.md) · [Case readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)

### Published weak-decay benchmark

A separate comparison combines the CERN positive-muon storage-ring lifetime and MuLan rest lifetime with a candidate decay hazard per unit of the G93 material phase. It tests whether the coarse event rule calibrated at rest transfers to a relativistic decay measurement. The conventional prediction lies 0.20 combined standard uncertainties from the ring measurement. Both coarse material calibrations miss the held velocity/lifetime combination at the refinements examined previously. [Measurements, alternative hypotheses and refinement results](muon-benchmark/README.md)
