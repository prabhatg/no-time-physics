# Verification and scope

[Frozen inputs](https://github.com/prabhatg/no-time-physics/commit/30b3b2d5cb6501ff229b203e0888cd8f6592d4d9) · [Versions](environment.txt) · [Hashes](MANIFEST.sha256)

With the listed Python environment, Lean and Z3 on the path, run from the extracted study directory

~~~bash
bash verify.sh
~~~

The script checks the manifest, copies only source and input documents into a new directory, verifies the protocol, re-creates outputs and checks all hashes. Platform-dependent last digits, font or plotting differences can change hashes. Scientific absolute tolerances are $10^{-9}$ on identities and $10^{-7}$ on occupations. No Monte Carlo estimates, fitted parameters or observations enter these tables.

| Files | Coverage |
|---|---|
| [model.py](model.py), [scalar](scalar.csv), [lifted](lifted.csv) | Seven scalar graphs through 1234 vertices, folded symmetric and antisymmetric evaluation, 55 evolution tests on 1120-dimensional port-pointer graphs, all-edge intertwining, current and reversal. Largest lifted residual below $5\times10^{-13}$. |
| [readings.py](readings.py), [cases](rivals.csv), [ledger](ledger.csv) | Four-tag amplitudes, 60 instrument settings, explicit 2240-state verdict graph at fixed B and selector with clearing maps in transported coordinates, loss, hidden swaps, overlap, reuse and field assignments. The large payload spaces are reduced analytically. |
| [split.py](split.py), [certificate](split.log), [comparison](splitting.csv) | Modular Gram determinant bound plus analytical dark modes. Initial 280-dimensional cyclicity assertion failed. The corrected reachable dimension is 278. The full defect graph has 562 neighboring gaps below $10^{-9}$ including degeneracies. Grouping at $10^{-11}$ and $10^{-9}$ agrees for the frozen shift. Smaller shifts are handled by proven sector separation. |
| [Port.lean](Port.lean), [axioms](Port.log) | 15 kernel statements on intertwining, adaptive history induction, feed swaps, verdicts, storage and routing. |
| [Bounds.lean](Bounds.lean), [axioms](Bounds.log) | 15 kernel statements on scalar identities, integer-scaled inequalities, phase range, optimality coefficients, correlation interval, rank-one exclusion, pooled decision and jump arithmetic. |
| [solver.py](solver.py), [SMT-LIB](queries.smt2), [witnesses](solver.log), [standalone](standalone.log) | Exact real and integer algebra with 41 excluded violations and eight constructive models. Witnesses include two calibrated endpoints, phase and tag parameters, flow assignments, a false receipt and a feed swap. The endpoint witness uses rational .291 for c. The exact golden-ratio calibration is checked separately. |

The proof assistants do not certify the complete Hilbert-space reduction, geometric argument, physical implementation or Python calculations. Those are presented separately. Initial proof development required expansion of products and removal of unused hypotheses. A Python witness reader expected a rational instead of an integer and was corrected. Final checks have no admitted proofs, unknowns or solver timeouts. The parent LAW-0126 archive also passed a clean replay before this study's evaluation.
