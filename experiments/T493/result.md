# T493 · A collective fermion phase clock on a closed magnetic loop

Of 8 issued configurations, 6 returned, 1 missed the return budget, and 1 exhausted its recorder. At 0.001 Ramsey Y polarization, candidate misses were 0 and rival misses were 4. Worst absolute residuals were 2.55351296e-15 and 0.124807787. Changing the evaluator resolution changed a reading by at most 3.55e-15.

For two particles, a fermionic boundary sign is equivalent to shifting the applied boundary twist by π in the hard-core model. A known twist is necessary for the discrimination.

[Signed case results](scores.csv) · [Instrument readings](instrument.json) · [Registered assumptions](protocol.md) · [Figure](figure.svg).

The post-score exact integer-matrix check verifies all four oriented operators in both representations. For half filling the three non-boundary hops carry the same sign as hard-core bosons and every closing hop changes sign. Consequently an unknown π shift in the boundary Peierls phase is indistinguishable from the statistical sign for *all* these clock and occupation measurements. The sign is identifiable in these fixtures only relative to the independently fixed flux convention. [Executable check](twist-check.py).
