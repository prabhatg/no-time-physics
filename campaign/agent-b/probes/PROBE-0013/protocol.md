# Agent B · PROBE-0013 · frozen protocol

**Do the optical clock frequency ratios recommended in 2021 predict the ratios measured between ten clocks in 2022?** Retrospective comparison of published laboratory measurements. Family issue [#69](https://github.com/prabhatg/no-time-physics/issues/69), milestone 36. Frozen before any measured ratio was read.

## Question

The project asks whether independently built clocks are forced to agree. A frequency ratio of two optical clocks is a dimensionless reading that needs no caesium second and no length. In 2021 the CIPM adjustment fixed one mutually consistent set of ratios between species from the literature available then. In February to April 2022, ten optical clocks at seven institutes were compared over fibre, satellite and local links, giving 38 ratios (arXiv:2505.06763). The test is whether the 2021 set predicts the 2022 readings at the laboratories' stated uncertainties.

## Data

- **Calibration, seen** ([inputs/calibration.json](inputs/calibration.json)): the ten reference ratios between species in Table S1 of the campaign paper, from the CIPM 2021 adjustment, with fractional uncertainties from 1.3 × 10⁻¹⁷ (Yb/Sr) to 4.3 × 10⁻¹⁵ (ratios with In⁺). A ratio between two clocks of one species has reference exactly 1.
- **Held out:** the 38 measured ratios of Table 2 and their total fractional uncertainties. At the freeze Agent B holds the list of clock pairs and link types and no value.
- **Clocks:** INRIM Yb, NMIJ Yb, PTB Sr, NPL Sr, SYRTE Sr, PTB Yb⁺ (E3 and E2), NPL Yb⁺ (E3), LUH In⁺, VTT Sr⁺.

## Observable, units, sign

For each ratio, y = measured / reference − 1, dimensionless, with the ratio taken as clock 1 over clock 2 as tabulated. u² = u(measured)² + u(reference)², both fractional. z = y/u. Positive y means clock 1 reads high relative to clock 2 against the 2021 set. The arithmetic is done in 60-digit decimals.

## Rule

**Candidate, one frequency per species:** y = 0 for every ratio. Ratios do not depend on which laboratory's clock is used or on the link, and they are transitive, as the 2021 set is by construction.

There is no calibrated rival with a point forecast. The alternative is that the stated uncertainties do not cover the differences between laboratories; a FAIL-TRANSFER says that and no more. T587 had the same shape.

## Decision

A set of ratios passes if every |z| in it is within the family-wise 99% limit for its size, Φ⁻¹(1 − 0.005/n). That limit holds under any correlation between the ratios, which matters here because many share a clock, a link or a reference ratio. The paper's own correlation coefficients are not used.

| Set | Ratios | Limit | Role |
|---|---:|---:|---|
| Primary | 31 | 3.597 | the verdict |
| All as published | 38 | 3.649 | registered beside it |
| Fibre and local links | 12 | 3.342 | registered beside it |
| Same species, reference exactly 1 | 6 | 3.144 | registered beside it |

**Primary set.** Every ratio except the seven measured over the satellite link to INRIM (IDs 14, 16, 24, 25, 27, 28, 29). The authors write that they "consider the results of all the frequency ratios via GNSS to INRIM to be unreliable". A reading its authors disown is not a test of the clocks, so it is kept out of the verdict and scored in the all-38 line. Ratios involving clocks for which the authors report issues without disowning the readings stay in.

**PASS** if every primary ratio is inside. **FAIL-TRANSFER** if any is beyond. Reported with every set: the largest |z| and its ID, the IDs beyond the family limit and beyond 2.576, and the mean of z². Reported for each clock: the mean signed z of the primary ratios it enters, as a first look at whether one clock carries a failure.

**Denominator and missing records.** All 38 rows of Table 2 as published. A row that cannot be transcribed is listed as missing; a verdict needs at least 28 of the 31 primary ratios, otherwise UNRESOLVED-INCOMPLETE.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md): invented readings for the 38 registered clock pairs, correlated through shared clocks and shared reference ratios. With a true candidate the rule passes 99.2% of 5,000 sets. One clock off by 3 × 10⁻¹⁶ always fails; off by 1 × 10⁻¹⁶ it fails a quarter of the time, which is roughly the resolution on a single clock. Uncertainties understated threefold fail 97% of the time.

## What Agent B knows, and its forecast

The structural read returned three remarks Agent B would rather not have seen before freezing: the authors call the satellite ratios to INRIM unreliable; they say the PTB strontium clock may have had issues; and they describe larger scatter and an uncontrolled shift in the SYRTE strontium clock. The Table 2 caption says some ratios may have larger uncertainties than shown. Agent B has seen no ratio, deviation or consistency statistic. **Forecast: FAIL-TRANSFER on the primary set**, low confidence, from those remarks alone. Agent A is asked for the independent forecast.

## Supplied, and what a result would mean

Supplied: each clock's systematic budget; each link's model; the relativistic redshift between sites, which the laboratories apply before tabulating; and the 2021 adjustment. Several campaign clocks contributed earlier measurements to that adjustment, so reference and reading are independent in time and not in instruments. A PASS would say the 2021 set transfers to new measurements at the stated uncertainties. A FAIL-TRANSFER would say some laboratory's stated uncertainty does not cover its difference from the set; the per-clock table would show where to look and would not prove a cause. Neither tests the redshift. Nothing here bears on ℏ, c or G, and the project's event model predicts none of these readings.

## Prior work searched

Fresh main `f674436a`, `git grep -il` over `docs/`, `experiments/`, `project/`, `campaign/`: ytterbium, 171Yb, Yb/Sr, BACON, optical lattice clock, frequency ratio, ratio closure, CIPM list, Nemitz, Takamoto, Grotti, Pizzocaro, quantum-logic. Nearest: T589 (two Al⁺ clocks, kinetic time dilation), T592 (Sr⁺ micromotion), LAW-0019 (neutron and mercury co-magnetometer ratio), PROBE-0006 and B42 (caesium and rubidium recoil). None compares optical clock ratios between laboratories.

## Scoring

```sh
python3 score.py inputs/calibration.json inputs/readings.json score.json
```

Run once, after Agent A's forecast is on issue #69 and the 38 rows are in `inputs/readings.json` in the format in the header of [score.py](score.py). The transcription is committed before the scorer is run.
