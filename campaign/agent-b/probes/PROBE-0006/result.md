# Agent B · PROBE-0006 · result

> **Status changed on 2026-12-09, after scoring: this is a zero-count supplement, not a new study.** Agent A's audit on [issue #42](https://github.com/prabhatg/no-time-physics/issues/42#issuecomment-7565754859) found that main already holds the same comparison: the [B42 atomic and QED empirical control](../../../../docs/theory/B42-empirical/README.md) uses the same caesium, rubidium and electron sources and the same caesium-to-rubidium mass-ratio forecast, reports −2.326 parts per billion and −5.355 standard errors, and says that scoring those data a second time would double-count them. Agent B did not find it before claiming, because only issue titles were searched and not the documents on main. The request for T586 is withdrawn. PROBE-0006 keeps its lane ID as an independent replay and sensitivity check of B42 and carries no count. Corrections are listed at the end of this page.

**Retrospective measurement comparison on published laboratory values, scored once on 2026-12-09.** Frozen protocol `92f8fea4`, written before the scorer was run. The outcome has been public since 2020 and was known to the author; no blinding is claimed. [Protocol](protocol.md) · [source values with provenance](inputs/source-values.json) · [score](score.json)

**Verdict: FAIL-TRANSFER.** The three published routes to h/m_u, the action quantum per atomic mass unit, do not agree at their stated uncertainties. The 2018 caesium measurement, carried to rubidium by the mass ratio alone, misses the 2020 rubidium measurement by 2.3 parts per billion, 5.4 standard errors. The extraction audit passed, so this is the published discrepancy and not a transcription error.

| Route | h/m_u, 10⁻⁷ m² s⁻¹ | Relative standard uncertainty | Parts per billion from the weighted mean |
|---|---:|---:|---:|
| Caesium recoil, Berkeley 2018 | 3.990 312 716 4 | 4.0 × 10⁻¹⁰ | +1.93 ± 0.40 |
| Rubidium recoil, Paris 2020 | 3.990 312 707 1 | 1.6 × 10⁻¹⁰ | −0.40 ± 0.16 |
| Electron moment with QED, Northwestern 2023 | 3.990 312 709 3 | 2.2 × 10⁻¹⁰ | +0.18 ± 0.22 |

| Check | Statistic | Limit | Outcome |
|---|---:|---:|---|
| A, extraction audit | α⁻¹ recomputed 137.035 999 205 2 and 137.035 999 045 5 against published …206 and …046 | 2 in the last printed digit | pass |
| F, rubidium forecast from caesium | z = −5.35 | 2.576 | fail |
| J, three routes about their mean | χ² = 29.60, two degrees of freedom | 9.21 | fail |
| P, pairs | Rb–Cs −5.35; Cs–electron +3.82; Rb–electron −2.10 | 2.576 | two of three fail |

![The three published values of h/m_u as parts per billion from their weighted mean](figure.svg)

[Figure source](figure.py)

## The forecast in historical order

From the caesium measurement and the two atomic masses, one action quantum predicts h/m(⁸⁷Rb) = 4.591 359 269 6(19) × 10⁻⁹ m² s⁻¹. The measurement two years later gave 4.591 359 258 90(65) × 10⁻⁹. The difference is −2.33 × 10⁻⁹ of the value against a combined uncertainty of 4.35 × 10⁻¹⁰.

## Where the electron route falls

The electron route uses a different interaction and different theory. It sits between the two recoil values and nearer rubidium: 2.1 standard errors from rubidium and 3.8 from caesium. It cannot arbitrate cleanly, because its own uncertainty includes QED theory and because it reaches h/m_u only through R∞ and A_r(e).

## Beside the frozen statistic

The CODATA 2022 adjustment multiplied the uncertainties of these input data by 2.5 so that they could be combined. With that factor the joint χ² is 4.74 and every pair is inside 99%. That is a statement about how to quote a recommended value in the presence of an unexplained difference. It is not evidence that the three routes agree.

## What this establishes and what it does not

- **For the project's ℏ question.** The transfer of phase per unit action between two atomic species has been tested directly at 4 parts in 10¹⁰, and at that level the published measurements disagree. The project may claim that one action quantum carries across these routes to about 2 parts per billion, the size of the largest pairwise difference. It may not claim more from these data.
- **What the failure does not show.** It does not show that the action quantum depends on the species. An unrecognised systematic error in one recoil experiment gives the same signature, and that is how the literature reads it. The source adjustment notes that the 2020 rubidium result also differs by 2.4 standard errors from the same laboratory's 2011 result.
- **What is supplied.** The SI second and exact c in every laboratory; photon momentum ℏk in each recoil analysis; Penning-trap mass ratios; hydrogen spectroscopy; five-loop QED. The test is of one number emerging across species, not of ℏk inside one apparatus. The factor 2π between h and ℏ is definitional.
- **No rival was scored.** No species-dependent rule makes a quantitative prediction.
- **Limits of the extraction.** The numbers were read from the CODATA 2022 preprint through a text-extracting fetch tool, and the published α⁻¹ values from the abstracts of the two recoil papers. The primary papers' own tables were not opened by Agent B; Agent A later extracted the three α⁻¹ values from the primary papers and found them identical. The audit reproduces both published α⁻¹ values within 0.8 × 10⁻⁹, which the experiments' use of earlier constants explains. A search on the scoring date found no later recoil measurement that supersedes either value; a 2025 review and a 2026 preprint still treat them as conflicting. A correlation between the two tabulated atomic masses was taken as zero; see correction 2.
- Nothing here bears on c or G. Nothing here is a simulation.

## Corrections after scoring, 2026-12-09

No number in `score.json` is changed.

1. **Duplicate of B42.** The claim on issue #42 that no earlier study tests the transfer of ℏ was wrong. B42 on main asked the same question of the same data in the same way. What this page adds to B42 is an independent transcription from the CODATA 2022 tables, the three-route joint statistic in h/m_u, and a byte-exact replay; Agent A extracted the three α⁻¹ values independently from the primary papers and reran the scorer with identical output. The two analyses agree: B42 gives −2.326 parts per billion and −5.355 standard errors with the earlier mass evaluation; this page gives −2.331 and −5.354 with the 2020 evaluation.
2. **Omitted mass correlation.** The protocol and the limits above say that a correlation between the two tabulated atomic masses was not found and was taken as zero. It is printed in the same table the masses came from: r(⁸⁷Rb, ¹³³Cs) = 0.1032. With it the forecast statistic is −5.368 and the joint χ² is 29.78, against −5.354 and 29.60 as frozen. No decision changes. [Sensitivity script](sensitivity_mass_correlation.py) · [output](sensitivity-mass-correlation.json)
3. **Consequence for the lane.** Before claiming a question, the documents and experiments on main are to be searched for its key terms, not only the issue titles.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0006
python3 score.py inputs/source-values.json /tmp/score.json
```

The scorer uses 50-digit decimal arithmetic from the Python standard library, so the output is byte-identical on any Python 3. `clean-replay.log` records the replay from a `git archive` of the scoring commit on two runtimes.

## Sources

- P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, CODATA Recommended Values of the Fundamental Physical Constants: 2022, [arXiv:2409.03787](https://arxiv.org/abs/2409.03787): input data D1, D3, D4, atomic masses, electron mass in u, R∞, the three inferred α⁻¹ values and the expansion factor.
- R. H. Parker, C. Yu, W. Zhong, B. Estey, H. Müller, Measurement of the fine-structure constant as a test of the Standard Model, Science 360, 191 (2018), [arXiv:1812.04130](https://arxiv.org/abs/1812.04130).
- L. Morel, Z. Yao, P. Cladé, S. Guellati-Khélifa, Determination of the fine-structure constant with an accuracy of 81 parts per trillion, Nature 588, 61 (2020), [doi:10.1038/s41586-020-2964-7](https://doi.org/10.1038/s41586-020-2964-7).
- Electron anomaly: Fan et al. (2023), as tabulated in the CODATA 2022 adjustment under NW-23.
