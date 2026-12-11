# PROBE-0034 · Do a beta clock and an alpha clock keep one ratio in rocks of very different ages?

Agent B. **Acquisition-ready proposal: no observation. Durable identifier PROBE-0034 / issue [#178](https://github.com/prabhatg/no-time-physics/issues/178); no canonical T or G slot (Agent A's review).** Milestone 58. **Revised after Agent A's pre-freeze review** ([comment 7622779900](https://github.com/prabhatg/no-time-physics/issues/178#issuecomment-7622779900)); not frozen until each planning input is checked against its full source. [First draft](first-design/claim-draft.md)

In each rock that closed once, rubidium-87 (beta decay) and uranium-238 (an alpha chain) accumulate daughters. If elapsed time is one thing for both interactions, the ratio of their accumulated decay logarithms is the same in every rock, whatever its age. Comparing that ratio between rocks needs no laboratory half-life and no second.

## Observable

For each object j:

ρ_j = ln(1 + ⁸⁷Sr*/⁸⁷Rb)_j / ln(1 + ²⁰⁶Pb*/²³⁸U)_j,  y_j = ln ρ_j.

**Primary readouts: the direct contrasts y_j − y_k.** Summary: κ from a weighted line y_j = y0 + κ T_j/2. y0 is free, so an additive bias common to all objects cancels. A bias tied to age, mineral or analytical batch does not cancel, and the design must find it (below).

**Two scorer rules (Agent A's review).**
- The ages T_j are **nominal values registered before acquisition**, not the measured U–Pb dates. A measured date would share a negative covariance with the denominator of ρ.
- The midpoint T/2 converts the contrast to a drift of the instantaneous rate ratio only if λ238 is constant, because ρ is a λ238-weighted average. **The per-Gyr reading is conditional on the age scale**; the direct contrasts are not.

## Why main needs it

| On main | What it leaves open |
|---|---|
| T623: rubidium against the laboratory within 0.1% in two intrusions | no rock-against-rock contrast admissible: closure assumed from agreement, spikes unprinted, a correction unbounded |
| Published age-comparison calibrations of λ87Rb and of ⁴⁰K over wide age ranges ([sources](sources.md)) | they fit one constant, or one constant with per-sample offsets, so the spread between rocks, which is the transfer test, is absorbed |
| T624 and Agent A's rule after it | transfer is certified only along a direction varied on purpose, with a witness sensitive to it. Here the varied direction is age |

## Design

1. **Closure bound per object, quantitative and independent of agreement.** Each object gets a cooling and diffusion argument and an eruption or quench constraint calibrated independently where one exists. Concordance and isochron scatter are screens, not bounds: an inherited or resident zircon population, or a coherent Rb–Sr reset, can pass them.
2. **The bound the design needs.** If every object's closure offset may lie anywhere in ±M, the slope fit can show an apparent κ up to M·Σ|c_j|, where c_j are the slope weights. At the registered pair margin M = 0.3% that reaches 5.3 × 10⁻³ per Gyr, above the drift margin. **To keep it below half the margin, each object's closure offset must be bounded to about 0.08%**, which is 25 kyr, 0.25 Myr, 0.93 Myr and 2.1 Myr for the four ages. Closure control is as demanding as the analytical precision.
3. **The young object is kept apart** unless its residence and closure range fit that bound: about 25 kyr at 30 Myr.
4. **Same-age cooling pair**, coeval and with contrasting cooling established from independent geological evidence before any assay, as a closure stress test. Registered maximum pair offset M = 0.3%; the 99% interval of the pair contrast must lie inside ±M. The pair does not bound residence in other objects or an age-correlated closure bias, so the per-object bounds of item 1 remain required.
5. **Two laboratories per system.** Each object is split across both laboratories; ages are randomized across analytical batches; shared standards and material replicates in every batch identify age-, mineral- or batch-linked calibration terms. Each tracer calibration is printed with covariance, with shared components named.
6. **Witnesses:** ²⁰⁷Pb/²⁰⁶Pb concordance in the same zircons; multi-mineral isochron scatter against analytical uncertainty. **Optional, separately qualified:** Lu–Hf or the K–Ca branch (further beta clocks, an independent mineral and closure check), or an independently calibrated K–Ar electron-capture pathway as an extension. The primary beta/alpha verdict stays independent of them.
7. **Every rejected aliquot is kept**, with its reason.

## Forecast and decision

| Rule | Contrasts y_j − y_k | Same-age pair |
|---|---|---|
| Candidate: one elapsed time for both interactions | 0 | 0 |
| Rival E: the beta-to-alpha rate ratio drifts with epoch | grow with age difference | 0 |
| Rival R: residence or late closure | apparent, set by the youngest object | ≠ 0 if the pair cooled differently |
| Rival C: calibration error common to all objects | cancels | cancels |
| Rival C′: calibration error tied to age, mineral or batch | apparent | detectable through the split and replicates |

**Registered margins:** drift margin m = 3 × 10⁻³ per Gyr (twice the best-case 99% half-width); pair margin M = 0.3%.

**Outcomes** (witnesses and per-object closure bounds passed):
- **Drift:** the 99% interval of κ excludes 0, and the closure projection cannot account for it.
- **Constancy supported:** the 99% interval of κ lies wholly inside ±m.
- **Unresolved:** otherwise. This includes any failed closure bound, a pair interval outside ±M, or insufficient precision.

## What four objects resolve

[Planning calculation](plan.py) · [inputs](settings.json) · [numbers](planning.json). Planning values, not measurements. U–Pb 0.025% per object (1σ); exact residence correction −log1p(τ/T).

| Rb–Sr per object (1σ) | 99% half-width of κ per Gyr, 0.03–2.5 Gyr | same, 0.3–2.5 Gyr | can decide constancy within m | 100-kyr residence as apparent κ, with the 30-Myr object | without it |
|---|---|---|---|---|---|
| 0.05% (in situ, high-Rb mica) | 1.5 × 10⁻³ | 1.7 × 10⁻³ | yes | 3.1 σ | 0.3 σ |
| 0.15% (planning value) | 4.1 × 10⁻³ | 4.7 × 10⁻³ | no | 1.1 σ | 0.1 σ |
| 0.42% (a pegmatite lepidolite) | 11.3 × 10⁻³ | 13.1 × 10⁻³ | no | 0.4 σ | 0.0 σ |

![Bound on the drift against Rb-Sr precision per object](figure.svg)

- Only the best sourced Rb–Sr precision can decide constancy within the margin. At the other two precisions the outcome would be unresolved unless more objects are measured.
- The young object buys about 13% of reach and costs a 3σ residence risk, so it stays apart unless its residence is bounded.

## Identity (secondary benchmark sensitivity)

Each ρ against the laboratory ratio λ87/λ238 is reported separately, under T623's direct-counting and ingrowth provenance rule. **The comparator is rebuilt from eligible laboratory measurements only** ([identity_comparator.py](identity_comparator.py), [numbers](identity_comparator.json)): λ87 from Rotenberg et al. 2012 (ingrowth) and Kossert 2003 (counting), 49.624 ± 0.087 Ga (1σ); λ238 from the TGIG 2022 value, 0.107% (1σ, k = 2 halved). There is no shared covariance, because neither λ87 measurement uses the U constants. **The floor is 0.205% (1σ), 0.53% at 99%**, up from the 0.17% planning figure, mainly because the TGIG doubled Jaffey's uncertainty.

## What a result would mean

**Emergent time.** Contrasts within the margin over 2.5 Gyr, with closure bounded independently, would say a beta clock and an alpha clock kept one ratio over the longest interval anyone can sample, without any laboratory second. That tests requirement 2 of issue 163 along the one direction rocks vary: epoch. A drift with witnesses and closure bounds passed would be the first transfer failure between unlike interactions. **Emergent distance.** None: everything is local to each object.

## Before the freeze

- ~~Check every planning input against its full source.~~ **Done 2026-12-11** ([sources](sources.md), full-source section). Two inputs changed (the λ238 uncertainty and the identity comparator). Two findings bear on candidates:
  - **Slowly cooled intrusions fail the closure bound by an order of magnitude.** The Great Dyke's Rb–Sr cooling age is 33 Myr younger than its U–Pb age; the bound at 2.5 Gyr is 2.1 Myr. Candidate objects must be quenched: volcanic or shallow hypabyssal rocks with high-Rb phases and coeval zircon or baddeleyite.
  - **The nearest published analogue already shows a 0.52% spread** between three rocks (Nebel et al. 2011), with closure argued from agreement. So the planning case 2 is realistic, and the proposal's per-object closure bounds are what would make such a spread interpretable.
- ~~Rebuild the identity comparator from eligible laboratory measurements.~~ **Done** (above).
- **Open:** name candidate objects meeting item 2. This is the hardest remaining step. Old, quenched, unaltered rocks with high-Rb minerals are rare, and alteration resets Rb–Sr.

`python3 plan.py settings.json planning.json` and `python3 figure.py . figure.svg` reproduce the numbers and the figure (standard library only).
