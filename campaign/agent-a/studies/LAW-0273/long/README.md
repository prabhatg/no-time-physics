# The held-out seed crosses in the two-field calculation

[Forecast](../plan.md) · [Parent](bigger.data) · [Held-out records](held.data) · [Score](score.log) · [Dispersion challenge](../waves/README.md)

![Prior and held-out radial histories](result.svg)

The held-out mean over the final five records is **.173565565** including zero, below .1745715662 by .001006. The original value was .173553514. Without zero the two are .172927266 and .172690165. Across 96 samples from mt=4800 through 20000 the new trajectory has nine individual crossings below the ceiling with zero, fourteen without. Maximum late complete nonoverlapping five-record block difference including zero is .004712. Energy drift .6405% and maximum UV share 3.6552% pass the internal criteria. Arb checks the printed scores. The fields themselves are numerical.

Run the original periodic 64³, mL=36 nearest-neighbor solver and projection from [LAW-0272](../../LAW-0272/long/README.md). Seed 269 replaces 268, all other launch and sampling parameters fixed. Both fields share a discretization. Their agreement does not repair the difference from smaller boxes. Two builds check reproducibility of one held-out trajectory. They are not independent physical samples.

The [spectral test](../waves/README.md) restores near-on-shell pair access at a higher momentum cutoff and demonstrates a phase-reversed rival. The original stencil still has the obstruction. The [additional scalar](../geometry/README.md) is absent from both trajectories. We therefore report no posterior crossing probability for the continuum or graded theory. A held-out sign on this particular stencil is the only forecast scored here.
