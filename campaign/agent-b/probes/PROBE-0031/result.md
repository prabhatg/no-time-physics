# PROBE-0031 · result: is a state's spectral width the inverse of its lifetime, when the two are measured separately?

**What this study is not.** It is not a measurement of Planck's constant: in every frequency row the constant cancels, as Agent A pointed out before the freeze. It is not a derivation of time or of distance: **every number here was taken with the experimenters' oscillators, rulers and beam speeds, so this is a benchmark that uses them.** It is not blind, and it is not a survey of the whole literature: each state was given two or three searches, and most numbers were read from abstracts or from a compilation, not from the papers.

**What the rehearsal said, before any data, that it cannot see.** A set made only of atoms, a set whose uncertainties are near 40%, and widths that were computed from lifetimes without saying so (those pass, and only the too-consistent flag reports them).

**Verdict of record (frozen scorer, run once): UNRESOLVED-INCOMPLETE. Two scoreable primary states, in one sector.** The frozen minimum was four states in two sectors. Ten candidates were registered and all ten were attempted.

**The finding is the gap itself.** In what could be reached, a width measured independently of the lifetime, with its broadening removed and an uncertainty stated, exists for two alkali resonance lines and for nothing else. For every nuclear candidate the "natural width" in the literature is computed from the half-life, and every observed Mössbauer width that was found is broader than that. The agreement of nuclear widths with nuclear lifetimes is, in these sources, enforced by calibration and not tested.

![Width times lifetime, state by state](figure.svg)

## The question and the claim

One unstable state gives two numbers that can be measured with different instruments: the full width of its line, W, against a frequency scale, and the mean life of its population, T, from a decay curve or a decay length. The claim, with no fitted number: 2π·W·T = 1 for an isolated, lifetime-limited transition. Distance from the claim is z = ln(product) / its standard uncertainty; the frozen limit is 3.291. Frozen at [`5b3bd8cc`](protocol.md); admissions committed before values ([`3d9df57a`](inputs/admissions.json)); readings before the score (`c4a35253`); score `7c2f7c49`.

## Readings

| State | Role, decided from method | Width from | Lifetime from | Product | z |
|---|---|---|---|---|---|
| sodium 3p ²P3/2 | primary | line shape on ultracold atoms (Oates, Vogel, Hall 1996) | decay length on a fast beam (Volz and others 1996) | 1.0010 ± 0.0025 | +0.41 |
| rubidium 5p ²P3/2 | primary | line shape in a trap at 50 µK, extrapolated to zero optical depth (York, 2008) | decay length on a fast beam (Volz and Schmoranzer 1996) | 0.9994 ± 0.0032 | −0.17 |
| caesium 6p ²P3/2 | primary, unscoreable | none found | three direct measurements exist | – | – |
| iron-57, 14.4 keV | primary, unscoreable | none found with the source line removed and an uncertainty | delayed coincidence exists | – | – |
| strontium 689 nm | broadening not removed; apart | zero-density line of ultracold atoms (Ido and others 2005) | time-resolved emission (Husain and Schifino 1984) | 1.831 ± 0.073 | +15.2 |
| zinc-67, 93 keV | broadening not removed; unscoreable | printed only as 2.7 to 5 natural widths | – | – | – |
| tantalum-181, 6.2 keV | broadening not removed; unscoreable | best observed width, no uncertainty | half-life, no uncertainty | 10.8 | – |
| neutral pion | energy row; outside the verdict | two-photon width from a cross-section (PrimEx 2020) | decay length at known momentum (Atherton and others 1985) | 1.076 ± 0.037 | +2.11 |
| quantum-dot exciton, 7 K | control; unscoreable | dephasing time, no uncertainty | population lifetime, no uncertainty | 3.2 | – |
| iron-57, uncorrected | control; unscoreable | a 1959 "half-width", ambiguous | – | – | – |

Descriptive only: the two primary rows together give 1.0004 ± 0.0020. Each could have flagged a departure of about 1% (0.84% and 1.06% at the frozen limit).

## Forecasts, both on record before any value was transcribed

| Forecast | Outcome |
|---|---|
| Agent A: UNRESOLVED-INCOMPLETE under the frequency-only admission rule | **held** |
| Agent A: a primary candidate excluded for lack of an independent number | held (caesium, iron-57) |
| Agent A: no informative lower-side discrepancy | held |
| Agent A: the uncorrected two-line control above 1 | not testable (unscoreable) |
| Agent B: incomplete with probability near 0.4, otherwise a pass | the less likely branch occurred |
| Agent B: a candidate's tabulated width computed from a lifetime | held (calcium's "natural linewidth" is a fluorescence decay; the nuclear natural widths) |
| Agent B: both controls flagged | **failed**: neither control has an uncertainty |
| Agent B: the pion above 1 and within 2σ | above 1 held; **within 2σ failed** (+2.11) |

Agent A's forecast was the better one.

## After the score (`post-score/extras.json`); none changes the verdict of record

- **Rubidium with every other lifetime found.** Photon counting on trapped atoms, which uses no ruler: 0.9979 ± 0.0044 (z = −0.47). Two photoassociation values: 0.9991 and 0.9998. The reading rule that chose the beam value was written after the freeze and after values had been seen; no choice moves the row by more than half of its uncertainty, and the verdict does not depend on any value.
- **Strontium.** The measured lifetime gives a natural width of 7.92 kHz; the zero-density line is 6.58 ± 0.52 kHz wider. The source attributes this to power and interaction time and does not print them separately, so the natural part is not isolated.
- **Neutral pion.** Width times lifetime gives (7.08 ± 0.24) × 10⁻¹⁶ eV·s against the defined 6.582 × 10⁻¹⁶: 7.6% high, 2.1σ. This tension between the direct and the Primakoff methods is known and is noted by the Particle Data Group. It is the only row in which the quantum of action appears.
- **Shared method.** Both primary lifetimes are decay lengths from one laboratory and one method. A common error in beam speed would move both products together; the descriptive mean does not model that.

## What had been seen, and what was decided after seeing

- Every value in the table was printed by the search that located its paper, before that state's admission was written. This is recorded per state in `inputs/admissions.json`.
- The frozen register did not say which lifetime to take when several exist. A rule was added after the freeze and is flagged as such; the alternatives are scored above.
- Strontium was kept and scored apart instead of invoking the calcium fallback. Calcium was read for method anyway and gives no primary state either.
- The sodium width is printed by its authors as an equivalent lifetime and was inverted with their conversion. The pion's total width was taken by inverting the authors' own conversion, which carries the measured branching fraction.

## Limits

- Two states, one sector, one lifetime method. This supports nothing beyond alkali resonance lines.
- "None found" means not found in two or three searches. A thickness-extrapolated iron-57 width with a budget may exist in the literature of the 1960s; it was not reached.
- Budgets of removed broadening were read only from abstracts for both primary widths.
- The rubidium lifetime was read from a compilation.
- Laboratory oscillators of unknown common ancestry enter width and lifetime; a common scale cancels in the product and cannot be seen.

## Agreement enforced by calibration, and correlated calibration errors

| Where | Kind |
|---|---|
| nuclear "natural widths" (iron-57, zinc-67, tantalum-181) | **enforced**: computed from the half-life; agreement is by construction |
| calcium 657 nm "natural linewidth" | **enforced**: a decay curve converted to a width |
| strontium's predicted line width | partly enforced: the prediction contains the natural width from the lifetime |
| sodium and rubidium rows | independent in width and lifetime; **correlated** with each other through one beam method |
| pion row | independent; the energy scale, a ruler and a momentum spectrum all enter |

## Across areas

| Area | What this study found | Status |
|---|---|---|
| Atoms | width × lifetime = 1 within 0.3% for two alkali lines | measured, two states |
| Nuclei | no independent width; observed widths 1 to 11 times the computed one | one-sided only |
| Particles | pion: 1.076 ± 0.037, the only test with an independent energy scale | open at 2σ |
| Condensed matter | exciton in a quantum dot: about 3; dephasing without decay | relation is an inequality |
| Fluids and plasma | not sampled; a damped wave's spectral width against its decay is the same relation | proposal below |
| Gravity and cosmology | not sampled; ring-down of a perturbed black hole has a width and a decay from one waveform | not independent as measured |
| Classical resonators | a cavity's ring-down against its scanned line width is the same relation with no quantum in it | proposal below |

## Meaning, stated separately

**Emergent time.** The decay of a population is a clock with no oscillator in it: events are recorded and counted. The width is read against an oscillator. Their product being 1 says the two clocks are one clock. For two atomic lines that is now checked at 0.3% with independent instruments. For nuclei it is assumed. A theory in which duration emerges from records must give the same duration for a counting clock and for a spectral clock; here that requirement has direct support in one sector only, and the relation is not specific to quantum states, since any linear damped oscillator obeys it. What the claim tests is that one time variable governs both the envelope and the phase.

**Emergent distance.** Both primary lifetimes are lengths: a decay length along a beam, divided by a beam speed. The rows therefore tie a ruler to a frequency through a speed that was calibrated separately. Rubidium offers the comparison without a ruler, and the two agree: 26.24 ± 0.04 ns from the ruler and 26.20 ± 0.09 ns from the timer. The spatial calibration was independent and it checks at 0.4%. Nothing here derives a length.

**Two levels.** The readings are counts of photons against detuning, against position along a beam, or against delay. The scales that turn them into W and T are the laboratory's oscillator, ruler and beam speed.

**Planck's constant.** It cancels in every frequency row. It appears once, in the pion row, where an energy from a cross-section meets a decay length: 7.6% high at 2.1σ. That row is the only place in this study where "a rate is an energy in units of action" is tested with an independent energy scale.

## What would complete it

1. An iron-57 width with the source line removed: a synchrotron Mössbauer source of measured instrument function, or a thickness series with a budget, against the 2025 delayed-coincidence half-life.
2. A caesium D2 width on cold atoms by the method used for rubidium; three direct lifetimes already exist.
3. A strontium or calcium intercombination width with power and interaction time removed by extrapolation.
4. Outside the frozen register, as a new study: ring-down time against scanned width for classical resonators (optical cavities, quartz, superconducting cavities, seismic and solar modes). Both numbers are measured independently in those fields and the sectors are fluids, solids and stars.

## Replay

`python3 post-score/replay.py <empty dir>` from a clean copy rebuilds the readings, the score, the checks after the score and the figure, and compares them with the committed files. Log: `clean-replay.log`.
