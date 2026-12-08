# G161 supplement · Collective diffusion and a density-dependent clock

A ring with a conserved number of particles relaxed with a measured dynamic exponent of **1.9915 ± 0.0097** (Monte Carlo standard error). Four times as many sites increased the slowest measured relaxation from 6.51 to 102.94 proposal sweeps. A single-bond counter trained at half filling registered just 0.439 of its calibrated reading when the 32-site ring contained four particles, even though the same number of proposals occurred. One reading measures the decay of a density pattern. The other counts local exchanges that produce distinguishable motion.

| Ring sites | Particles | First-mode relaxation, sweeps | Inferred diffusivity, site²/sweep | Second-mode amplitude remaining |
|---:|---:|---:|---:|---:|
| 16 | 4 | 6.510 | 0.9961 | 0.14035 ± 0.00697 |
| 32 | 8 | 25.766 | 1.0067 | 0.13465 ± 0.00462 |
| 64 | 16 | 102.942 | 1.0079 | 0.13008 ± 0.00330 |

The simulation evolved 4,096 independent many-body configurations per size. Each local proposal permutes two neighboring occupation bits. Taking a single-site expectation gives the discrete heat operator exactly because the incoming occupation enters linearly, even when occupations are correlated. This predicts both wavelength-dependent decay factors without fitting a rate at a held ring size. A separate 28-configuration transition matrix verified the first two harmonics on eight sites. The exact lattice error against the continuum decay law decreased with each size for both harmonics. The finite stochastic trials support diffusive scaling on these rings. They supply no theorem about larger systems beyond the exact mean-density recurrence. [Raw mode measurements](modes.csv) · [Complete small-system check](exact.csv)

![Relaxation versus ring size and relative activity of a local counter](figure.svg)

## Which events can act as ticks?

In the fixed-occupancy equilibrium ensemble, the probability that a proposed bond exchange is visible is 2K(N−K)/[N(N−1)]. At N=32 the half-filled observed rate was 0.5191 successes per expected local proposal, compared with 0.06470 for one particle. Using the same half-filling calibration, the one-particle reader inferred 0.1246 of the exposure. The completely filled ring registered zero successes in all trials while recording 6.006 local proposals per trial on average. This isolates an ambiguity in an activity-only clock when the density of possible interactions changes. Even at fixed density, the eight-site patterns 11001100 and 10101010 give instantaneous activity probabilities 1/2 and 1. [Local counter results](clock.csv)

The causal-graph control replayed identical local exchanges under two different orderings compatible with their shared-site dependencies. Every event retained the same success flag and both schedules reached the same final state. Together the 38 registered numerical, clock and scaling checks passed. The graph is a graphical representation of an exclusion process generated using uniform bond proposals. Both the ring distance and the conversion of N proposals to one sweep are supplied. The model captures the hydrodynamics of one conserved scalar and gives no derivation of the momentum or energy equations of a fluid. The relationship to the battery clock in the main experiment is the sensitivity of a count to which local events an instrument can physically register; the ring and battery are separate preparations. [Event graph](graph.json) · [Scored checks](checks.csv) · [Frozen protocol](protocol.md)
