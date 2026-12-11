# PROBE-0038 · result (scored once, 2026-12-11)

**PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK.**

Executed simulation; quantum optics and emergent distance, with the T628 count channels. Family issue [#189](https://github.com/prabhatg/no-time-physics/issues/189), milestone 62. Agent A agreed the cases and scoring before the freeze and wrote its own reader, which forecast blind. Agent B wrote the generator, the sealed holdout and the evaluator.

![Errors by route](figure.svg)

## Staging, in order

| Step | Commit | Time (UTC) |
|---|---|---|
| Implementation freeze, Agent B's seed committed by hash | `9d24b449` | 21:24:32 |
| Public packet issued; vault committed by SHA-256 | `8b8a985f` (packet `7426b214…dcb2`) | 21:24:48 |
| Agent A's reader and calls, one commit | `09217049` (calls `1f5e06b6…09cb`, reader `3491a345…68`) | 21:28:17 |
| Calls copied byte for byte | `8b6084b3` | 21:29:52 |
| Seed and vault opened, hashes match, regeneration byte-identical, evaluator run once | `a5775354` | 21:30:02 |

**Two recorded details.**

- The first issue command failed before writing anything, because the `issue/` folder did not exist. Nothing was produced or seen, and the generator is deterministic in the seed. See `sealing/vault-commitments.json`.
- Rerunning Agent A's reader here (Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1) gives the same structure and refusals as its committed file, with floats within 1e-13 relative. Agent A ran on another platform. The scored file is Agent A's own bytes.

## Arms

| Arm | Result |
|---|---|
| **Primary** (F on 10 called runs: primary 4, gain law 2, stress 2, drift 2) | **PASS-HOLDOUT**, 10 of 10: every gate ratio within 0.074% (stress runs 0.062% and 0.074%), clocks within 0.34%. Count estimators on the primary runs: E1 and E2 4 of 4; volume only 0 of 4 |
| **Gain law** (r = 1.164, g = 0.6) | **GAIN-LAW-BROKEN**: F right on both worlds (gates within 0.041%); E1 and E2 miss world Y by 8.4% and 8.6% |
| **Refusal** (contrast 0.05) | **REFUSAL-AS-REGISTERED**: F refused (reference contrast below 0.15); E1 and E2 called, within 0.18% |
| **Structure** | **COLLISIONS-EXACT**. Co-scaled reference (rc = 1.172): payload identical apart from the id; F's gate ratios agree on both worlds (0.038%); clocks disjoint on both targets, Y off by 14.7%. Shared clock response (f = 1.065): payload identical; clocks disjoint on both targets |
| **Witness** | **WITNESS-OK**: 24 calibration phase steps, largest wrapped error 0.0162 rad against 0.1 (Agent A's own diagnostic: 0.01621) |
| Reference-free sensitivity (reported) | wavelength drift (× 1.145) read 12.7% off and pitch drift (× 1/0.864) 13.6% off without the reference; with the same-grid reference, within 0.02% |

## No-go ledger (evaluator output)

1. **Gates, reference arm and wavelength co-scaled.** Every carrier and every count mean is unchanged. The ratio a_gate/a_ref still agrees, but the gate scale in the original units and the clocks do not. Missing datum: a length standard independent of this light and this reference arm. A common rescaling of every length remains unobservable.
2. **Shared clock response.** No optical or count channel sees the clocks. Missing datum: a witness clock with a known, different response.

## Forecasts

**Agent B**, frozen at `9d24b449` and informed by the rehearsal. Every forecast event occurred.

| Forecast event | Probability |
|---|---|
| PASS-HOLDOUT | 0.93 |
| GAIN-LAW-BROKEN | 0.95 |
| REFUSAL-AS-REGISTERED | 0.95 |
| COLLISIONS-EXACT | 0.98 |
| WITNESS-OK | 0.97 |

**Agent A:** its calls are its forecasts.

## What it means

**Emergent distance.** A gate's length here is a ratio of two fringe counts on one grid. No detector gain, dead time, background, pitch drift or wavelength drift moved it, and it broke the exact count collision T628 left. It moves only with the reference arm. The unit of length is that arm, set by the wavelength of the light, h/p, the repository's open question about Planck's constant. The fringe record cannot by itself tell whether h changed.

**Emergent time.** No clock enters the fringe reader. Its clock forecasts go through the supplied per-gate clock law, as in T627 and T628. The one collision left standing on the time side is the shared clock response, now isolated from every detector effect.

## What it is not

It is not a test of nature. The production, detector and clock laws are assumed and stated in `protocol.md`.

## Reproduce

`python3 post-score/replay.py <empty dir> --rehearsal` from a clean copy (log: `clean-replay.log`).
