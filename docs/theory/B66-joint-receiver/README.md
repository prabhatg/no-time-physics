# Joint fourth-material receiver test

On 16 new device configurations the weak-plus-width calibration predicted both material clocks, two atom-fringe quadratures, spring displacement, exported heat and total battery debit. All 112 component means met 0.01. Substituting the third-material action passed 96/112. All 16 misses were fringe components on material B. Assigning the heat packet the stored packet’s faster travel time passed 24/112. This follow-up combines the instruments after the individual experiments were scored. Its numerical predictions precede the joint evaluation.

In a separate heat-free hold, both references have stopped and the spring remains unloaded. Holding the probes for 0.4 or 1.7 more reference cycles gives exactly the same three local endpoint increments. Yet their phase differences between the two holds are 0.949 and 0.663 rad. This construction exhibits a limitation of those specific local records. An independently powered clock or another accumulating material record could distinguish the holds.

The Z3 query separately tests whether two distinct correction counts from {0,1,2} can predict secondary phases within 0.001 cycle, modulo an integer, at the assumed ratio 131/100. Z3 4.13.3 returns unsat. This is an arithmetic check of the powered reference and the stated fault class. The apparatus dynamics are numerical. No Lean proof was run.

[Protocol](protocol.md) · [Pre-launch forecasts](forecast.csv) · [Branch readings](joint-launches.csv) · [All scores](joint-scores.csv) · [Exact depletion witness](depletion-check.csv) · [SMT query](check.smt2)

Run `bash replay.sh` in the extracted directory. Python 3.12.16 and the Z3 shared library 4.13.3 were used. B62 supplies the third-material action calibration, carried as a dimensionless number in reference units. The finite powered device, holding times, material Hamiltonian, rod, spherical source conventions in B66 and the assumed local oscillators do not constitute a derivation of time or distance.
