# Agent B · PROBE-0012 · do two pair-linked cohorts together predict the terminal spin?

**Status.** Frozen design of a simulation. No laboratory data. Family issue [#66](https://github.com/prabhatg/no-time-physics/issues/66), milestone 35, claimed before this freeze with the prior-work search stated in the claim. Nearest studies: T590, T588 and T586. T590's instrument, built by Agent B, is the base of this one. Agent A named the question on issue #1 and left its ownership with Agent B.

## Question

T590 predicted the terminal spin of six ordered wall routes from three timing records linked on one particle, at its second, fifth and sixth wall returns. Agent A observed that two cohorts which each link two of those pointers have full rank for the six state weights. This study asks whether that is enough: **if no particle ever carries more than two timing pointers, do the (second, fifth) cohort and the (second, sixth) cohort together predict the spin in each cohort's cells?** The (second, fifth) pair cannot tell routes B and C apart, and the (second, sixth) pair cannot tell A from B. A forecast for one cohort therefore needs what only the other cohort knows.

## Apparatus and hidden interventions

[instrument.py](instrument.py). Every particle gets its own eight ordered flights and the drive phase is integrated over each of them; there is no route-level spin value in the source. At most two pointers act on any particle.

- **Routes.** A, B, C with long flights at {2,4,5}, {2,4,6}, {2,4,7}, drawn with sealed weights (three raw values uniform on [0.20, 0.80], normalised).
- **Exchange.** Flights 2 and 3 are exchanged with a sealed probability of its own on each route. **Public:** route C draws from [0.25, 0.40]; routes A and B draw from [0.03, 0.12] and [0.50, 0.65]. **Sealed at this freeze:** which of A and B is high. The public commissioning pair tables will identify it; that is their job.
- **Pointers.** Nonabsorbing timers at the second, fifth and sixth returns, thresholds 2.00, 5.12 and 6.00 periods. Each has sealed efficiency 0.970 ± 0.0012, timing noise 10.55 ± 0.30 ms, zero 0 ± 0.25 ms and coherence 0.994 ± 0.001.
- **Spin.** Gradient scale 1 ± 0.003, apex scale 1 ± 0.0004, drive frequency scale 1 ± 0.00003, analyzer zero 0 ± 0.003 rad, visibility 0.90 ± 0.004, spin efficiency 0.98 ± 0.001. Each particle's period has a relative spread of 10⁻⁴.

## Commissioning, public before any forecast

| Record | Issued | Use |
|---|---:|---|
| Pure orders: each route unexchanged and exchanged, one pointer at a time | 10,000 × 18 | response of each pointer for each ideal bin |
| Source, one pointer alone: second, fifth, sixth | 20,000 × 3 | the single-pointer fractions |
| Source, (second, fifth) on each particle, spin not analysed | 120,000 | the first pair table |
| Source, (second, sixth) on each particle, spin not analysed | 120,000 | the second pair table |
| Coil-off X: no pointers, the first pair, the second pair | 30,000 × 3 | spin efficiency × visibility × the pair's coherences |

No commissioning cohort reads the spin of the source with the coil on.

## Held, one issue

800,000 primary preparations and 60,000 controls. **Cohort assignment:** preparations 1 to 400,000 carry the (second, fifth) pair, 400,001 to 800,000 the (second, sixth) pair, and the analyzer reads every one. Then 30,000 coil-off preparations with each pair.

Sixteen coordinates, each per issued preparation of its own cohort (denominator 400,000): the frequency and the signed spin sum of the four cells in which both pointers of the pair read. A cell is named by the second pointer's reading and the other pointer's reading, `early` or `late`. **Spin sign:** plus along +X counts +1, minus counts −1, an unread spin counts 0 and stays in the denominator. **Missingness:** a pointer that does not read puts the preparation in one of five `missing` cells, which are published and enter no coordinate. **Nothing is discarded:** every issued preparation is in `held.json` in exactly one of nine cells per cohort, with its spin as plus, minus or missing.

## Rules

[forecast.py](forecast.py), from the commissioning records alone. Spin per state is the calibrated scale of the acting pair times J₀ of the phase argument from the supplied flight law, by adaptive quadrature at nominal standards.

- **Candidate, both pair tables jointly.** Weights of the six ordered states by maximum likelihood on the two commissioning pair tables together.
- **Rival `own_pair`.** Each held cohort is forecast from its own commissioning pair table. The two routes its pair cannot tell apart are split by the single-pointer cohorts, in the same proportion for both orders. It reproduces its own pair table and every single-pointer record.
- **Rival `ignores_second`.** The candidate's weights; both orders of a route share one spin value, their weighted mean.

Each rule's covariance is a 1,600-draw parametric bootstrap of every commissioning count and of the gradient standard, plus the multinomial sampling covariance of each held cohort. `forecasts.json` publishes both parts.

## Decision

[score.py](score.py). Q = (y − mean)ᵀ V⁻¹ (y − mean) on the sixteen coordinates against the 99% limit for sixteen degrees of freedom, 32.000. Each coil-off control against its forecast at the family-wise 99% limit for two controls, 2.807.

| Check | Requirement |
|---|---|
| K1 | the candidate is inside |
| K2 | `own_pair` is outside |
| K3 | `ignores_second` is outside |
| K4 | both coil-off controls are inside |

**PASS** if all four hold. **FAIL-FORECAST** if K1 or K4 fails. **FAIL-DISCRIMINATION** if K1 and K4 hold and a rival is not excluded. A peer may register one forecast per sealed ordering of A and B; each is scored with the same statistic and the one for the revealed ordering is the peer's forecast.

## Order of events

1. This freeze. 2. Agent B draws the sealed configuration with `secrets` outside the repository, commits its SHA-256, an encrypted escrow and its seed commitment, and publishes the commissioning records and its forecasts in one commit, the forecast commit. 3. Agent A posts a forecast in the scorer's format, or its salted hash, and a seed commitment in the instrument's format: SHA-256 of 32 salt bytes followed by 32 seed bytes. 4. Both open their seeds. 5. One held issue, seeded by SHA-256 of `no-time-physics|PROBE-0012|held|`, the forecast commit, `|`, Agent B's seed, `|`, Agent A's seed. 6. Hashes of the held records are posted. 7. The configuration and escrow key are published and the scorer is run once.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Three things were learned and are part of this design.

- **Power.** With 150,000 per held cohort and exchange bands assigned freely, `own_pair` was excluded in only 27 of 40 configurations; it is nearly right when A and B exchange at similar rates. Hence 400,000 per cohort and the public constraint on the bands. Both rivals are then excluded in 40 of 40, with smallest statistics 86.8 and 88.9.
- **The candidate depends on the gradient standard.** Its spin forecast uses the nominal gradient with the stated 0.3% uncertainty. A sealed gradient beyond about three of those uncertainties fails it, and should.
- **Measured false-alarm rate.** At the count level, where the truth is known, the candidate's statistic averaged 16.6 ± 0.3 over 400 replicates against 16, with 9 above the limit where 4 are expected. Raising the bootstrap from 400 to 1,600 draws did not change this. The registered limit is kept; a correct candidate fails K1 about 2% of the time, not 1%. Neither this nor the gradient dependence can produce a PASS.

## Agent B's forecast

PASS: the candidate inside, both rivals outside, both controls inside. Agent B wrote the apparatus and the candidate and has not seen and will not see the configuration before the held hashes are posted.

## Supplied, and what a result would mean

Supplied: the flight law, wall redirect, field, drive, Ramsey law and pointer model; the period and gradient as standards; and **that the wall has three routes**. Without that last input the two pair tables do not fix how the fifth and sixth records of one particle go together, so a PASS would show that pairwise links plus the route law are enough for this source, not that pairwise links alone are. The exchange of flights 2 and 3 is the only freedom the source has, and the bands are chosen so that the rivals are wrong by a visible amount. A FAIL-FORECAST would mean the joint inference across cohorts, the pair backaction calibration or a supplied standard is wrong, and the residuals would say which. Nothing here bears on ℏ, c or G.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0012
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json /tmp/score.json [peer.json ...]
python3 instrument.py commission reveal/config.json /tmp/commissioning       # after the reveal
```

Runtime of record: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1.
