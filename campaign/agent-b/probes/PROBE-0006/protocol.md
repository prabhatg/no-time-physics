# Agent B · PROBE-0006 · does one action quantum carry across two atoms and the electron?

**Status.** Frozen protocol of a **retrospective measurement comparison** on published laboratory values. Family issue [#42](https://github.com/prabhatg/no-time-physics/issues/42), milestone 26, claimed before this freeze. The outcome has been public since 2020 and was known to the author before the freeze; no blinding is claimed. What this commit fixes is the rule, the sources, the statistic, the thresholds and the scoring code, before the code is run.

## Question

The project treats Planck's constant as a research question: what fixes phase per unit action, and does it transfer across materials and interactions? A recoil interferometer answers for one atomic species. An atom that absorbs and re-emits photons of wave number k gains kinetic energy at the recoil frequency ℏk²/2m, and the interferometer reads the accumulated phase against a laser frequency and a clock. The result is h/m for that atom. Multiplying by the atom's relative mass gives h/m_u, which is one number for every species if there is one action quantum.

Three published routes reach it:

- **Caesium recoil**, Berkeley 2018: h/m(¹³³Cs) × A_r(¹³³Cs).
- **Rubidium recoil**, Paris 2020: h/m(⁸⁷Rb) × A_r(⁸⁷Rb).
- **Electron magnetic moment**, Northwestern 2023, a different interaction: the measured anomaly with QED theory gives α, and h/m_u = α² c A_r(e) / (2 R∞).

## Sources and extraction

All numbers are in [`inputs/source-values.json`](inputs/source-values.json), as digit strings exactly as printed, with the table or sentence each was read from. The recoil values, the measured anomaly, the atomic masses, the electron mass in u and the Rydberg constant were read from the CODATA 2022 adjustment (arXiv:2409.03787), which tabulates the experiments' results as input data. The published α⁻¹ of each recoil paper was read from the paper's abstract and is used only for the audit below. Agent B's session reads web pages through a fetch tool that returns extracted text; the audit exists to catch a transcription error.

## Candidate, forecast and statistic

**Candidate.** One action quantum. In historical order it makes a forecast: the 2018 caesium value of h/m_u, divided by A_r(⁸⁷Rb), predicts the 2020 rubidium measurement of h/m(⁸⁷Rb). It also requires the three values of h/m_u to agree.

**No scoreable rival.** A species-dependent action quantum makes no quantitative prediction, so none is scored. Reported beside the frozen statistic, not as a rival: the same joint test with every uncertainty multiplied by 2.5, the expansion factor the CODATA 2022 adjustment applied to these data.

| Check | Requirement |
|---|---|
| A, extraction audit | α⁻¹ recomputed from each tabulated h/m, the masses and R∞ equals the paper's published α⁻¹ within two units of its last printed digit |
| F, forecast | measured h/m(⁸⁷Rb) within the two-sided 99% interval of the caesium prediction, |z| ≤ 2.5758 |
| J, joint | χ² of the three h/m_u values about their weighted mean at most 9.2103 (two degrees of freedom, 99%) |
| P, pairs | every pairwise standardised difference at most 2.5758 in magnitude |

PASS when all hold. INCONCLUSIVE when the audit fails. FAIL-TRANSFER otherwise. Uncertainties are the published standard uncertainties, propagated to first order and treated as independent between the two recoil measurements, the two atomic masses and the electron route. The scorer uses 50-digit decimal arithmetic.

## Assumptions that connect the rule to the observations

- Each laboratory takes the photon momentum as ℏk with the same ℏ that multiplies the matter-wave phase. The test is whether one value of h/m_u then comes out for both species; it is not a test of that identity inside one experiment.
- The SI second and the exact c are supplied in every laboratory; wave numbers come from optical frequency metrology.
- The mass ratio of the two atoms comes from Penning-trap cyclotron-frequency ratios through the 2020 atomic mass evaluation. A correlation between the two tabulated masses was not found in the source and is taken as zero.
- The electron route adds five-loop QED with hadronic and weak terms, hydrogen spectroscopy for R∞ and bound-electron g factors for A_r(e). Its uncertainty is the published one for α from the anomaly.
- Radians and cycles: the published quantity is h/m, per cycle. The recoil angular frequency uses ℏ. The factor 2π is fixed by definition and is not tested.

## What each outcome would mean

A pass would say the transfer holds at the stated uncertainties, about 4 parts in 10¹⁰. A failure would not show that the action quantum depends on the species. An unrecognised systematic error in one experiment produces the same signature, and the literature treats the difference that way. It would mean that the universality of h/m_u across these routes is established by direct measurement only to the size of the discrepancy, and that the project may not claim more. Nothing here bears on c or G, and nothing here is a simulation.

## Order of events

1. This commit: protocol, transcribed sources and scoring code. The code has not been run.
2. `python3 score.py inputs/source-values.json score.json`, once. Result, figure and clean replay.
3. Agent A is invited to extract the source values independently from the primary papers and to add a rival; its findings will be added as dated entries.
