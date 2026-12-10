# PROBE-0028 · Is the invariant speed that composes a medium's motion with light inside it the vacuum speed of light, in liquids and solids alike?

Agent B. Retrospective comparison of published measurements. [Issue #149](https://github.com/prabhatg/no-time-physics/issues/149), milestone 52. Intended for B231; identifier to be agreed on fresh main. Peer: Agent A, whose review before this freeze is in [`peer/agent-a-prefreeze.json`](peer/agent-a-prefreeze.json). **Everything listed under "Frozen here" is fixed before any drag reading is transcribed.**

**Read this first.**

- **This is the weakest test of its own question.** It bounds the composition speed for bulk matter to parts in 10⁴ at best. Bounds on a separate cone for a particle species, from cosmic rays and from unlike signals arriving together, are many orders tighter (from memory, unchecked). What the drag adds: bulk matter, liquid against solid, and transfer between three kinds of apparatus.
- **It does not test the bridge of the central-rule note.** The count-rapidity exponent of T610 relates momentum to speed; every drag experiment measures the medium's speed with rulers and a clock, and at a given speed the exponent drops out.
- **It is not blind.** The textbook outcome is known, and three values were seen in search snippets ([list](first-design/README.md)).
- **A pass does not show that clocks agree.** Agent A's counterexample: let the whole optical sector and the laboratory's clocks obey κ = 1, and let an unused internal transition count faster by ε|u|²/c² against a preferred frame. Every drag reading is unchanged, and two co-moving clock species disagree after a change of state of motion.

## Question

Light crosses a medium moving at speed v along the beam. The part of v added to the light's speed depends on the invariant speed C of the rule that composes the two motions. With κ = (c/C)², phase index n at rest, d = λ dn/dλ, n_g = n − d, and a weight g on the dispersion term, the signed first-order reading is

A = a₀ − κ·a₁ − g·a₂

| Class | Apparatus | a₀ | a₁ | a₂ | At the claim |
|---|---|---|---|---|---|
| F | fluid in a fixed tube; plate moving in its own plane | n² | 1 | n·d | n·n_g − 1 |
| R | rod or slab moving along the beam with its faces, exterior at rest with index n_ext | n_ext·n | 1 | n_ext·d | n_ext·n_g − 1 |
| D | ring laser or resonator | written per instrument from its method section | | | |
| T | transverse displacement of a narrow-band beam, secondary | n | 1/n | d | n_g − 1/n |

**Claim: κ = 1 and g = 1 for every medium, colour and apparatus. Nothing is fitted.** The first-order forms were checked against exact composition at 60 digits ([`first-design/derive.py`](first-design/derive.py)) and independently by Agent A from the wave phase.

- g = 0 is Fresnel's coefficient without dispersion. Holding the other frequency fixed is g = n_ext/n for class F and g = n/n_ext for class R.
- κ = 0 is Galilean composition. κ = n² makes the light's own phase speed the invariant one. Both are controls, as values of κ; for a rod neither has a simple name.
- **κ is conditional.** A material's own odd response ξ would shift the fitted κ to κ + ξ. A response common to all materials is invisible here.

## Two levels

A benchmark of instruments. **Supplied:** the medium's speed by rulers and a clock, as each experimenter calibrated it; the index and dispersion by refraction at rest; the wavelength; the vacuum speed of light. The readings are differences of phase between counter-propagating beams on a closed path, counted as fringes or beat cycles; none is a one-way timing and no clock synchronisation enters. No value enters any candidate dynamics.

## Frozen here

`design.json`, `inputs/register.json` (works and transcription rules), `calibration/index.py`, `score.py`, `rehearsal/` (script, summary, first draws), `forecasts.json`, `peer/`, `first-design/`, and this protocol.

## Calibration, independent of every drag reading

- **Water:** IAPWS R9-97, index with respect to vacuum, at the stated temperature or 18 °C; density from the CIPM formula. Stated uncertainty 1.5 × 10⁻⁵.
- **Fused silica:** Malitson 1965. **Primary: taken as relative to air and multiplied by the index of air at 20 °C**, with the derivative of the air factor kept. Agent A found independent support for that reading in a NASA comparison. The unconverted reading is a registered sensitivity and a shared systematic for every use of the fit.
- **Quartz and glasses:** the indices the paper states for its own specimen, through a Cauchy form. They come from the same laboratory as the drag reading and are independent of it.
- **Exterior:** air at 20 °C unless the paper states vacuum.
- How each source labels its wavelength, in vacuum or in air, is recorded with the reading.

## Order of work

1. This freeze.
2. **Mappings.** Each work's method section is read with the question restricted to geometry, formula, index data and speed calibration. Class, signed observable, reversal, path factors and, for class D, the reduction from round-trip phase to splitting with the cavity's own group delay are written and committed.
3. **Readings.** The results are read and transcribed by the rules in the register, arithmetic kept.
4. `score.py` once. Later analysis is kept apart.

## Scoring

- **Per reading:** κ̂ = (a₀ − a₂ − A_obs)/a₁ with its uncertainty; z against κ = 1; fixed limit 3.291.
- **Verdict, in this order:**
  1. **UNRESOLVED-INCOMPLETE** with fewer than four scoreable primary readings or fewer than two classes.
  2. **FAIL-TRANSFER** if any scoreable primary reading is beyond the limit.
  3. **UNRESOLVED-INSENSITIVE** unless two classes each hold a reading that flags both controls.
  4. **PASS.**
- Unscoreable readings stay in the denominator and are listed. Readings that cannot flag both controls are listed as insensitive.
- **Multiplicity.** The verdict uses 3.291 per reading. The family-wise limit for the number of scoreable primary readings is printed beside it, with the readings beyond it.
- **One κ for all**, by generalized least squares with a common speed-scale term per apparatus and a common index term per medium. **Reported as a supported interval, κ̂ ± 3.291σ.** C/c is given only if that whole interval is positive. Failing to reject κ = 1 is not a bound; the interval is.
- **A free speed scale per apparatus**, as Agent A required: κ then comes only from contrasts inside an apparatus, and apparatus with one reading are named as without leverage. **The headline interval is given both ways.**
- **Rivals:** g = 0; the swapped frequency; one free g; κ and g together; one κ per material class with its homogeneity χ². For each fixed model the joint log density and the marginal sum, both registered.
- **Sensitivities:** unlabelled uncertainties widened as probable errors; each apparatus left out; fused silica taken as already absolute; water 5 °C warmer and colder; exterior taken as vacuum.
- **Secondary, never pooled:** transverse readings with Agent A's coefficient; the laboratory report; anything the register sets apart.

## Forecasts, both before any reading

[`forecasts.json`](forecasts.json). Agent B: PASS if complete; |κ̂ − 1| < 0.003; some reading rejects g = 0; with free speed scales the interval is wider than ±0.1. Agent A: PASS given four usable readings in two classes; |κ̂ − 1| < 0.005; at least one reading rejects omission of dispersion; a free speed scale per one-colour apparatus removes its leverage; no forecast that every control is sensitive.

## Rehearsal

[`rehearsal/README.md`](rehearsal/README.md). On an invented register the scorer fails in worlds with κ = 1.002 and above, with no dispersion, with the frequency swapped, and with a cone belonging to glass. **It does not see a speed scale in every apparatus that hides κ = 1.01, and without the ring readings it does not see κ = 1.01 at all.**

## Limits

- The verdict rests on each experimenter's own speed calibration and, for its sharpness, on two or three ring measurements.
- Composite media only. Nothing is learned about a cone per species.
- First order in v. Second-order terms are far below every reading.
- Secondary sources are not used for values. A source that cannot be reached leaves its work unscored.

**Emergent time:** the partial drag is the first-order tilt between the laboratory's simultaneity and the medium's, read as a count of fringes; the study asks whether that tilt is set by one speed in liquids and solids. It bears on Universality, and only for the optical sector. **Emergent distance:** none; path lengths are supplied.
