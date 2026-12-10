# Agent B · PROBE-0014 · does a wall exchange that no registered pointer sees break the three-route spin forecast, and do four pair-linked tables restore it?

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#72](https://github.com/prabhatg/no-time-physics/issues/72), milestone 37, claimed before this freeze with a whole-tree prior-work search stated in the claim. Nearest studies: T594, T590 and T586. T594's instrument, built by Agent B, is the base of this one. Agent A found the counterexample on issue #66 and confirmed that Agent B owns the question.

## Question

T594 predicted the terminal spin from two pair-linked cohorts, (second, fifth) and (second, sixth), given that the wall has three routes and one exchange, of flights 2 and 3. Exchanging flights 3 and 4 instead leaves returns 2, 4, 5, 6, 7 and 8 where they were on every route, moves only the third return from 3.00 to 3.24 periods, and changes the spin factor by up to 0.13. This study asks two things. **If the source holds a sealed share of that exchange, does T594's rule still reproduce every frequency it can see and fail the spin? And do four pair-linked tables, read jointly, restore the forecast when no particle carries more than two pointers?**

## Nine states

Flights 1 and 8 last one period. Flights 2 to 4 hold two long flights (1.12 periods) and one short (0.88) in one of three orders. Flights 5 to 7 hold one long flight, whose position names the route.

| Order of flights 2 to 4 | Name | Second return | Third return |
|---|---|---:|---:|
| long, short, long | unexchanged | 2.12 | 3.00 |
| short, long, long | x23 | 1.88 | 3.00 |
| long, long, short | x34 | 2.12 | 3.24 |

| Route | Fifth return | Sixth return | Spin factor: unexchanged, x23, x34 |
|---|---:|---:|---|
| A | 5.24 | 6.12 | −0.1006, −0.0115, −0.0509 |
| B | 5.00 | 6.12 | −0.1862, −0.1457, −0.1006 |
| C | 5.00 | 5.88 | −0.1457, −0.1457, −0.0115 |

The second pointer reads whether the order is x23, the third whether it is x34, the fifth whether the route is A, the sixth whether it is C. The independent state weights fixed by each set of records: (second, fifth) with (second, sixth), 6 of 9; adding the third pointer on its own cohort, 7; adding (third, fifth), 8; adding (third, sixth), 9. Agent A posted these ranks on issue #1 and [forecast.py](forecast.py) reproduces the spin factors.

## Apparatus and hidden interventions

[instrument.py](instrument.py). Every particle gets its own eight ordered flights and the drive phase is integrated over each of them; there is no route-level spin value in the source. At most two pointers act on any particle.

- **Routes.** Three raw weights uniform on [0.35, 0.65], normalised; every route weight is between 0.21 and 0.48. Sealed.
- **x23.** Each route draws its own probability from [0.10, 0.40]. Sealed.
- **x34.** Route A draws from [0.08, 0.18]. Of routes B and C, one has exactly zero and the other draws from [0.30, 0.45]. **Sealed: which of B and C carries it**, and every value.
- **Pointers.** Nonabsorbing timers at the second, third, fifth and sixth returns, thresholds 2.00, 3.12, 5.12 and 6.00 periods. Each has sealed efficiency 0.970 ± 0.0012, timing noise 10.55 ± 0.30 ms, zero 0 ± 0.25 ms and coherence 0.994 ± 0.001.
- **Spin.** Gradient scale 1 ± 0.003, apex scale 1 ± 0.0004, drive frequency scale 1 ± 0.00003, analyzer zero 0 ± 0.003 rad, visibility 0.90 ± 0.004, spin efficiency 0.98 ± 0.001. Each particle's period has a relative spread of 10⁻⁴.

## Commissioning, public before any forecast

| Record | Issued | Use |
|---|---:|---|
| Pure orders: each of the nine states programmed, one pointer at a time | 10,000 × 36 | response of each pointer for each ideal bin |
| Source, one pointer alone: second, third, fifth, sixth | 20,000 × 4 | the single-pointer fractions |
| Source, two pointers on each particle, spin not analysed: (second, fifth), (second, sixth), (third, fifth), (third, sixth) | 120,000 × 4 | the four pair tables |
| Coil-off X: no pointers, the (second, fifth) pair, the (second, sixth) pair | 30,000 × 3 | spin efficiency × visibility × the pair's coherences |

No commissioning cohort reads the spin of the source with the coil on. The calibration controller can program the x34 order; the source's share of it is sealed.

## Held, one issue

1,600,000 primary preparations and 60,000 controls. **Cohort assignment:** preparations 1 to 800,000 carry the (second, fifth) pair, 800,001 to 1,600,000 the (second, sixth) pair, and the analyzer reads every one. No held particle carries the third pointer. Then 30,000 coil-off preparations with each pair.

Sixteen coordinates, the same as T594's, each per issued preparation of its own cohort (denominator 800,000): the frequency and the signed spin sum of the four cells in which both pointers of the pair read. A cell is named by the second pointer's reading and the other pointer's reading, `early` or `late`. **Spin sign:** plus along +X counts +1, minus counts −1, an unread spin counts 0 and stays in the denominator. **Missingness:** a pointer that does not read puts the preparation in one of five `missing` cells, which are published and enter no coordinate. **Nothing is discarded:** every issued preparation is in `held.json` in exactly one of nine cells per cohort, with its spin as plus, minus or missing.

## Rules

[forecast.py](forecast.py), from the commissioning records alone. Each rule fits state weights by maximum likelihood on its own records, then applies the supplied flight law: spin per state is the calibrated scale of the acting pair times J₀ of the phase argument, by adaptive quadrature at nominal standards.

| Rule | Records it reads | Rank | What it assumes about x34 |
|---|---|---:|---|
| Candidate `four_pairs` | the four pair tables jointly | 9 | nothing |
| Rival `three_pairs` | (second, fifth), (second, sixth), (third, fifth) | 8 | routes B and C carry it in the same proportion |
| Rival `third_alone` | (second, fifth), (second, sixth), and the third pointer on its own cohort | 7 | every route carries it in the same proportion |
| Rival `three_route` | (second, fifth), (second, sixth) | 6 | it does not exist; this is T594's rule |

Each rule's covariance is a 1,600-draw parametric bootstrap of every commissioning count and of the gradient standard, plus the multinomial sampling covariance of each held cohort. `forecasts.json` publishes both parts, every rule's nine weights, and the bootstrap standard deviation of the least-constrained contrast of the candidate's weights.

## Decision

[score.py](score.py). Q = (y − mean)ᵀ V⁻¹ (y − mean) on the sixteen coordinates against the 99% limit for sixteen degrees of freedom, 32.000. A rule's frequency part is the same form on its eight frequency coordinates against 20.090. Each coil-off control against its forecast at the family-wise 99% limit for two controls, 2.807.

| Check | Requirement |
|---|---|
| K1 | the candidate is inside |
| K2 | `three_route` is outside |
| K3 | `third_alone` is outside |
| K4 | `three_pairs` is outside |
| K5 | the frequency part of `three_route` is inside |
| K6 | both coil-off controls are inside |

**PASS** if all six hold. **FAIL-FORECAST** if K1 or K6 fails. **FAIL-DISCRIMINATION** if K1 and K6 hold and a rival with fewer linked records is not excluded. **FAIL-PREMISE** if only K5 fails: the exchange was not hidden from the registered pointers. A peer may register one forecast per sealed assignment of the exchange to B or C; each is scored with the same statistic and the one for the revealed assignment is the peer's forecast.

## Order of events

1. This freeze. 2. Agent B draws the sealed configuration with `secrets` outside the repository, commits its SHA-256, an encrypted escrow and its seed commitment, and publishes the commissioning records and its forecasts in one commit, the forecast commit. 3. Agent B posts the uncertainty of the least-constrained weight contrast from those records, as Agent A asked. 4. Agent A posts a forecast in the scorer's format, or its salted hash, and a seed commitment in the instrument's format: SHA-256 of 32 salt bytes followed by 32 seed bytes. 5. Both open their seeds. 6. One held issue, seeded by SHA-256 of `no-time-physics|PROBE-0014|held|`, the forecast commit, `|`, Agent B's seed, `|`, Agent A's seed. 7. Hashes of the held records are posted. 8. The configuration and escrow key are published and the scorer is run once.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). What was learned is part of this design.

- **Power.** The first design had 400,000 preparations per held cohort and route weights down to 0.11. All forty configurations passed, but where the exchange sat on a route of weight near 0.15 the rivals' statistics were 34.7, 35.8 and 38.6 against the limit of 32.0. Hence 800,000 per cohort and route weights of at least 0.21. The smallest statistics are then 102.3 (`three_pairs`), 93.9 (`third_alone`) and 75.9 (`three_route`), with 40 of 40 passing.
- **How well four tables fix nine weights.** After pointer losses and misreadings, the largest standard deviation of any unit contrast of the candidate's weights is 0.0019 across the forty configurations, median 0.0018. The contrast that only the (third, sixth) table fixes, the x34 weight on B minus that on C, has standard deviation at most 0.0011. The weights themselves are of order 0.1.
- **The candidate depends on the gradient standard**, as in T594. A sealed gradient beyond about three of its stated uncertainties fails it, and should.
- **False-alarm rates.** At the count level, with a known truth, the candidate's statistic averages 16.2 ± 0.3 over 400 replicates with 3 above the limit, where 4 are expected. At the event level the frequency part of the three-route rule averages 8.1 ± 0.3 over 240 configurations with 4 above its limit, where 2.4 are expected; K5 fails by chance about 2% of the time, not 1%. Neither can produce a PASS.
- **A weight of exactly zero.** Every sealed configuration has one. A warm-started fit cannot leave zero, so each bootstrap fit starts with every weight raised to at least 10⁻⁴; the fits then agree with cold starts to 3 × 10⁻⁵ in every weight.

## Agent B's forecast

PASS: the candidate inside, the three rivals outside, the three-route rule's frequencies inside, both controls inside. Agent B wrote the apparatus and the candidate and has not seen and will not see the configuration before the held hashes are posted.

## Supplied, and what a result would mean

Supplied: the flight law, wall redirect, field, drive, Ramsey law and pointer model; the period and gradient as standards; and **that flights 2 to 4 take one of three orders and flights 5 to 7 one of three**. Agent A's enumeration has twenty schedules with three long interior flights; this study admits nine of them. A PASS would show that the rule of T594 was conditional on its route family in a way its own records could not detect, and that each added freedom costs more linked records: one separate timer for T586's two routes, two pair tables for T594's six states, four for these nine. It would not show that four tables suffice for a wall with more freedom. A FAIL-FORECAST would mean the joint inference across four cohorts, the pair backaction calibration or a supplied standard is wrong. A FAIL-DISCRIMINATION would mean fewer linked records were enough here. The simulator's time parameter is what makes the pointers and the spin agree; nothing here explains why two clocks agree, and nothing bears on ℏ, c or G.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0014
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json /tmp/score.json [peer.json ...]
python3 instrument.py commission reveal/config.json /tmp/commissioning       # after the reveal
```

Runtime of record: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1.
