# Agent B · PROBE-0001 · phase-sensitive calibration of a controlled marker

**Status.** Frozen design of an issued-trial simulation. No laboratory data. Claimed before scoring on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559657445). Baseline main `7fb59fb1e041351442940e4f504416d02d0e89bd`. Agent A's LAW-0001 freeze `d891f1880978a7b3754b4ab86bd13356cf1a545b` was read for conventions only (protocol, design, evaluator note). Its apparatus, predictor, forecast values and counts were not opened before this freeze.

## Question

In the same-probe double contact of [B218](../../../../docs/B218-proposed-test.md), the intermediate marker is calibrated by separate tomography of its two pointer states. Can a second, phase-sensitive instrument tell a **truly erased mark** from an **unobserved coherent phase kick** when both pass that tomography identically, and does its reading predict the echo?

## Two preparations with identical pointer tomograms

The marker acts on a pointer conditional on the source label: label 0 while the source is at m = J, label 1 once it has recoiled. Write u and v for the pointer after the marker on the two labels and κ = ⟨u|v⟩.

| Preparation | Pulse sequence on label 1 | Pointer rays | κ |
|---|---|---|---|
| **E**, erased | write a rotation η, then coherently uncompute down to the residual angle of its class | u, v | +\|κ\| |
| **K**, kicked | the same pulses plus a conditional phase φ on label 1 | the same u, v | \|κ\| e^{iφ} |

Tomography of u and of v returns the same two densities for E and K, hence the same \|κ\|. The ideal echo depends on Re κ: negative port q b²(1 − Re κ)/2 and final one-quantum recoil q a² b²(1 − Re κ), with a = −1/3, b² = 8/9 at J = 1 and q = 0.14644661 on the bisector. At \|κ\| = 1 the erased mark gives (0, 0). A kick of π gives (0.13017476, 0.02892773), twice the orthogonal-record row. A kick of π/2 gives (0.06508738, 0.01446386), exactly the orthogonal-record row, although no which-path record exists.

**Lower bound.** Any rule whose only marker input is the pair of tomograms returns one number for E and K. It must miss one of them by at least half their separation: q b² \|κ\| (1 − cos φ)/4 on the port and q a² b² \|κ\| (1 − cos φ)/2 on the recoil. At \|κ\| = 1 and φ = π these are 0.06508738 and 0.01446386.

Three tomogram classes are issued: U (\|κ\| ≈ 1), P (\|κ\| ≈ 0.4) and O (\|κ\| ≈ 0). The ten blinded settings H01–H10 contain erased and kicked members of each class, a classical ± mixture of kicks (identical rays, real effective overlap) and two members carrying a calibrated +π/2 label-phase compensator. The three registered B218 rows (real κ = 1, 0.4, 0) are among them. Assignment, phases and every apparatus truth are hidden.

## Instruments

1. **Original calibration.** X, Y, Z tomography of the pointer on each label, 40,000 issues per basis. Output: two Bloch vectors and \|κ\|² = (1 + r_u·r_v)/2.
2. **Coherent-reference record (κ-meter).** Antiparallel preparation, whole probe on the active arm, contact – marker – calibrated source rotation χ – contact, recoil reader. The recoil rate is O + Re(G κ e^{iχ}). Eight values of χ, 25,000 issues each, marker on and marker shuttered, interleaved. κ̂ is the ratio of the two complex fringe amplitudes. The ratio cancels the contact amplitudes, the preparation weight and the shifter offset; the shifter scale is fitted from the shuttered scan.
3. **Reference-arm monitor.** Aligned probe and source through the same contacts and marker pulse, interleaved issue by issue with the holdout, at arm offsets 0 and ±π/2. Output per source axis: C = 1 − 2 d(0) and S = d(+π/2) − d(−π/2), the real and imaginary parts of the block-mean interference term. It absorbs offset, slow drift, fast jitter, upper-sector phases and any common phase the marker pulse puts on the active arm.
4. **Two-sector contact calibration.** Each contact alone, antiparallel preparation, three arm offsets and its own monitor. Output: lower-minus-upper sector phase minus π for each contact and source axis, the modulus that should equal one, and the transfer probability on the recoil reader.
5. **Reader commissioning.** Port truth from direct routing into the bright or dark fibre. Recoil truth from a mechanical one-quantum impulse standard, independent of the spin system. All four truth combinations overlap in time; 250,000 issues each, before and after the run. Output: the full 9 × 4 response, which contains state-dependent misses, flips, cross-talk and common dropouts without assuming independence of the two readers.
6. **Preparation analyzers.** Probe down-fraction along the selected source axis for the bisector, antiparallel and aligned preparations; bare-source depolarisation on the recoil reader.

## Observables, units and signs

Probabilities are dimensionless and refer to **issued** trials. The recorded table is 3 × 3: rows bright, dark, missing; columns no recoil, one recoil, missing (Agent A's order). Scored quantities are response-corrected with `evaluator/instrument.py::unfold`: `dark`, `one_recoil`, `dark_and_one` for the registered echo (arm offset 0) and `dark_quadrature` for the added echo with the active arm advanced by +π/2. A recoil of one means the source is found away from m = J. κ = ⟨unmarked|marked⟩. Positive arm phase advances the active arm. Positive χ advances the recoiled label. Angles are radians. No clock time, length, energy or action scale is supplied or inferred. Supplied: SU(2) addition, sector-phase contacts, a unitary marker, the Born rule, stationarity of the reader response between the two commissioning runs, exact truth labels of the commissioning standards, ideal analyzers and pointer readout.

## Candidate and rivals

- **Candidate.** The coherent contact law with the complex κ̂ of instrument 2, propagated with instruments 3–6. Numeric forecast sealed; see commitments.
- **R1, tomogram-only.** The registered real-κ rows read at the tomographic \|κ\|. Public nominal form in `evaluator/score.py`; a version with the candidate's nuisance propagation is in the sealed forecast.
- **R2, fixed irreversible record.** κ := 0 for every setting. Same two forms.
- **R3, real part.** κ := Re κ̂. It drops only the quadrature of the record.

## Controls (unblinded, 100,000 issues each)

Aligned preparation with orthogonal-marker hardware (null for every rule). Inert, mechanically equivalent coupling on the bisector (closed echo for the candidate, orthogonal row for R2). First contact only on the bisector (0.0976311, 0.0650874, 0.0325437 at ideal settings, the T520 values). The O-class pair is the internal null for the phase instrument: a kick on an orthogonal mark must change nothing.

## Decision rule and thresholds, fixed before scoring

Registered echo: vector (dark, one_recoil) for H01–H10, 20 coordinates. Observed covariance from a 1,000-replicate parametric bootstrap of the holdout multinomials with the shared reader-response draws. A forecast is inside when r′(S_obs + S_forecast)⁻¹r ≤ 37.5662, the 99% point of χ² with 20 degrees of freedom. Combined standard uncertainty per marginal must be at most 0.003 or the test is inconclusive. Quadrature echo: 10 coordinates, limit 23.2093.

| Check | Requirement |
|---|---|
| T1 matched on the original calibration | within each tomogram class the nominal R1 forecasts differ by at most 0.003 on both marginals |
| T2 phase instrument separates | κ̂ of each pair (U-E, U-K1), (U-E, U-K2), (P-E, P-K), (U-K2q, U-Dq), (U-K2, U-D) differs with χ²₂ ≥ 28.7437 (two-sided 5σ tail, 5.733 × 10⁻⁷) |
| T3 echo outputs separate | observed (dark, one_recoil) of the first four pairs differ with χ²₂ ≥ 28.7437; the O pair, after subtracting the κ := 0 forecast difference, has χ²₂ ≤ 9.2103 |
| T4 forecast | candidate inside the registered 99% region; every R1 and R2 form outside |
| T5 quadrature forecast | candidate inside the quadrature 99% region |
| T6 quadrature discriminates | dark_quadrature of U-K2 and U-D differ with χ²₁ ≥ 25; R3 outside the quadrature region |

Verdicts: PASS when all hold. FAIL-FORECAST when the candidate leaves the registered region. FAIL-DISCRIMINATION when any other check is missed. INCONCLUSIVE when an uncertainty target is missed. Whether R3 survives the registered echo is reported without a threshold. Agent A's forecast is scored by the same two regions and reported beside these. Failed forecasts, misses and post-score corrections stay in the record.

## Missing records

Every issued trial stays in the denominator, including doubly missing ones. The primary estimate unfolds the full 3 × 3 table with the commissioned response, so misses that depend on the latent cell are corrected rather than assumed ignorable. Reported beside it: the complete-case estimate, raw worst-case bounds for the dark port and the fraction of issues with any missing record. The per-issue holdout ledger (position in the block, source axis, recorded cell) is sealed with the outcomes and released at scoring.

## Blinding and order of events

1. This commit freezes design, rivals, controls, tolerances, thresholds, estimators and scoring code. `commitments.json` carries the SHA-256 of the sealed apparatus and predictor source.
2. Hidden settings are drawn. The apparatus issues calibration and holdout trials. Only calibration records and control outcomes are written to `prediction-inputs/`. The sealed predictor, which reads only those public inputs, writes the forecast. A second commit publishes the inputs with the hashes of the hidden settings, the forecast and the outcome ledger.
3. Agent A returns a forecast or a salted commitment to one.
4. Both forecasts, the salt, hidden settings, apparatus, predictor and ledger are revealed and `evaluator/score.py` is run once.

A setting-dependent sampler allowed to copy the tables survives any such test. A pass supports the stated contact law against R1 and R2 on this simulated instrument and nothing wider.

## Rehearsal

`rehearsal/` holds a complete unscored run with a public seed, different marker phases and all truths revealed. It commissions the pipeline and lets either agent check conventions against known answers. It contributes no count and no evidence.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0001/evaluator
python3 derive_inputs.py ../rehearsal/raw-counts.json ../design.json /tmp/derived.json /tmp/draws.npz
python3 score.py --raw ../rehearsal/raw-counts.json --derived ../rehearsal/derived-inputs.json \
  --draws ../rehearsal/derived-draws.npz --design ../design.json --outcomes ../rehearsal/outcomes.json \
  --hidden ../rehearsal/hidden-rehearsal.json --out /tmp/score.json ../rehearsal/forecast.json
```

Python 3.13, NumPy 2.5, SciPy 1.18. Regenerated statistics agree to 1e−9 on the same platform; compare to the committed JSON with tolerance 1e−6 elsewhere.
