# G103 · Boundary measurements and hidden topology

Three stations can obtain exactly the same steady currents and all three fastest transit readings from either a four-node star or a three-node triangle. A pulsed first-return measurement separated them. On the star **one half** of launches from station A first returned to A. On the matched triangle **zero** did. The clocking and branching of the pulse are physical assumptions of this comparison.

| Boundary measurement | Star | Matched triangle |
|---|---:|---:|
| A output current at voltages (1,0,0) | 1/4 | 1/4 |
| AB, AC, BC fastest arrivals in relay ticks | 5, 8, 9 | 5, 8, 9 |
| First arrival fractions from A at (A,B,C) | (1/2, 1/3, 1/6) | (0, 2/3, 1/3) |

Isolated arms had resistances 2, 3 and 6. Eliminating the central potential gave identical terminal response at every imposed voltage, including the common-mode null. An independent nodal solve and timestamped relay simulation reproduced the frozen results. With one tick per triangle edge the timing equivalence failed, giving first arrival at one tick for every distinct pair. With matched delays a Euclidean triangle can display the same three lengths as the branching tree. Inferring interior geometry requires a transport law and a choice of accessible measurements. This study supplies resistances, clocked delays, conductance-weighted branching and ideal absorbing ports. It reconstructs no absolute time or gravitational dynamics.

[Measurements](observations.csv) · [Frozen predictions](forecast.csv) · [Checks](checks.csv) · [Figure](figure.svg) · [Electrical network benchmark](https://websites.umich.edu/tfylam/AMSBowdoin.pdf)
