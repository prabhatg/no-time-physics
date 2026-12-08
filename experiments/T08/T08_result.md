# T08 · A finite receiver breaks the original probe-A match

Two routes that gave A the same signed reading at T07's absorbing port gave **+0.398609 and +0.340591** with a finite unitary receiver. B still separated the routes. The primary transfer test failed because the A difference was 0.058018, above the frozen tolerance of 0.005. Neither route was refitted after changing the receiver.

| Receiver and route | Probability of detection | A phase Q | B phase Q |
|---|---:|---:|---:|
| T07, complete absorption, R1 | 1.000000 | +0.200000 | +0.119198 |
| T07, complete absorption, R2 | 1.000000 | +0.200000 | +0.184075 |
| T08, 32 sites at gate 16, R1 | 0.551875 | +0.398609 | +0.192276 |
| T08, 32 sites at gate 16, R2 | 0.591773 | +0.340591 | +0.338932 |

The B difference at the primary setting was −0.146656 (R1 minus R2). The preset B threshold was 0.020 in magnitude and the minimum required detection probability on each route was 0.05. Those two criteria passed at all 28 settings. None matched A within tolerance. The closest A difference on the grid was 0.032295, at 64 sites and gate 64. The grid does not exclude a crossing at an untested gate or a pair of other routes matched on this receiver. [Frozen criteria](T08_protocol.md) · [Fixed routes and absorbing-port baseline](routes.csv) · [All scores](differences.csv)

## What changed physically

The carrier begins at the launch junction. A and B each exchange one excitation with it at their labeled sites. A closed chain of blank sites receives the carrier at the reunion junction and permits coherent return. At an externally selected time, an evaluator measures chain occupancy on a new preparation. Summing over all chain sites gives an unnormalized internal matrix D. Its trace m is the detection probability. The phase reading Q is −2 Im D[j,S]/m. T07 instead integrated the flux of excitation lost to a permanent sink. T08 conditions on occupancy at one gate. A carrier presently in the chain has not left a permanent arrival record. The two analyzers still require separate ensembles.

Doubling the chain from 32 to 64 sites changed each primary phase and probability by less than 1e−12. At the later gate 32, the R1−R2 B difference was +0.034068 for 8 sites and −0.106342 for 64. Thus the far boundary can matter on the grid, while moving it farther had negligible effect at the primary gate. The receiver also changes the coupling seen by the reunion port and the collection rule. This comparison cannot attribute the lost A match to an end reflection alone. [Conditional phases and populations](readings.csv) · [Unnormalized matrices](matrices.csv) · [Gate and length comparison](receiver.svg)

## Numerical and physical scope

The Hamiltonian is an ordinary tight-binding quantum model in units of J. Its topology, route hopping, relative contact strengths, analyzer orientation, state preparation, and external gate time in ℏ/J are supplied. Finite unitary storage removes the irreversible sink from the simulated evolution. The evaluator still supplies time and performs a measurement. The findings determine how robust a specific absorbing-port match is to a detector change. Establishing a shared interval with this receiver would require independent calibration and a new held-out test.

An independent sparse matrix exponential, assembled by enumerating hopping transitions, reproduced both primary full-state vectors within 2.29e−14 elementwise. Applying the inverse unitary recovered the launch vectors within 7.64e−14 in Euclidean norm. The maximum total norm-squared error anywhere on the grid was 7.62e−14. At the primary gate the blank route delivered probability 0.450086 with probe excitation below 1.4e−30. Detaching its chain gave zero receiver occupancy. All 119 numerical and apparatus checks passed. These checks verify the simulation; the frozen transfer prediction missed. [Checks](controls.csv) · [Reproduce](README.md)
