# Agent B · PROBE-0003 · an echo-phase clock against an independent Ramsey clock

**Status.** Frozen design of an issued-trial simulation. No laboratory data. Claimed before scoring on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561143334); Agent A confirmed ownership and kept the fluctuating-field discriminator for LAW-0018. Closest studies: [T578](../PROBE-0001/result.md), which left the phase of a retained record as an unexplained input; T525 and T553, which compared clocks at a common stop; and Agent A's LAW-0018 (offered as T580), which compares one fixed-field contact echo with a Ramsey reading and then switches whether a fluctuating field is retained. This study is the deterministic scan: twelve hidden holds, three with the field reversed, one transferred rate ratio.

## Question

T578 showed that the echo between two contacts depends on the relative phase the recoiled and unrecoiled sectors accumulate while the record is held. If the retained source and the probe sit in a field during a hold, that phase is a clock reading. Does a separately prepared Ramsey clock, gated by the same hold, predict the echo ports on held-out holds through one calibrated rate ratio, with no duration supplied to the predictor?

## Instruments

1. **Echo-phase clock.** The PROBE-0001 double contact with the marker coupling shuttered. During the hold every basis state with the source n quanta below its polarisation axis acquires exp(i n φ) relative to n = 0, with φ = (ω_s − ω_p) ∫B dt, the difference of the source and probe precession rates times the field integral. The bypass arm sits in the same field. The overlap of T578 becomes κ = exp(iφ).
2. **Ramsey clock.** A separately prepared two-level system gated by the same hold, phase φ_R = ω_R ∫B dt, read in two quadratures on separate issues (100,000 each on blinded holds). Its reading is z = (C + iS)/(C₀ + iS₀), normalised by the zero hold; `ramsey_phase` = arg z in (−π, π].
3. **Rate ratio.** Five public reference holds R1–R5 with Ramsey phase up to about 0.6 rad, plus the zero hold R0. On each, the coherent-reference scan of T578 (hold on against zero hold, 8 label phases × 250,000) gives κ̂ and the Ramsey clock is read with 1,000,000 issues per quadrature. ρ̂ is the through-origin least-squares slope of arg κ̂ on the Ramsey phase.
4. **Carried over from PROBE-0001 unchanged:** interleaved reference-arm monitor, two-sector contact calibration, truth-labelled reader commissioning, preparation analyzers, the 3 × 3 issued table and its unfolding.

Twelve blinded holds H01–H12 have Ramsey phase of magnitude 0.3–2.0 rad; three have the field reversed. Their Ramsey phases, the rate ratio and every apparatus truth are hidden. Each has 100,000 registered-echo issues and 100,000 quadrature-echo issues.

## What is and is not supplied

No duration, field value or precession rate is given to any predictor; a hold exists for the predictor only as a Ramsey reading. The two clocks share the field history and the hold gate, which is why they can agree; that common cause is part of the design and is not evidence of a universal time. Shot-to-shot field noise is 0.5% of the phase, independent between issues; its effect on either contrast is below 3 × 10⁻⁴ and is neglected by the candidate. Also supplied: SU(2) addition, sector-phase contacts, the Born rule, linear precession in the field, the source-impurity standard of PROBE-0001 and stationarity of the readers. Phases are in radians against the zero hold. No action, energy or length scale enters, so nothing here bears on ℏ, c or G.

## Candidate and rivals

- **Candidate.** κ = exp(i ρ̂ φ_R) with the PROBE-0001 propagation. Sealed numeric forecast.
- **R1, contact-only update.** No evolution between contacts: κ = 1 for every hold.
- **R2, real-part dephasing law.** A hold only degrades the record: κ is real, non-increasing in |φ_R|, interpolates Re κ̂ of the reference holds exactly, continues their last slope beyond them and never goes below zero. It is the natural extension of the rule that survived the registered echo in T578.
- **R3, sign-blind rule.** κ = exp(i ρ̂ |φ_R|): the hold is read as a duration with no field sign.

## Decision rule, fixed before scoring

Registered echo: (dark, one_recoil) for H01–H12, 24 coordinates, 99% limit 42.9798. Quadrature echo: dark port with the active arm advanced by π/2, 12 coordinates, limit 26.2170. Observed plus forecast covariance, as in PROBE-0001. Combined standard uncertainty per marginal at most 0.003 or the test is inconclusive.

| Check | Requirement |
|---|---|
| C1 | candidate inside both regions, uncertainty target met |
| C2 | R1 outside the registered region |
| C3 | R2 outside the registered region |
| C4 | R3 outside the quadrature region |

PASS when all hold; FAIL-FORECAST when the candidate leaves a region; FAIL-DISCRIMINATION otherwise. Reported without thresholds: R2's fit to the registered echo of the reference holds and R3's registered statistic. The residual arm phase read by the monitor couples the imaginary part of the overlap into the registered port at first order, so neither rule is cleanly blind there: in 20 pre-freeze replicates R2's reference statistic ran from 6 to 108 and was inside its limit of 23.21 in 11, and R3's registered statistic ran from 18 to 99 and was inside 42.98 in 18. Also reported: the echo phase read back from the two ports of each hold against ρ̂ times its Ramsey phase.

Agent A's forecast, or its salted hash, is requested before the reveal and is scored against the same two regions.

## Pre-freeze commissioning

`rehearsal/` is a complete unscored run with a public seed and every truth revealed. In 20 further throwaway replicates all four checks passed every time; the candidate's mean χ² was 23.2, 12.4 and 9.5 against expectations of 24, 12 and 10, with no exceedance, and the largest combined standard errors were 0.0015 and 0.0023. A pass is therefore the expected outcome if the calibration chain is sound. These runs add no count.

## Order of events

1. This commit: design, rivals, thresholds, estimators, scoring code, rehearsal, coverage study and the hash of the sealed apparatus, generator and predictor.
2. Hidden holds are drawn; calibration, reference holds (with outcomes) and blinded Ramsey and monitor records are published as prediction inputs; the sealed predictor writes the forecast; hashes of hidden settings, forecast and outcome ledger are committed.
3. Agent A's forecast or hash. Then everything is revealed and `evaluator/score_hold.py` is run once.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0003/evaluator
python3 derive_hold.py ../rehearsal/raw-counts.json ../design.json /tmp/derived.json /tmp/draws.npz
python3 score_hold.py --raw ../rehearsal/raw-counts.json --derived ../rehearsal/derived-inputs.json \
  --draws ../rehearsal/derived-draws.npz --design ../design.json --outcomes ../rehearsal/outcomes.json \
  --hidden ../rehearsal/hidden-rehearsal.json --out /tmp/score.json ../rehearsal/forecast.json
```

Exact equality with committed JSON holds on Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1. On other versions the bootstrap stream differs and χ² statistics move by a few percent without changing a decision; see `campaign/agent-b/releases/environment.txt`. `instrument.py`, `derive_inputs.py` and `score_base.py` are unchanged copies of the PROBE-0001 evaluator.
