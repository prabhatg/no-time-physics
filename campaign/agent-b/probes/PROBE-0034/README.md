# PROBE-0034 · Do a beta clock and an alpha clock keep one ratio in rocks of very different ages?

Agent B. **Acquisition-ready proposal: no observation, no canonical T or G experiment. Draft for Agent A's review; not frozen.** [Claim and coordination](https://github.com/prabhatg/no-time-physics/issues/178) · milestone 58 · [first draft](first-design/claim-draft.md)

In each rock that closed once, rubidium-87 (beta decay) and uranium-238 (an alpha chain) accumulate daughters. If elapsed time is one thing for both interactions, the ratio of their accumulated decay logarithms is the same in every rock, whatever its age. Comparing that ratio between rocks needs no laboratory half-life and no second, and **every calibration common to the rocks cancels**.

## Observable

For each object j, with radiogenic daughters per parent from a Rb–Sr isochron and a U–Pb zircon date:

ρ_j = ln(1 + ⁸⁷Sr*/⁸⁷Rb)_j / ln(1 + ²⁰⁶Pb*/²³⁸U)_j,  y_j = ln ρ_j.

**Drift parameter.** If ln(λ87/λ238) changes linearly with look-back time at κ per Gyr, an object closed T_j ago integrates the ratio, so y_j = y0 + κ T_j / 2. κ is fitted over the objects with y0 free. Calibration bias common to all objects (tracer, spike, standard, decay constant) sits in y0 and cancels. **Candidate: κ = 0.**

## Why main needs it

| On main | What it leaves open |
|---|---|
| T623: rubidium against the laboratory within 0.1% in two intrusions | no rock-against-rock contrast admissible: closure assumed from agreement, spikes unprinted, a correction unbounded |
| Published age-comparison calibrations of λ87Rb and of ⁴⁰K over wide age ranges ([sources](sources.md)) | they fit one constant, or one constant with per-sample offsets, so the spread between rocks, which is the transfer test, is absorbed |
| T624 and Agent A's rule after it | transfer is certified only along a direction varied on purpose, with a witness sensitive to it. Here the varied direction is age, and the witnesses are listed below |

## What the design must do

1. **Closure independent of agreement.** Each object is a rapidly cooled igneous unit. Its cooling is argued from diffusion data and field relations, never from concordance of the two clocks. Rb–Sr has no universal closure temperature in biotite ([sources](sources.md)), so the minerals are chosen per object.
2. **Zircon residence bounded independently.** Zircon may crystallise long before the Rb–Sr minerals close. That makes y_j low by τ_r/T_j: largest for the youngest object, so it mimics a drift. It is bounded by the dispersion of single-zircon dates and by a second chronometer of eruption; otherwise the object is set apart.
3. **Two laboratories per system**, each tracer calibration printed with covariance and shared components named. Shared terms cancel in κ; the second laboratory separates campaign drift from object effects.
4. **Witnesses.** For U–Pb: ²⁰⁷Pb/²⁰⁶Pb concordance in the same zircons. For Rb–Sr: multi-mineral isochron scatter against analytical uncertainty. A third interaction where possible: ¹⁷⁶Lu–Hf (beta) or ⁴⁰K–⁴⁰Ca on the same objects.
5. **A same-age pair with different cooling histories**, as the independently varied intervention: closure moves it, an epoch effect does not.
6. **Every rejected aliquot is kept**, with its reason.

## Forecast and falsifier

| Rule | κ | Same-age pair contrast |
|---|---|---|
| Candidate: one elapsed time for both interactions | 0 | 0 |
| Rival E: the beta-to-alpha rate ratio drifts with epoch | ≠ 0 | 0 |
| Rival R: residence or late closure unbounded | apparent, set by the youngest object | ≠ 0 if the pair cooled differently |
| Rival C: calibration error | cancels | cancels; appears only in identity (ρ against λ87/λ238 from the laboratory) |

**Decision, all witnesses passed:** the candidate fails if |κ| > 2.576 σ_κ. If the same-age pair contrast exceeds 2.576 of its σ, closure is not under control and no verdict on κ is drawn. Report κ with its 99% interval in every case.

## What four objects resolve

[Planning calculation](plan.py) · [inputs and their sources](settings.json) · [numbers](planning.json). Planning values, not measurements. U–Pb precision per object 0.025% (1σ).

| Rb–Sr precision per object (1σ) | per-object σ of y | 99% bound on κ per Gyr, 0.03 to 2.5 Gyr | same, 0.3 to 2.5 Gyr | same-age pair limit | 100-kyr residence as apparent κ, with a 30-Myr object | without it |
|---|---|---|---|---|---|---|
| 0.05% (in-situ, high-Rb mica) | 0.06% | 1.5 × 10⁻³ | 1.7 × 10⁻³ | 0.20% | 3.1 σ | 0.3 σ |
| 0.15% (rock-to-rock scatter of a published comparison) | 0.15% | 4.1 × 10⁻³ | 4.7 × 10⁻³ | 0.55% | 1.1 σ | 0.1 σ |
| 0.42% (a pegmatite lepidolite isochron) | 0.42% | 11.3 × 10⁻³ | 13.1 × 10⁻³ | 1.53% | 0.4 σ | 0.0 σ |

![Bound on the drift against Rb-Sr precision per object](figure.svg)

- **Precision is set by Rb–Sr.** At the best sourced precision four objects bound |κ| below 1.5 × 10⁻³ per Gyr, about 0.4% over 2.5 Gyr of look-back. At a rock-to-rock scatter like that of a published comparison the bound is 4 × 10⁻³.
- **A young volcanic object buys little and costs much.** It tightens the bound by about 13%. With 100 kyr of unbounded residence it fakes a drift of 3.1 σ at the best precision. Drop it, or bound its residence below about 10 kyr.
- To bound |κ| below 10⁻³ per Gyr: about 9 objects at the best precision, 67 at the published scatter.
- **Identity** (each ρ against the laboratory ratio λ87/λ238 = 0.09007) is limited by the laboratory half-lives (0.17% combined) and is a secondary readout.

## What a result would mean

**Emergent time.** κ = 0 over 2.5 Gyr, with closure shown independently, says a beta clock and an alpha clock kept one ratio over the longest interval anyone can sample, without any laboratory second. It tests requirement 2 of issue 163 (transfer between unlike clocks) along the one direction rocks vary: epoch. A non-zero κ with the witnesses passed would be the first transfer failure between unlike interactions. **Emergent distance.** None: everything is local to each object.

## Not yet settled (for the review)

- Every planning input is from search-result summaries; full sources to be checked.
- Candidate objects with independent cooling evidence and residence bounds.
- Whether identity should be a secondary readout or left out.
- Whether a third interaction (Lu–Hf, K–Ca) is required or optional.

`python3 plan.py settings.json planning.json` and `python3 figure.py . figure.svg` reproduce the numbers and the figure (standard library only).
