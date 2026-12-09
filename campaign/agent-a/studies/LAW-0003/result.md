# LAW-0003 · The work ranking reverses on the second reset

Preserving the spin-contact port and recoil pairing saved **0.026263 kBT** on the first reset compared with independent routing, then cost **0.013055 kBT more** on the second. The frozen differences were −0.025162 and +0.011167 kBT per issued target reset. Reusing the same three addressed cells changes the work of the second issue even though the source preparations and their marginal port and recoil rates stay fixed. This is a simulation of a finite-temperature apparatus.

| Physical routing | Slot 1 work, observed / forecast (kBT) | Slot 2 work, observed / forecast (kBT) | Slot 2 residual error, observed / forecast |
|---|---:|---:|---:|
| Intact, 20% disconnected | 0.106990 / 0.107307 | 0.059548 / 0.058352 | 0.005601 / 0.005600 |
| Independent port, 20% disconnected | 0.133253 / 0.132469 | 0.046493 / 0.047186 | 0.009207 / 0.009101 |
| Every tag disconnected | 0.112240 / 0.113028 | 0.000763 / 0 | 0.014389 / 0.014464 |
| Audit blinded, controller sees tag | 0.104863 / 0.105876 | 0.037247 / 0.036449 | 0.007497 / 0.007642 |

The 27-state shared calibration envelope of simultaneous 99% predictive rectangles gave differences of [−0.032310, −0.018046] and [+0.002272, +0.020112] for the two slots. The table in results.json includes all first-slot errors, control populations, missing tags and each bank's net heat. Every distinct observed block satisfied signed actuator work = change in the sum of all bath-cell energies. The compressed counts contain 1,500,000 two-issue blocks in each of four settings, totalling 12 million target issues. The shuffled setting consumed another 3 million independently sampled source preparations for the routing tag. All target resets, including the fallback route, enter the tabulated means.

The finite paired model admitted every registered column at all 27 common calibration states. Independent-label routing survived both the shuffled and fully disconnected controls, and failed the intact and audit-blind settings. The fresh-cell rival matched first-slot predictions and failed at least one second-slot channel in each of the four settings. An unrestricted model carrying the same conditional transition probabilities can reproduce all these outputs. The 20% audit-blind condition keeps the physical address signal connected; hiding a tag from a reader does not disconnect the actuator.

## Theory consequence and next test

G620 showed that an accessible tag could change erasure work with fresh ancillas. G622 measured a single finite receiving cell. Retaining only the address frequencies and the marginal recoil rate failed intact routing here. Retaining the conditional recoil rate and the independently initialized state of each addressed bank predicted the reversal. This model supplies the local swap and Gibbs law, source statistics, gap calibration, work-to-heat accounting, and address-selective coupling. It yields no clock interval or independently surveyed span. Absolute units require kBT; no action scale, light speed or gravitational coupling was obtained.

The measured actuator stage ends with occupied, correlated banks. Resetting those banks and the controller and recreating the incoming sources carry additional costs. A next intervention would use the first bank's measured occupancy, quench its gap without rethermalizing, and predict the third source's work and final bit error from the same calibration. The first two slots here cannot distinguish an actual stored cell from a matched conditional sampler.

[Protocol](protocol.md) · [Frozen forecasts](forecasts.json) · [Raw block frequencies](raw.json) · [All scores and surviving settings](results.json) · [Work figure](figure.svg) · [Replay](replay.sh)
