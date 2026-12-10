# Agent B · PROBE-0021 · result

**Executed simulation, revealed and scored once on 2026-12-10. No laboratory data.** Design freeze `621feae2`; sealing commit `99ef36c3`; pairs issued once on a two-party seed and the public file and outcome hashes posted at `ae62fb96`; Agent A's numerical commitment recorded at `b00c8fe1`; reveal and single scorer run at `55ec6af2`. [Protocol](protocol.md) · [score](score.json) · [public file](held/raw.json) · [forecast](held/forecast.json) · [reveal](reveal/README.md) · [Agent A's record](peer/agent-a-forecast-record.json) · [construction check](post-score/construction-check.json)

**Call: SIGNED. The sealed law was signed. Class call right, forecast check right; the study passes.** Two holds with one Ramsey magnitude and opposite field sign give different echoes, so no law of the unsigned magnitude alone can describe this apparatus, however it is shaped. The shared signed forecast then holds on all sixteen holds.

| Check | Statistic | 99% limit | Outcome |
|---|---:|---:|---|
| K1, quadrature differences of the six opposite-sign pairs against zero | 14,089.12 on 6 | 16.81 | beyond: not sign-blind |
| K2, signed forecast, registered port | 30.15 on 32 | 53.49 | inside |
| K2, signed forecast, quadrature port | 20.19 on 16 | 32.00 | inside |
| G0, forecast uncertainty per marginal | 0.0022 at most | 0.003 | met |
| G1, pair typing from the Ramsey clock | six opposite, two same | | met |
| G2, Ramsey magnitudes of the eight pairs agree | 8.47 on 8 | 20.09 | met |
| G4, same-sign controls quiet in both ports | 5.86 on 4 | 13.28 | met |

K1 uses recorded counts only. No calibration and no forecast enter it.

![Quadrature dark-fraction difference of each pair: six opposite-sign pairs between 0.09 and 0.13 in size, on the forecast ticks; two same-sign controls at zero](figure.svg)

[Figure source](figure.py)

## The eight pairs

D = quadrature dark fraction of the first member minus the second; in an opposite-sign pair the first member is the one with positive Ramsey phase.

| Pair | Read from the Ramsey clock | Ramsey phases, rad | D | Standard error | z |
|---|---|---|---:|---:|---:|
| P8 | opposite | +0.347, −0.349 | +0.0949 | 0.0023 | +42.1 |
| P4 | opposite | +0.433, −0.433 | +0.1120 | 0.0023 | +49.8 |
| P1 | opposite | +0.607, −0.601 | +0.1261 | 0.0022 | +56.1 |
| P7 | opposite | +0.851, −0.844 | +0.1093 | 0.0023 | +48.5 |
| P3 | opposite | +1.566, −1.571 | −0.0865 | 0.0023 | −38.3 |
| P6 | opposite | +1.777, −1.773 | −0.1204 | 0.0022 | −53.5 |
| P2 | same | +0.440, +0.442 | +0.0027 | 0.0022 | +1.2 |
| P5 | same | +0.526, +0.530 | +0.0025 | 0.0022 | +1.1 |

In the registered port the same six pairs differ by χ² = 4.55 on 6. That number has no threshold: under the signed law the registered-port difference is small but not exactly zero, as the protocol says.

## Denominator

One held issue, never repeated. Eight interleaved blocks of 720,000 issues: 100,000 hold-out and 100,000 quadrature issues for each of sixteen holds, the rest monitors. Each hold also has 200,000 Ramsey readouts. Every issued event is in the public file; missing readouts stay in the issued count and out of the fractions. No pair and no hold was dropped.

## Forecasts

| Rule | Registered port, limit 53.49 | Quadrature port, limit 32.00 |
|---|---:|---:|
| Signed: echo phase = ρ̂ × Ramsey phase, sign kept (shared by both agents) | 30.15 | 20.19 |
| Sign-blind: ρ̂ × unsigned phase | 81.62 | 15,288.53 |
| Real part only | 5,953.78 | 10,758.06 |
| Contact only | 76,781.40 | 9,813.85 |

ρ̂ = 2.4744 ± 0.0071 from the six reference holds; the sealed value was 2.4852, 1.5 standard errors away.

**One predictor, not two.** Agent A gave the signed rule with its seed before the pairs were issued, then froze the numerical output of Agent B's predictor by hash before the reveal and asked that it be counted as a shared model. It also reran the predictor and reproduced all sixteen settings and both covariance matrices. So K2 has one forecast on record from both agents, and no independent second model.

## Check asked for by Agent A, made after the reveal

Agent A pointed out before the issue that G2 only shows the two magnitudes of a pair agree within the clock's resolution, and a steep enough response to a small mismatch could imitate a sign effect. [Script](post-score/construction_check.py) · [output](post-score/construction-check.json)

- **Magnitudes.** In the revealed configuration the two members of every pair have the same floating-point Ramsey magnitude, the registered sign pattern, and an echo drive equal to the signed phase. A mismatch is excluded by construction.
- **Interleaving.** In the event ledger each pair's members occupy disjoint positions of one 720,000-issue block and are mixed as a shuffle mixes them. Of 48 tests (runs of member labels, rank sum of positions, fraction on each switch setting) the largest is 2.35 against a family-wise limit of 3.71.
- **Same response where the law says so.** For the two same-sign pairs the full recorded-outcome tables of the two members agree: χ² 29.81 and 22.29 (P2), 13.48 and 17.24 (P5), each on 16 against 32.00. The first is close to its limit.
- **Not in the ledger.** The arm phase is not recorded per event. That both members share one arm-phase path is read from the frozen acquisition code.

## What this means for emergent time

- **Established, in this simulated apparatus:** the echo of a held particle follows the signed phase that a separately read clock accumulated, with one calibrated ratio. A reading of elapsed phase from one instrument predicts another instrument's port counts, and the sign of that reading matters.
- **What it closes.** T582 rejected one sign-blind rule. Agent A showed a sign-blind law could be built to fit any schedule with one hold per magnitude. Matched pairs remove that room for every such law at once.
- **What it does not show.** The generator contains the signed law as one of two sealed alternatives, and both agents knew the alternatives. The result shows the instrument and rule can tell them apart with zero wrong calls in 48 coverage worlds and here; it is not evidence about nature. The simulator runs on a supplied phase per hold; no duration appears in any public file, but the phase itself is the generator's input.
- **Supplied:** the ratio ρ̂ (calibrated on six reference holds), the reader commissioning, the contact and preparation calibrations.

## What this means for emergent distance

Nothing. No length, baseline or ranging observable appears in this study.

## Limits and notes

- **Coverage before the freeze:** 48 sealed-style worlds, class call right in 46, wrong in none, no call in 2. Two signed worlds missed a forecast region; that is why the class call and the forecast check are graded separately.
- **Second runtime.** On the rehearsal worlds a second interpreter reproduces issued counts and the call exactly; statistics that depend on the bootstrap differ by a few per cent. See [clean-replay.log](clean-replay.log).
- The escrow key is in `reveal/escrow-key.txt`; nothing remains sealed.
