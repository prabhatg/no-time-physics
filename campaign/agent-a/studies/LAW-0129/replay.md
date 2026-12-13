# Reproduction and limits of verification

[Frozen inputs](https://github.com/prabhatg/no-time-physics/commit/ecc9c164790f9dde12c2483cb8906c79b0114840) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

From the extracted study directory with the pinned Python, Lean and Z3 environments on the path run

~~~bash
bash verify.sh
~~~

This checks the manifest, copies only input files into a new directory, verifies the frozen design digest, regenerates the outputs and checks every hash. Font and numerical libraries can change byte hashes across platforms. Use $10^{-9}$ absolute tolerance for identities and $10^{-7}$ for low-energy cutoff comparisons. The hypothetical corrected work interval of ±.01J is separate. It treats J as known. A real calibration would require a joint uncertainty budget.

| Artifact | Coverage |
|---|---|
| [law.py](law.py), [ledger](ledger.csv) | 13 spectra, 156 oriented transfer accounts, 39 small-width Gram checks, exact positive-kernel moment witnesses, 40 spin ratios. A finite Gram test can reject a kernel. Passing it alone does not prove positivity at all widths. |
| [loop.py](loop.py), [convergence](convergence.csv) | Magnetic phase overlaps, 160 finite matter-transfer cases, reversal, source and contact energies, finite references, recoil and pulse errors. Aligned cutoffs 8 through 64. The worst reference comparison at cutoff 16 for the paid model is below $3\times10^{-12}$. This is convergence evidence on the stated launch, without an operator norm claim on the infinite tail. A separate dense exponential checks selected evolutions. |
| [bridge.py](bridge.py), [mesh](mesh.csv) | Sparse integer incidence and cycle identities on six graphs. Independent integration of response, 343 oblique Born–Infeld configurations and linearized wave tests. Raw finite magnetic steps have truncation error up to about $1.04\times10^{-6}$ at the largest field. Stable two-step extrapolation checks the zero-step limit at $10^{-9}$. The raw values are preserved. |
| [instrument.py](instrument.py), [readout](readout.csv) | Terminal losses, source completion, reversed charge, signed work and common reference bias. |
| [Flux.lean](Flux.lean), [axioms](Flux.log) | 16 kernel statements including the integer curvature recurrence, moment identities and saturation for finite equal-weight lists, loop translation, orthogonality and resource implications. |
| [Cone.lean](Cone.lean), [axioms](Cone.log) | 11 kernel statements on scalar cancellation, determinant and full two-polarization elimination in cleared integer algebra. |
| [solver.py](solver.py), [SMT-LIB](queries.smt2), [witnesses](solver.log), [standalone](standalone.log) | 47 real and integer counterexample exclusions, seven satisfiable constructions. The latter are cross-checked against moment, geometry, polarization, sign and contact tables. |

Lean uses Std. Integer cancellation is a discrete instance of the algebraic proof, and Z3 separately checks the corresponding real pointwise implications. The continuous measure limit, differential equations, Lie group arguments, spectral equivalence and physical assumptions are not formalized end to end. All theorem names and axiom dependencies are logged. A preliminary automated polynomial tactic failed on an isolated algebra trial, so the final developments use explicit integer identities. Final runs have no admitted proofs, unknowns or timeouts. The parent LAW-0128 replay was also verified. Two independent AI reviewers provided internal checks. There are no new observations.
