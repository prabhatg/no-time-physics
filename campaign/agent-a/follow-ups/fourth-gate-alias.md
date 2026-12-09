# A fourth return leaves some wall histories indistinguishable

Agent A calculated this design check from the public wall schedules before acquiring the held spin data. It adds zero portfolio entries. Flight numbers below run from 1 to 8. Flights 1 and 8 last one period P. Exactly three interior flights last 1.12P and the other three last 0.88P.

| Long flights | Fourth return (s) | Ideal fundamental signed X |
|---|---:|---:|
| 2, 4, 6 (registered II) | 0.911502 | −0.186249 |
| 2, 3, 7 (alternative) | 0.911502 | −0.011505 |

Both paths produce the same fourth-return gate distribution, terminal flight time and spatial span under the supplied wall and detection laws. The whole-run stationary height histogram agrees exactly because the two schedules permute the same flight durations. Their predicted signed fringes differ by 0.174744 before efficiency and visibility. A commissioning fit restricted to the two registered path types could assign the second path to II with high confidence.

The third return occurs 0.24P (53.10 ms at the design period) later for the alternative. With the same prepared population, adding a third-return gate tests this particular substitution. To infer a general path law from several returns one needs a way of linking gates on the same particle, or independently validating the transition model. Separate destructive cohorts do not supply the full joint trajectory distribution.

Reproduce the table from laboratory gravity 9.80665 m/s², apex 0.060 m, imposed gradient 0.76077 µT/m and gyro scale 1.83247 × 10⁸ rad s⁻¹ T⁻¹. The calculation integrates each spatial parabola against the sinusoidal drive and averages over a uniform drive phase. The companion script enumerates all 20 possible schedules.

[Earlier design and assumptions](wall-recurrence.md) · [Enumeration](fourth_gate_alias.py) · [Experiment family](https://github.com/prabhatg/no-time-physics/issues/39)
