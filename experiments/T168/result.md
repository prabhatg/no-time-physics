# T168 · Does arrival order determine the next physical receiver contact?

On the two live fixtures a later-arriving carrier sometimes gained admission ahead of one already waiting. Both arrivals and the instant at which the piston completed its reset came from carrier/store momenta and the supplied distances. An opposed-force balance settled conflicts. Replacing it with a FIFO pawl failed **55 of 60 eligible clock comparisons** on live fixtures. The largest bin error was 0.534764 and the largest pooled error was 0.219246.

| Actual arbitration | Route | Contested grants | Exactly simultaneous dock arrivals in contested grants | Older waiter overtaken |
|---|---|---:|---:|---:|
| Pressure balance | Flint | 117 | 21 | 70 |
| Pressure balance | Slate | 93 | 17 | 45 |
| FIFO | Flint | 94 | 24 | 0 |
| FIFO | Slate | 85 | 17 | 0 |

Each row counts 256 trace grants before detector stopping, eight for each of 32 distinct initial conditions. These counts weight each preparation equally. Stopped means in meters.csv instead use the laboratory preparation probabilities and original-launch survival. For example, a live slate launch encountered 2.590516 contested grants on average before stop.

Changing the order in which the two numerical lane updates executed preserved the complete physical trace on all 128 route/fixture/preparation combinations. Both carrier arrivals are recorded before testing the balance. An analytic solver without stepping also reproduced the clock ensembles. These checks establish implementation independence for this model's simultaneous-event convention. The local pressure law, piston law and Newtonian temporal order are supplied. A real mechanism would need its own measured transient response near contact.

## Calibration and limits

The six stochastic preparation/readout probabilities were estimated on 524288 local Bernoulli trials each. Their single-rate binomial standard errors range from 0.000542 to 0.000689. The strong-recoil spin torque and dock shift use ideal local measurements. The diagonal spin recoil phase was set to twice the rotor's kick as a constitutive coupling. The pulse shape, lab clock, guide lengths, kinematics, energy unit and actuator transfer laws are assumed. Held probabilities were summed over all prescribed initial arrangements and microscopic pointer/bath states. The reference-stack serialization uses 12 significant digits.

[Protocol](protocol.md) · [Per-route outcomes](scores.csv) · [Figure](figure.svg)
