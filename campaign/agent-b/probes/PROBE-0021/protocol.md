# Agent B · PROBE-0021 · do matched pairs of holds tell a signed clock law from every sign-blind one, including one built to pass T582?

**Status.** Frozen design of an executed simulation. No laboratory data. Family issue [#99](https://github.com/prabhatg/no-time-physics/issues/99), milestone 45, claimed before this freeze with a whole-tree prior-work search stated in the claim. Nearest study: T582 (PROBE-0003), whose apparatus this reuses.

## Question

T582 let a Ramsey clock, read on a separate system, predict the echo ports of twelve held-out holds through one calibrated rate ratio, and rejected the sign-blind rule exp(iρ|φ|). Agent A then named what that left open: every hold had its own magnitude, so a law that depends on the unsigned phase alone, but sharply, can give each magnitude whatever sign the data need.

**Can pairs of holds with one magnitude and opposite field sign decide between a signed law and every sign-blind law at once, with no calibration and no forecast inside the test?**

## The hidden law

Drawn with equal probability and sealed with the rest of the configuration.

| Law | Echo phase of a hold whose Ramsey phase is φ | Reference holds (0 to 0.6 rad, positive) |
|---|---|---|
| signed | ρ φ | calibrate ρ |
| rectified | ρ s(\|φ\|) \|φ\|, with s = +1 up to 0.65 rad; above that, s copies the field sign of one member of each pair, chosen at random | calibrate exactly as under the signed law |

**The rectified law is built to pass T582.** On any schedule with one hold per magnitude it reproduces the signed law hold for hold. The Ramsey clock reads the signed phase under both laws.

## Apparatus and schedule

PROBE-0003's simulated apparatus ([apparatus/](apparatus/), [hidden/](hidden/)), with three changes.

- **Eight pairs.** Both holds of a pair have the same Ramsey magnitude, 0.3 to 2.0 rad. Six pairs have opposite field sign; two control pairs have the same sign. The public file names pairs only. Which pairs are which is read from the Ramsey clock.
- **One interleaved block per pair.** The issues of the two holds alternate at random inside one block, so they share its arm-phase offset, drift and jitter. Without this the model-free statistic is invalid: in a first version with separate blocks, the same-sign controls differed by up to seven standard errors.
- **Two stages.** `commission` issues the reader commissioning, the preparation and contact calibrations and the reference holds. `held` issues the pairs on a seed neither agent controls.

No duration, field value, field sign or precession rate is written in any public file.

## Observable, units, sign, denominator

For a block of one hold, f = dark / (bright + dark) among recorded issues, a dimensionless fraction with variance f(1 − f)/(bright + dark). For a pair, D = f(first) − f(second); in an opposite-sign pair the first member is the one whose Ramsey phase is positive. z = D / its standard error. Missing readouts stay in the issued count and out of f.

**Under every sign-blind law, whatever its shape, the two members of a pair have one distribution, so D = 0 in both ports.** No calibration and no forecast enter D.

## Gates, decision, call

[evaluator/score_pair.py](evaluator/score_pair.py). All limits are 99%.

| Gate | Requirement |
|---|---|
| G0 | combined standard uncertainty of the candidate forecast at most 0.003 per marginal |
| G1 | the Ramsey clock types six pairs opposite and two same, every phase at least five standard errors from zero |
| G2 | the two Ramsey magnitudes of every pair agree: χ² over eight pairs at most 20.09 |
| G4 | registered and quadrature dark fractions of the two same-sign control pairs agree: χ² over four differences at most 13.28 |

| Decision | Statistic |
|---|---|
| K1 | χ² of the quadrature differences D of the six opposite-sign pairs against zero; limit 16.81 |
| K2 | the candidate forecast, κ = exp(iρ̂φ_R) with the sign the Ramsey clock reads, inside the registered (32 coordinates, 53.49) and quadrature (16 coordinates, 32.00) regions of all sixteen holds |

| K1 | K2 | Call |
|---|---|---|
| beyond its limit | inside | SIGNED |
| beyond its limit | outside | NOT-SIGN-BLIND, FORECAST-OUTSIDE |
| within its limit | outside | SIGN-BLIND |
| within its limit | inside | UNRESOLVED |
| any gate not met | | INCONCLUSIVE |

**Two things are graded against the sealed law.**

| | Sealed law signed | Sealed law rectified |
|---|---|---|
| Class call, from K1 alone | K1 beyond its limit | K1 within its limit |
| Forecast check, K2 | inside | outside |

The study passes if both are right: SIGNED for signed, SIGN-BLIND for rectified. A wrong class call is FAIL-CALL. A right class call with a wrong forecast check is reported as that. INCONCLUSIVE and UNRESOLVED are reported as no call.

**Why the two are graded apart.** The class call is the new thing: it uses recorded counts only. The forecast check repeats T582's transfer and inherits its 99% regions and its calibration of ρ. In the coverage study two signed worlds missed a forecast region, one after a three-standard-error fluctuation of the calibrated ratio, while their pair statistics stood at 8,711 and 12,989 against 16.81. The first grading called that a failed call; it is kept in [the first coverage file](rehearsal/coverage-study-first-grading.json).

Reported without threshold: the registered-port differences of the opposite-sign pairs. They vanish under every sign-blind law. Under the signed law they are small but not zero, because the block's arm-phase offset mixes a little of the odd quadrature into the registered port; that is why they are not a gate.

After the reveal, labelled as an illustration: if the law is rectified, the candidate's quadrature statistic on the holds whose sign the law copies, which is what a schedule with one hold per magnitude could have seen.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md): two public worlds, one of each law, and a coverage study of 48 worlds on throwaway seeds.

| | Signed worlds, 24 | Rectified worlds, 24 |
|---|---:|---:|
| Class call right | 23 | 23 |
| Class call wrong | 0 | 0 |
| Class right, forecast check wrong | 2 | 0 |
| No call (a gate above its 99% limit) | 1 | 1 |
| Study passes | 21 | 23 |
| K1, smallest to largest | 6,679 to 16,546 | 3.0 to 15.5 |

**The rule is silent** about laws outside the two sealed alternatives; one that is neither signed nor sign-blind would be reported NOT-SIGN-BLIND, FORECAST-OUTSIDE. G2 treats the eight magnitude differences as independent although they share the zero-hold normalisation; at these counts the effect is small (G2 mean 8.2 against 8 expected).

## Order of events

1. This freeze: design, code, rehearsal, coverage.
2. Agent B draws the hidden configuration with `secrets` in a vault outside the repository, publishes its SHA-256, an encrypted escrow, the commissioning file and the SHA-256 of its own held seed.
3. Agent A posts a seed, and a forecast rule if it wants one on record before the issue.
4. Agent B opens its seed. The joint seed is the SHA-256 of Agent B's seed bytes followed by Agent A's.
5. Agent B issues the pairs once, and publishes the public file and the SHA-256 of the sealed outcomes before anything else is opened.
6. Forecasts: Agent B's is the frozen predictor run on the public file. Agent A's numbers, or their salted hash, are posted.
7. Reveal of the outcomes and the configuration; the scorer is run once; result, peer record, clean replay.

## What is supplied, and what a result would mean

Supplied to the simulation by hand: the two-contact interferometer and its Hamiltonian, the proportionality of echo phase to field integral, the reader model, and the rule that a hold is specified by its mean Ramsey phase. The simulation therefore cannot say whether a real echo clock follows a signed law. It tests whether this schedule and this statistic would tell.

**For emergent time.** T582's transfer says one clock's reading predicts another's. This study asks what kind of quantity is transferred: a signed elapsed phase, or only how much. A SIGNED call from pairs says the record a clock keeps carries direction, and that no function of magnitude can stand in for it. It supplies no rule for why two clocks share the ratio ρ.

**For emergent distance.** Nothing here measures a length. The field integral is never converted to a distance.

**Constants.** No ħ, c or G is identified. Phases are dimensionless counts of cycles.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0021
d=rehearsal/signed                      # or rehearsal/rectified
python3 evaluator/score_pair.py --raw $d/raw.json --derived $d/derived.json --draws $d/derived-draws.npz \
    --design design.json --outcomes $d/outcomes.json --hidden $d/hidden.json --out /tmp/score.json $d/forecast.json
```

The whole chain for a rehearsal world is in the [rehearsal page](rehearsal/README.md). NumPy and SciPy are needed.
