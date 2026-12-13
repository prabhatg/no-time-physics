# Reproduction and evidence limits

[Core freeze](https://github.com/prabhatg/no-time-physics/commit/10cb3f0738e452f22533b40387f97d6a1b2562ca) · [Probe and bound freeze](https://github.com/prabhatg/no-time-physics/commit/b2d85fa737b29cdb646cc5d5fa0e7fcb1e5f529b) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

In the extracted LAW-0124 directory, with pinned tools on PATH, run

~~~bash
bash verify.sh
~~~

The script hashes the payload, copies only inputs to an empty directory, verifies both frozen designs, regenerates every result, compares the two solver runs and rechecks every manifest entry. The manifest excludes itself. To check mathematical tolerances on another platform run bash simulate.sh in a disposable copy. Numerical text, image bytes or satisfiable models can vary by runtime. There are no random draws.

| Code | Output and checks |
|---|---|
| [shells.py](shells.py) | [36 exact sizes](sizes.csv) and [resonance](resonance.csv). Final fractions are hexadecimal numerator/denominator to avoid Python's decimal digit cap. The first decimal export stopped at this cap. No probabilities were approximated for the bound check. |
| [dynamics.py](dynamics.py) | [Spectra](spectra.csv), [instantaneous diagnostics](transient.csv), [near-resonant windows](delay.csv). Dense bit graph and independent symmetric tridiagonal compression at seven modes. Spectral clustering thresholds 10⁻⁹, 10⁻¹⁰, 10⁻¹¹. Largest disagreement with exact dephasing 6.52×10⁻¹⁴. Evolution, energy, reciprocal start and conjugate echo checks below 9×10⁻¹⁴. The known dark launch cancels contact amplitude between Walsh modes with masks 3 and 16. |
| [action.py](action.py) | [Interventions](policy.csv), [references](bypass.csv), [ledger](ledger.csv). Coherent amplitude enumeration, controlled transpositions, order and flag attacks. Shares the transport theorem with the full model. No direct exponential of the graph times all apparatus registers. |
| [meters.py](meters.py) and [pinch.py](pinch.py) | [Backaction](meters.csv), [individual dials](dials.csv), [rational checks](pinch.csv). β,δ,λ and time are reduced units. Adj=True means the coherent adjacent-state challenge. Z arm basis states are summed coherently for dial readings. Blank entries indicate an unscored zero-weight ratio or no instantaneous dial requested. Tiny nonzero right probabilities at zero are floating point residuals. Exact trace projection verifies 12 sector means for localized inputs. |
| [work.py](work.py) and [kernel.py](kernel.py) | [Work](work.csv) and [microscopic certificate](kernel.csv). Independent cases use the closed binomial distribution. SymPy verifies the first four orderings and tighter bound exactly. The generic extremizer is also checked by the solver. The even-only column is restricted to even initial levels. |
| [adversary.py](adversary.py) | [53 replayable queries](queries.smt2), [models](solver.log), [standalone](standalone.log), [nine witnesses](witnesses.csv). Collision order j,k,j′,k′. Support order is lexicographic + before −. The diagonal rival table is indexed by A and selector. Each witness is checked against its original constraints and replayed by the exact shell or amplitude code. |
| [figure.py](figure.py) | [Figure](reader.png) uses the exact sizes and work rows. |

## Proof boundary

[Spectrum.lean](Spectrum.lean) proves 12 statements. These include cyclic visibility, disjointness given a cross-element gap, its scaled rank-one algebra, odd-ratio parity, a merge identity, the variance inequality and a conditional tensor iteration. [Engine.lean](Engine.lean) proves 19 statements on commuting permutations, reversals, sign interventions, preserved records, integer accounts and the four-success moment certificate. [Spectrum axioms](Spectrum.log) and [engine axioms](Engine.log) contain no placeholder proofs or added axioms. Algebra on integers applies after clearing rational denominators. The real spectral theorem, complex dynamics, unitary embedding, trace projection, ergotropy interpretation and field laws are analytical steps outside Lean. In particular the work lemma assumes the two feasible rearrangement bounds.

Z3 produced 44 unsatisfiable negations and nine satisfiable cases. Collision searches are bounded by the named bank sizes. Continuous algebra and probability claims use the displayed real constraints. The exact many-mode sums and algebraic coefficients come from Python rational arithmetic and SymPy. No final unknowns, timeouts or unresolved numerical test failures. Development included fixing two discharged Lean tactic goals and the forced-policy assumption documented in [review](review.md). The previous LAW-0123 archive independently passed its 38-entry replay before this study.
