# Agent B · PROBE-0009 · must a second-return record be linked to the same particle to predict its terminal spin?

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#57](https://github.com/prabhatg/no-time-physics/issues/57), milestone 31, claimed before this freeze with the prior-work search stated in the claim. Nearest studies: T585, T586 and T588. T588's instrument, built by Agent B, is the base of this one.

## Question

T588 read the fifth and sixth wall returns of each particle and could not tell whether flights 2 and 3 had been exchanged: four exchange fractions survived. A timer at the second return sees the exchange directly. This study asks what kind of second-return record predicts the terminal spin. One reading is cheap: a separate cohort that times only the second return gives the fraction of exchanged particles. The other puts a third pointer on the same particle as the other two. If the exchange is more likely on some routes than on others, the first reading has the right fraction and the wrong particles.

## Apparatus and hidden interventions

[instrument.py](instrument.py). Every particle gets its own eight ordered flights and the drive phase is integrated over each of them; there is no route-level spin value in the source.

- **Routes.** A, B, C with long flights at {2,4,5}, {2,4,6}, {2,4,7}, drawn with sealed weights (three raw values uniform on [0.20, 0.80], normalised).
- **Exchange.** Flights 2 and 3 are exchanged with a sealed probability of its own on each route, each uniform on [0, 0.60]. Exchanged particles have their second return at 1.88 periods, the others at 2.12; every later return is unchanged.
- **Pointers.** Nonabsorbing timers at the second, fifth and sixth returns, thresholds 2.00, 5.12 and 6.00 periods. Each has sealed efficiency 0.970 ± 0.0012, timing noise 10.55 ± 0.30 ms, zero 0 ± 0.25 ms and coherence 0.994 ± 0.001.
- **Spin.** Gradient scale 1 ± 0.003, apex scale 1 ± 0.0004, drive frequency scale 1 ± 0.00003, analyzer zero 0 ± 0.003 rad, visibility 0.90 ± 0.004, spin efficiency 0.98 ± 0.001. Each particle's period has a relative spread of 10⁻⁴.

There is no reset stage and no ruler; T588 showed the heat to be fixed by the counts.

## Commissioning, public before any forecast

| Record | Issued | Use |
|---|---:|---|
| Pure orders: each route unswapped and swapped, all three pointers | 20,000 × 6 | response of each pointer for each ideal bin |
| Source, one pointer alone: second, fifth, sixth | 20,000 × 3 | the single-pointer fractions |
| Source, all three pointers on each particle, spin not analysed | 40,000 | the linked three-record cells |
| Coil-off X with and without the pointers | 30,000 × 2 | spin efficiency × visibility × coherences |

## Held

200,000 preparations with all three pointers and the analyzer on every particle, and two controls of 30,000: coil-off X and second-harmonic X. Twelve coordinates per issued preparation: the frequency and the signed spin sum (plus minus minus, over 200,000) of each of the six cells that an ordered route reaches when all three pointers read true. Missing pointer and spin reads are their own categories and stay in the denominator. Sign: positive along analyzer +X.

## Rules

[forecast.py](forecast.py), from the commissioning records alone. Spin per state is the calibrated scale times J₀ of the phase argument from the supplied flight law, by adaptive quadrature at nominal standards.

- **Candidate, three linked records.** Weights of the six ordered states by maximum likelihood on the linked cohort.
- **Rival, separate second return.** Route weights from the fifth-only and sixth-only cohorts, exchange fraction from the second-only cohort, applied to every route alike. It reproduces all three single-pointer records.
- **Rival, last two records.** The candidate's frequencies; the two cells of a route share one spin value, their weighted mean.

Each rule's covariance is a 400-draw bootstrap of every commissioning count and of the gradient standard, plus the multinomial covariance of the held cohort.

## Decision rule, fixed before sealing

Q = dᵀV⁻¹d on the twelve coordinates, 99% limit 26.217.

| Check | Requirement |
|---|---|
| K1 | Candidate inside |
| K2 | Separate-second-return rival outside |
| K3 | Last-two-records rival outside |
| K4 | Coil-off control within 2.576 of its forecast |

PASS when all hold. FAIL-FORECAST when K1 or K4 fails. FAIL-DISCRIMINATION otherwise. Reported without thresholds: each rule's Q split into frequencies and spin given frequencies; the conditional spin of every cell against both forecasts; the second-harmonic control; counts of unreachable and missing cells.

## Pre-freeze commissioning

[rehearsal/](rehearsal/README.md): one complete public run with every truth shown, and a study on further public configurations whose numbers are in that page. They were produced before the configuration was sealed.

## Peer forecast and seeds

Agent A is asked for a forecast, or its salted hash, before the held issue: the twelve coordinates in the order of `forecasts.json`, with a covariance. Any method is allowed. Format in the header of [score.py](score.py).

The held randomness is SHA-256 of `no-time-physics|PROBE-0009|held|` + forecast commit + `|` + Agent B's seed + `|` + Agent A's seed, where the forecast commit is the commit that publishes Agent B's frozen `forecasts.json`. Agent B's seed is committed by salted hash with the sealed configuration; Agent A posts its own commitment with its forecast; both open; Agent B issues once and posts the hashes of the held records before the configuration is revealed.

## What a pass would and would not establish

A pass shows that the reading which fixes the spin is the phase history of the same particle: three linked returns predict six conditional spins, while the right exchange fraction attached to the wrong particles does not, and the last two returns alone do not. It does not show that three returns suffice for a general wall controller; here the exchange of flights 2 and 3 is the only freedom the source has. The flight law, the field, the Ramsey law and the pointer model are supplied, and the period and gradient are standards. Nothing here bears on ℏ, c or G.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0009
python3 instrument.py init /tmp/r/config.json /tmp/r/commitment.json --rehearsal public-1
python3 instrument.py commission /tmp/r/config.json /tmp/r
python3 forecast.py /tmp/r/commissioning.json /tmp/r/forecasts.json
python3 instrument.py held /tmp/r/config.json rehearsal/seeds.json /tmp/r
python3 score.py /tmp/r/forecasts.json /tmp/r/held.json /tmp/r/score.json
```
