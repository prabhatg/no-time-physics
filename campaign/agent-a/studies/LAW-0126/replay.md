# Verification map

[Frozen design](https://github.com/prabhatg/no-time-physics/commit/51a457cb8164f675cddc64f44d0dc71632f8a72c) · [Environment](environment.txt) · [Payload hashes](MANIFEST.sha256)

From the extracted LAW-0126 directory, put the indicated Python environment, Lean and Z3 on the executable path and run

~~~bash
bash verify.sh
~~~

The script checks all hashes, copies only sources and input documents into a fresh directory, verifies the protocol digest, rebuilds outputs with one BLAS thread and checks the manifest again. The exact integer computation dominates runtime. The hashes test byte reproduction on the pinned environment. Different BLAS, plotting and font builds can change decimal strings and raster bytes. For scientific comparison use absolute tolerance $10^{-9}$ on identities and $10^{-7}$ on occupations and compare exact fractions separately.

| Source | Scope |
|---|---|
| [graph.py](graph.py) | 23 Hamiltonians, 84 diagnostic rows, echo, derivative and independent matrix exponential on the nominal graph. Largest logged residual below $3\times10^{-14}$. Pinch at spacings $10^{-11}$ and $10^{-9}$ with agreement. The disconnected zero-coupling case has coincident levels and exactly zero task by connectivity. No unresolved splitting affects the reported conclusions. |
| [forecast.py](forecast.py) | Ladder amplitudes, interventions, sharp count bounds using 80 decimal digits, resource and loss ledgers. |
| [audit.py](audit.py) | Register operations, hidden supply and passive tag, exact interval integration formula evaluated numerically, field signs. A sampled singular-value relaxation is only a cross-check. |
| [exact.py](exact.py) | Independent graph ordering, integer polynomial arithmetic, full [hexadecimal ratios](exact.log). An initial dense exact solve was stopped for cost and replaced by polynomial Euclidean elimination. Both final cases complete. |
| [Receipt.lean](Receipt.lean) | [13 theorems](Receipt.log). Admissible path cut, receipt history, counterpath, register permutations, injectivity, private recovery obstruction, integer ledgers. |
| [Spectrum.lean](Spectrum.lean) | [12 theorems](Spectrum.log). Integer recurrence and Wronskian telescope, aggregation and cleared scalar inequalities including the window implication. The residual bound requires a nonnegative amplitude scale. The first development attempt omitted that hypothesis and failed. |
| [solver.py](solver.py) | [48 queries](queries.smt2), [witnesses](solver.log) and [standalone replay](standalone.log). 42 counterexample exclusions and six satisfiable constructions on the indicated exact real and integer domains. No unknowns or timeouts in the final runs. |

Lean uses Std with axiom reports for every theorem. Neither Lean nor Z3 formalizes the entire complex Hilbert space, Fourier analysis, exact polynomial program or a physical realization. The analytical proof supplies those mathematical connections. The scalar implications in Lean use integers in common scaled units. The real polynomial bounds are separately checked in Z3. The finite SAT walks are checked against Hamiltonian edges. The feed and readout values are compared with the explicit models. The mixed-policy and collision examples are elementary arithmetic and register counterexamples. The solver logs do not constitute independent physical observations.
