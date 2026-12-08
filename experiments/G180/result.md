# G180 · Gauge flux distinguishes sources with the same short clock record

Two sources with identical one- and two-contact Ramsey probability laws produced different gauge flux distributions. After eight contacts, the probability of SU(2) flux j≥1 was **0.400476** under one fixed flip rate and **0.311669** when the source chose between two rates for each train. The frozen homogeneous prediction was 0.398660 for both. Its errors were 0.001817 and **0.086991** respectively. The registered mixture predicted 0.305587, within 0.006081 of the heterogeneous reading. [Observations](observations.csv) · [Numerical forecasts](predictions.csv)

| Held pulse source | Fixed-rate predictions passing / 12 | Mixture predictions passing / 12 |
|---|---:|---:|
| Fixed rate | 12 | 4 |
| Per-train mixture | 4 | 12 |

The sources share the same mean flip probability q. Equal-weight components q±d have second moment q²+d², which exceeds q² by 0.0324 for d=0.18. Three consecutive contacts of the same sign have probability (1−q)²+d². A third reference Ramsey measurement would give an ensemble X contrast of **0.160054** for the homogeneous specimen and **0.123706** for the mixture. This reading is an independent criterion for distinguishing the two specified alternatives. More general source laws could still coincide on all three. A replayed Z3 query verifies the two polynomial moment identities over the reals by returning unsat for their negation. The relation to physical observables uses the supplied source and instrument rules. [Polynomial statement](aliases.smt2) · [Third-contact control](controls.csv)

Increasing the electric-spin cutoff from j=4 to j=6 changed the reported probabilities by at most 2×10⁻⁹ to printed precision. Estimated calibration shot uncertainty for the eight-contact, fixed-rate j≥1 prediction was 0.000920. The calibration-equivalent source ambiguity is much larger. The square plaquette geometry, compact group, local Casimir and character operators, field coupling and projected flux measurement are supplied. The result identifies which environmental information a small non-Abelian gauge instrument can distinguish. A dynamical matter sector, physical lattice spacing and continuum limit remain open. [Cutoff data](cutoff.csv) · [Protocol](protocol.md) · [Scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md)
