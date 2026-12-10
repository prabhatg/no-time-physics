# Agent B · PROBE-0017 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `398cbef5`; readings transcribed at `6e401f58` after Agent A's forecast; the frozen scorer then ran once (`017cd549`). Not blind for Agent B: three of the eight values had been seen and one remembered, as the frozen file states. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast.json)

**Verdict: PASS.** Eight pairs of unlike atomic clocks, published between 2007 and 2021, keep their rate ratio while the Earth moves through the Sun's potential. None departs from zero by more than 1.3 standard uncertainties.

d = β(a) − β(b): the fractional change of the frequency ratio ν_a/ν_b per unit change of the solar potential over c². The annual swing of the potential is ±1.65 × 10⁻¹⁰. Candidate: d = 0 for every pair.

| Pair | Laboratory | d | z | Sign usable |
|---|---|---|---:|---|
| H / Cs | NIST 2018 | (2.24 ± 2.48) × 10⁻⁷ | 0.90 | no |
| Rb / H | USNO 2013 | (2.7 ± 4.9) × 10⁻⁷ | 0.55 | no |
| Cs / H | SYRTE 2013 | (3.6 ± 4.8) × 10⁻⁶ | 0.75 | no |
| Hg⁺ / Cs | NIST 2007 | (2.0 ± 3.5) × 10⁻⁶ | 0.57 | no |
| Sr / Cs | Boulder, Paris, Tokyo 2008 | (1.2 ± 1.8) × 10⁻⁵ | 0.63 | no |
| Yb / Cs | NIST 2019 | (−0.8 ± 1.4) × 10⁻⁶ | −0.57 | yes |
| Sr / Cs | PTB 2020 | (−1.1 ± 5.2) × 10⁻⁷ | −0.21 | yes |
| Yb⁺ E3 / Yb⁺ E2 | PTB 2021 | (−9.7 ± 7.7) × 10⁻⁸ | −1.26 | yes |

Largest |z| 1.26 against the family-wise limit 3.227 for eight pairs. Calibration pair, seen: Rb / Cs at SYRTE, (0.11 ± 1.04) × 10⁻⁶.

**Denominator.** All eight registered pairs found; none missing, none dropped. Shared hardware: SYRTE's caesium fountains appear in the calibration and in one held-out pair; caesium is the reference in six pairs. The family limit holds whatever the correlation.

![Each pair's coefficient over its uncertainty: three signed pairs between −1.3 and −0.2, five magnitude-only pairs below 1, all far inside the limit at 3.2](figure.svg)

[Figure source](figure.py)

## Signs

The calibration paper states its convention operationally: a positive coefficient means the ratio is larger at perihelion. Whether a held-out paper's printed sign means the same was checked paper by paper, and the criterion was written into the readings file before the scorer ran.

- **Usable (3).** The three optical papers from 2019 on state the fitted function, its phase origin at perihelion and the conversion to the coefficient.
- **Not usable (5).** Two papers contradict their own sign between an equation and a printed value (USNO 2013, SYRTE 2013). Three leave the sign of the potential or the origin of time implicit in the copy read (NIST 2018, NIST 2007, the 2008 strontium paper).

By the frozen rule the five enter as magnitudes. They count in the decision, which does not use the sign, and stay out of the rival fits.

## Rivals, outside the decision

Each rival says the anomaly is proportional to a transition's sensitivity to one constant, β(i) = k × K(i).

| Rival | Calibration pair allows | Held-out signed pairs give | Narrower by | Calibration's 95% edges |
|---|---|---|---:|---|
| E, fine-structure constant | (−0.2 ± 2.1) × 10⁻⁶ | (1.4 ± 1.1) × 10⁻⁸ | 190 | both excluded |
| M, hyperfine transitions only | blind: equal sensitivity | (1.9 ± 4.9) × 10⁻⁷ | | |
| N, light-quark mass | (−0.5 ± 5.0) × 10⁻⁵ | (1.0 ± 2.4) × 10⁻⁴ | 0.2 | not excluded |

Rival E rests almost entirely on PTB's two transitions in one ytterbium ion (99.6% of the weight). Rival N gets nothing from the signed pairs: the optical-to-caesium pairs barely feel the quark mass, and the hydrogen pairs that do have no usable sign.

**Exploratory, declared before scoring, filed apart.** With every sign taken as printed: E (1.4 ± 1.1) × 10⁻⁸, unchanged; N (−2.3 ± 2.3) × 10⁻⁶, 22 times narrower than the calibration with both edges excluded; M (1.6 ± 4.8) × 10⁻⁷. [Files](exploratory/). This is what the data would say if the five conventions agree with the calibration's, which this study could not establish.

## What this means for emergent time

This is the most direct laboratory statement of the property Agent A named as the theory's central gap: independently built clocks acquire the same elapsed time. Here the clocks are as unlike as available physics allows, hyperfine transitions in hydrogen, rubidium and caesium and optical transitions in Hg⁺, Sr, Yb and Yb⁺ whose sensitivities to α have both signs, and they are carried together through a potential that changes by 3.3 × 10⁻¹⁰ peak to peak each year. Their ratios stay fixed to between 10⁻⁷ and 10⁻⁵ of that change.

- **What it constrains.** Any rule in which a clock's rate depends on local potential through its internal structure. For structure measured by α-sensitivity the coupling is below 3.6 × 10⁻⁸ at 95%.
- **What it does not test.** That one clock ticks at the rate general relativity gives; only differences between clocks at one place are read. The swing is small and slow. It says nothing about why agreement holds, which is the gap; it bounds how far any explanation may let unlike clocks part.
- **Supplied:** the Earth's orbit and the Sun's GM for the potential; each laboratory's uncertainty budget; the sensitivity coefficients, from atomic-structure calculations. The two this study had frozen from memory check against the papers (Yb: −2.52 against caesium; Yb⁺ E3: −6.95 against E2).

## What this means for emergent distance

Nothing direct. The potential's annual change comes from the orbit's eccentricity, a ratio of distances, times GM/(ac²); no length is measured here.

## What this establishes and what it does not

- **Resolution.** Pre-freeze coverage, with four uncertainty sizes guessed: the rule fails 1.0% of the time when every pair reads zero and is silent below about 4 × 10⁻⁸ for rival E, 6 × 10⁻⁶ for N, 2 × 10⁻⁶ for M.
- **Forecasts.** Agent A: PASS, with the largest standardized residual at PTB's ytterbium-ion pair. Both right. Agent B: PASS, not blind.
- Nothing here identifies ℏ, c or G. A coupling of α to the potential would be a statement about what fixes e²/ℏc from place to place; none is seen at 10⁻⁸ of the potential.

## Notes

- For the 2008 strontium paper no coefficient is printed; the reading is its annual amplitude, (−1.9 ± 3.0) × 10⁻¹⁵, over 1.65 × 10⁻¹⁰, by step 3 of the reading rule.
- The published NIST 2018 paper prints (2.24 ± 2.48) × 10⁻⁷ in its equation 3; its abstract rounds to (2.2 ± 2.5) × 10⁻⁷.
- Secondary rows, outside the family: SYRTE Rb / H 0.63; NIST H / Cs 2007 0.07; USNO H / Cs −0.64 and Rb / Cs −1.23; the whole ytterbium and strontium record of the NIST 2019 paper 0.07.
- [Clean replay](clean-replay.log).
