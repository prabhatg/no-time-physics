# LAW-0087 · How a returning clock detects a hidden material setting

[Issue #247](https://github.com/prabhatg/no-time-physics/issues/247) · [Frozen forecasts](https://github.com/prabhatg/no-time-physics/commit/97ad79f28d99db1b9c97eeb756cf1cfb09c5f5df) · [Protocol](protocol.md) · [Replay](../../archives/LAW-0087-replay.zip) · [SHA-256](../../archives/LAW-0087-replay.sha256) · [Next test](next.md)

**Matching every short calibration through ABC can leave a 0.638 disagreement on a longer route.** A hidden material orientation persists for one launch. Its signed contribution averages away on the short routes. On a return to the same port the clock encounters the same orientation again, and its squared contribution survives. The loop ABab detects this difference. Lowercase means reverse traversal.

A second problem survives even that loop. A phase of π on each reverse contact cancels on ABab. It reverses the entire signal on ABCcba, giving the maximum possible complex difference of 2. One forward and one reverse contact expose it. These are synthetic, noiseless counterexamples. They rule out a general inference of common clock response from the shorter records.

![Of 256 double readings the four checks leave 96 accepted and 160 refused](comparison.svg)

| Cumulative double calibration | Accepted within 0.01 | Accepted over 0.01 | Refused |
| --- | ---: | ---: | ---: |
| Empty route | 176 | 80 | 0 |
| Add A, B, C, AB, AC, BC | 176 | 80 | 0 |
| Add ABC | 146 | 46 | 64 |
| Add ABab | 132 | 28 | 96 |
| Add Aa, Bb, Cc | 96 | 0 | 160 |

The rows reuse the same 16 devices and 16 held words. Each check accepts or refuses a whole device. All 256 unit readings agreed within 1e−10, with only four distinct unit fixtures repeated across the double laws. The primary rule recovered all 64 direct double readings. Treating the double probe as two independent copies of a whole unit route missed 54 of those 64. Inverting each doubled rotation recovered all 64 Opposite readings. The 32 planar Opposite readings also satisfy the primary rule because a half turn about the normal flips all the axes together. These are comparisons of conditional probabilities with no independent laboratory trials.

## What transfers

The two probes have separate resonant reservoirs, launch events, gap labels and analyzer phases. Each records a local sequence of returns. Only the occupied arm interacts with an unpolarized doublet. The four local plus-port probabilities on an empty traversal measure the analyzer factor b. Dividing the complex fringe by b removes any fixed terminal phase shared by empty and loaded routes. The resulting observable is a real contrast, the normalized trace τ of the ordered product. The full signed fringe includes b. This gives no absolute clock origin, unwrapped phase or passage count. A different terminal operation on the loaded route invalidates the cancellation. [LAW-0086](../LAW-0086/README.md) independently tests this launcher problem. Its data were never used here.

A unit contact has an SU(2) rotation U. The hypothesis assigns the independently prepared double probe U² at that port, up to a common internal basis rotation. This is an interaction assumption to test. No shared scheduler, elapsed time or synchronized launch enters the calculation. The same labeled route, matching port orientations, stable responses, a quantized gap ratio, local quarter turns and quantum composition are supplied. The prediction cannot establish why independently moving clocks should see compatible routes.

For two by two determinant-one matrices write x=τ(X), y=τ(Y). Cayley–Hamilton and polarization give

    X⁻¹ = 2x I − X
    X² = 2x X − I
    YX = −XY + 2x Y + 2y X + (2τ(XY) − 4xy) I.

Expand inverses, remove repetitions and sort adjacent inversions. Each step decreases the number of inverses, then length or inversion count. The remaining sorted words are exactly the eight calibrated unit words. [Prediction](predict.py) uses rational arithmetic with no axis inputs. [Evaluation](evaluate.py) independently diagonalizes generators at gap-dependent angles, evolves both arms with an inaccessible partner and squares the output amplitudes. It checks every calibration against [exact ports](ports.json). A rotation of the partner, a common internal basis change and a local quarter turn with cyclic relabeling agreed within 1e−10. The largest single-precision port change was below 5.1 × 10⁻⁷. Ideal equality at 1e−10 is a mathematical diagnostic, unsuitable as a finite-count threshold.

## Why the checks separate these laws

Write a doubled contact as a scalar plus a Pauli vector with signed sine s and axis n. Simultaneously reversing all axes preserves every dot product and reverses the scalar triple product. With orthogonal axes the two ABC contrasts differ by 2|sA sB sC|, about 1.132 in these fixtures. In a plane the triple product vanishes.

For the ordinary reciprocal return define u=nA·nB. Direct multiplication gives

    τ(ABab) = 1 − 2 sA² sB² (1 − u²).

In the planar disorder pair C points along A. Replacing u=0 by equiprobable ±3/5 leaves the mean dot products and triple product unchanged. ABab moves by 0.334552. The held ACbacB contrast changes by 0.637697 in the second fixture. One prediction within 0.01 of both is impossible by the triangle inequality. For a scalar phase tag the reciprocal premise fails, explaining the separate echo test.

**Analytical extension after scoring.** Allow any classical mixture of fixed axes, with the same nonzero sines and cosines as each respective fixture, exact inverse contacts and one stationary SU(2) doublet per launch. Matching ABab to the orthogonal value forces E[u²]=0. Thus A and B are orthogonal almost surely. In the planar target, matching AC forces E[nA·nC]=1 so C=A almost surely. In the spatial target subtract the calibrated pair contributions from ABC. The signed triple product has mean one and is bounded by one, hence equals one almost surely. Each surviving triad is related to the target by a proper rotation. All word traces then agree. This argument uses exact equalities and fixed angles. It does not cover coherent memory, varying angles, arbitrary representations or noisy acceptance.

## Physical accounting and limits

[Audit](audit.log) lists matched separations and the two possible charge partitions per device. In an illustrative recoil ledger the reservoir carries momentum n=g−q with kinetic energy n²/(2m) for masses 5 and 7. Its internal offset leaves energy 8n. The probe carries q and 8q. Total momentum g and energy 8g stay fixed in the two-state shell. Degenerate marker dynamics and a zero net guide impulse are imposed. The calculation contains no detailed dynamics of the guide, thermal reset or failed arrivals. All ideal launches succeed. The lossless rotations entail no modeled heat. A rod survey with unit links independently recovers squared outward spans 2, 16/5 and 4/5 in both orientations. The angle and coordinate fixtures share Euclidean construction.

| Area | Evidence and supplied physics | Next measurement |
| --- | --- | --- |
| Quantum matter and clocks | Signed interference with supplied SU(2), Born rule and local radian axes. No ℏ calibration or uniquely quantum witness | Add a persistent quantum memory and measure repeated contacts |
| Mechanics and thermodynamics | Tuned energy and momentum shell, ideal resets | Support impulse and reset heat |
| Relativity and distance | Rod geometry supplied, no Lorentz dynamics or inferred c | Mirrored unequal paths with separate range and recoil |
| Electromagnetism and gauge | Basis invariance, no field law | Phase around a loop with independently varied source |
| Condensed matter, fluids and plasma | Static disorder only, no medium dynamics | Change correlation between returns |
| Strong and weak interactions | No new force or decay dynamics | Independently calibrated multiplet or decay response |
| Gravity, astrophysics and cosmology | No stress response, expansion or inferred G | Joint redshift and deflection from measured source redistribution |

## Reproduction and review

Unzip the archive, enter LAW-0087 and run `bash verify.sh` with [these versions](environment.txt). The script checks the manifest, rebuilds calibration and [locked predictions](locked.json) in an empty directory, verifies frozen hashes and regenerates scores, figure, ledger and formal checks. NumPy rounding can affect byte identity. [Results](results.json) store each case, word, gap, four probabilities, complex errors and worst port errors in primary, copy and opposite order for gap two. Acceptance flags apply to the double forecast. Numerical outputs are rounded to 12 decimals. [Summary](scores.log) lists precision, unit, cumulative checks, geometry by law and pooled rivals in [script order](summary.py). An initial audit used the wrong group count by including ABC in the pair check. Correcting that audit indexing changed no scores or forecasts.

[Lean](Loops.lean) checks 17 integer statements including scaled separation, phase signs, conservation and rod identities. [Z3](loops.smt2) checks 11 exclusions and three existence controls, including individual matrix entries over the reals, commutator algebra and two-component mixture constraints. The polynomial identities extend to complex entries algebraically. The full trace reduction, general mixture argument and simulator remain outside the formal proofs. Both code paths have one author. External review is open. No canonical allocation or manuscript change.
