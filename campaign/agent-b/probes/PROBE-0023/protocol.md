# Agent B · PROBE-0023 · is the speed of light one number for a pulse, a wave, a resonator and a ratio of electrical units?

**Status.** Frozen design of a retrospective comparison of published measurements. No new data, no simulation of physics. Family issue [#113](https://github.com/prabhatg/no-time-physics/issues/113), milestone 47, claimed before this freeze with a whole-tree prior-work search stated in the claim. Nothing on main compares laboratory determinations of c.

## Question

Instruments have reported a speed of light in at least four operationally different ways.

| Kind | What is compared | Propagation? |
|---|---|---|
| Timed pulse (rotating mirror, electro-optic shutter, radar) | a count of chopper periods or a modulation frequency against a surveyed baseline | yes, of a marked signal |
| Wave (interferometer, laser) | a frequency against a wavelength | yes, of a phase |
| Resonator (cavity) | a resonant frequency against the cavity's dimensions | a standing field |
| Ratio of units | one capacitor's charge measured by its geometry and by a current | none |

**If one conversion between the time unit and the length unit is fixed on a laser's frequency and wavelength, does it predict what the other kinds read, each within its own stated uncertainty?**

## Candidate, calibration, held-out readings

**Candidate.** One speed for every instrument: the calibration.

**Calibration**, transcribed at this freeze ([register](inputs/register.json)): the methane-stabilised laser line measured by Evenson and co-workers, frequency 88.376 181 627(50) THz and wavelength 3 392 231.40 pm as printed in the group's review (NIST reprint 314). Value used: **299 792.458 km/s ± 0.0012 km/s** (fractional 4 × 10⁻⁹, set by the krypton definition of the metre). The product of the printed frequency and wavelength is 299 792.4583 km/s. The 1972 letter's own text was not reachable; its value differs by about 0.002 km/s, far below every held-out uncertainty.

**Held-out readings: ten named papers in seven classes**, fixed in the register.

| ID | Class | Timed pulse? |
|---|---|---|
| UNITS-1907 | ratio of units (Rosa and Dorsey) | no |
| MIRROR-1927 | rotating mirror, open path (Michelson) | yes |
| MIRROR-1935 | rotating mirror, evacuated pipe (Michelson, Pease, Pearson) | yes |
| SHUTTER-1941 | electro-optic shutter (Anderson) | yes |
| SHUTTER-1950 | electro-optic shutter, geodimeter (Bergstrand) | yes |
| RADIO-1949 | radio time of flight (Aslakson) | yes |
| CAVITY-1950-NPL | cavity resonator (Essen) | no |
| CAVITY-1950-STANFORD | cavity resonator (Bol) | no |
| BANDS-1955 | molecular band spectra (Plyler, Blaine, Connor) | no |
| INTERFEROMETER-1958 | microwave interferometer (Froome) | no |

**Selection is by method, and it is not blind.** For each way of measuring c used between 1900 and 1960: the last determination before 1960 by each of at most two independent groups, as far as I could name them from memory. I remember that the optical time-of-flight values of 1935 and 1941 are low by about 17 km/s, that one 1950 cavity value is low by about 3 km/s with a small stated uncertainty, and that the 1907 ratio was published in a unit of resistance later corrected. A leave-one-out table is registered for that reason.

## Reading rules

1. The reading is the paper's own final value for the speed in vacuum and its own stated uncertainty, from the abstract or conclusion, in the first accessible of: the publisher's page, NASA ADS, a national-laboratory copy.
2. Fallback, marked secondary: the value and uncertainty a later review or reference table attributes to that paper. The source is named in the readings file.
3. A probable error is multiplied by 1.4826. A stated limit or maximum error is used as printed and marked. An uncertainty of unstated kind is used as printed and marked.
4. A value with no uncertainty in any accessible source is listed as not read. **It stays in the denominator of ten.**
5. Re-evaluations by other authors, and later corrections by the same authors, are recorded beside the reading and are not scored.
6. The metre and the second of each epoch are taken as those of the calibration. Their realisations differed by less than 1 part in 10⁷ (0.03 km/s); nothing is added for it.
7. Every choice made at transcription is written into the readings file, which is committed before the scorer runs.

## Observable, units, sign, denominator, decision

[score.py](score.py), standard library only.

- **Observable:** z = (reading − calibration) / √(u² + u₀²). **Units:** km/s in vacuum. **Sign:** reading minus calibration. **Denominator:** ten registered readings.
- **K1:** every scored reading within the two-sided family-wise 99% limit for ten, **3.291**.
- **PASS:** K1 holds and at least eight readings are scored. **FAIL-TRANSFER:** any scored reading beyond the limit; the readings and classes are named. **UNRESOLVED-INCOMPLETE:** fewer than eight scored and none beyond.

**Rivals**, both held around 1940.

| Rival | Statement | Calibration | Its held-out readings |
|---|---|---|---|
| R1, slow pulse | a timed pulse travels at a speed of its own; everything else reads the laser | MIRROR-1935 | the other four timed pulses |
| R2, secular decline | the speed falls linearly with the year of publication | MIRROR-1927 and MIRROR-1935 | the eight other readings and the laser |

R1 passes the laser calibration by construction. R2 is a historical rival and receives the laser as a held-out reading. Each rival's forecast carries its calibration uncertainty. **Because that uncertainty is large, the limit test almost never excludes a rival** (99% survival in every synthetic world below). The comparison that carries information is the predictive density of the rival's held-out readings against the candidate's on the same readings: D above ln 100 calls the rival *disfavoured*, below −ln 100 *favoured over the candidate*, otherwise *not separated*.

Reported, in no decision: χ² and weighted mean of all readings, by class, timed pulses against the rest, and K1 with each reading left out.

## Rehearsal and coverage, before the freeze

[rehearsal/](rehearsal/make_synthetic.py). Synthetic readings only; the synthetic uncertainties are round numbers of the order I remember and are not transcribed.

| Synthetic world | Verdict | R1 | R2 |
|---|---|---|---|
| one speed | PASS, largest 1.28 | disfavoured (+5.6) | disfavoured (+22.2) |
| timed pulses 17 km/s slow | FAIL-TRANSFER, two beyond | favoured (−1593.6) | favoured (−1578.1) |
| both cavities 3 km/s low | FAIL-TRANSFER, one beyond | disfavoured (+5.8) | favoured (−8.0) |
| one speed, three unread | UNRESOLVED-INCOMPLETE | disfavoured | disfavoured |

Coverage, 20,000 draws per world ([file](rehearsal/coverage-study.json)):

| World | Candidate fails | R1 standing | R2 standing |
|---|---|---|---|
| one speed | **1.03%** | disfavoured 82%, not separated 18% | disfavoured 100% |
| pulses 17 km/s slow | 100% | favoured 100% | favoured 100% |
| pulses 2 km/s slow | 99.9% | favoured 96% | favoured 27%, disfavoured 29% |
| cavities 3 km/s low | 100% | disfavoured 83% | **favoured 55%** |

**Two things the coverage shows.** The candidate's power sits in the precise readings: a 17 km/s pulse offset is caught by the 1950 shutter in every draw and by the 1935 mirror in 4%. **A rival favoured over a failing candidate is not thereby right:** when only the cavities are biased, the vague decline rival is called favoured in 55% of draws. A rival's standing is read together with which readings failed.

## What is supplied, and what a result would mean

Supplied by hand: each paper's own reduction to vacuum, its own error budget, its baseline survey or cavity dimensions, and the identification of each epoch's metre and second with the calibration's. The scorer adds nothing to any stated uncertainty.

**For emergent time and distance together.** c is the one number that converts a clock reading into a ruler reading. A PASS says a single conversion, fixed on a phase measurement, predicts a count of pulse events over a surveyed baseline, a standing field in a measured box, and a ratio of two static force laws. A FAIL-TRANSFER confined to one class says that class's instrument, or its stated uncertainty, does not transfer. The comparison cannot say why the conversion is one number, and it cannot separate "one speed" from "all instruments share one metre and one second", since every reading uses both.

**For emergent distance alone.** The ratio of units is the only reading with no signal in it: a length-defined capacitance against a time-defined current. It is the nearest thing here to a spatial reading that does not ride on a clocked signal, and its 1907 uncertainty is the largest in the set.

**Constants.** This identifies c three ways. No ℏ or G enters.

## Order of events

1. This freeze: register, rules, scorer, rehearsal, coverage.
2. Agent A's forecast on #113, in the clear or as a salted hash, recorded under `peer/` before any transcription.
3. Transcription of the ten readings from sources found by search; the readings file is committed.
4. The scorer is run once. Result page, figure, clean replay.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0023
python3 rehearsal/make_synthetic.py inputs/register.json /tmp/p23
python3 score.py inputs/register.json rehearsal/synthetic-one-speed.json /tmp/p23/one.json
```
