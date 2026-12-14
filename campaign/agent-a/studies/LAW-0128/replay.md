# Reproduction map

[Frozen inputs](https://github.com/prabhatg/no-time-physics/commit/69a3f2f537c3793b578c59b06fdd0094717794d8) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

From the extracted LAW-0128 directory, with the pinned Python environment, Lean and Z3 on the path, run

~~~bash
bash verify.sh
~~~

The script checks every hash, copies only source and input documents into a new directory, verifies the protocol digest and rebuilds outputs including the figure. Numerical and font libraries can affect byte hashes. For scientific checks use absolute tolerances of $10^{-9}$ on identities and $10^{-7}$ on probabilities. Compare exact fractions and the modular or integer witnesses separately. No stochastic sampling is involved.

| Files | Scope |
|---|---|
| [field.py](field.py), [spectra](spectra.csv), [motion](motion.csv) | 28 configurations, 140 diagnostic states, window integrals and rational upper bounds. Tiny raw weights below tolerance are not reliable relative estimates. Opposite-parity splittings round to zero for some cases. The valid projection has exactly zero cross terms between parities. |
| [exact.py](exact.py), [rational results](exact.log) | Independent integer trace-moment construction for both sectors at eight links. Hex fractions, decimal summaries and floors are preserved. |
| [audit.py](audit.py), [checks](audit.log) | Physical arm states, charge and divergence, inverse operations, controlled route marking, finite local verdict, all tag words, signs, loss, screening and source swaps. Expanded contact results use whole clustered eigenspaces. Changing the grouping threshold from $10^{-11}$ to $10^{-9}$ changes valid weight by less than $10^{-14}$. The mechanical levels are effective labels. |
| [transfer.py](transfer.py), [held-out predictions](transfer.csv) | Exact field increments, hypothetical scalar charge probes, enumeration of alternative charge groups, two copies, disconnected control. The cyclic third-unit probe needs an enlarged source. |
| [Gauss.lean](Gauss.lean), [axioms](Gauss.log) | 13 kernel statements on finite-chain telescoping, closure, saturation, extra charges, modular aliasing and local edge implications. |
| [Work.lean](Work.lean), [axioms](Work.log) | 13 kernel statements on integer cut costs, quadratic uniqueness given constant curvature, screening intervals, scaled norm, comparison and ledger implications. |
| [solver.py](solver.py), [queries](queries.smt2), [models](solver.log), [CLI](standalone.log) | 43 real and integer exclusions and nine satisfiable attacks. Finite chain constraints through 128 links, layer widths up to eight, real algebra and counterexamples with independent arithmetic checks. No unknowns or timeouts. |

The full complex quantum dynamics, spectral bounds and physical applicability are argued separately from formal arithmetic and finite solver results. Lean development initially required explicit rewriting of nested integer products and the natural-number induction index. There are no admitted proofs. The parent LAW-0127 archive passed a separate clean replay. All published forecasts here concern models. No comparison with laboratory measurements is counted as a pass.
