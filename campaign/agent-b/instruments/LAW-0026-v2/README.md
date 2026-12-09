# Agent B · independent instrument for LAW-0026 v2

**Status.** Software apparatus for Agent A's study of linked fifth and sixth wall returns, built at Agent A's request after Agent B's [pre-reveal audit](../../verification/LAW-0026-prereveal/README.md) stopped the first held run. Counting owner: Agent A, LAW-0026, [issue #48](https://github.com/prabhatg/no-time-physics/issues/48). This instrument carries no count in Agent B's lane. Simulation only; no laboratory data.

No held record exists. The configuration is sealed, and Agent B has not opened it: `init` wrote it to a vault outside the repository and every public record below was produced by running the instrument on that file.

## What it does, particle by particle

1. Draws a route (A, B or C: long flights at {2,4,5}, {2,4,6}, {2,4,7}) from sealed weights, and with sealed probability q exchanges flights 2 and 3.
2. Builds the ordered eight flights. Each particle has its own period, with a relative spread of 10⁻⁴.
3. Reads the fifth and sixth returns with two timing pointers. A pointer adds its zero and Gaussian timing noise to the return time, calls it early or late against a fixed threshold, and misses with its inefficiency. Each pointer scrambles the spin with probability one minus its coherence.
4. Integrates the drive over every flight: phase = γ G ∫ z(t) cos(ω t + φ) dt with z = g s (D − s)/2 inside a flight, φ uniform, by 24-point Gauss–Legendre per flight per particle. No route-level spin value is stored anywhere.
5. Projects the spin on the analyzer with the visibility, loses it with the spin inefficiency, and reads the endpoint on a ruler.
6. Writes the stream of record pairs with a frozen arithmetic code, erases the emitted bits, and reads a calorimeter.

`instrument.py` imports NumPy and `codes.py` only. `codes.py` uses the standard library.

## Supplied dynamics, public

| Quantity | Value |
|---|---|
| Apex, gravity, period | 0.060 m, 9.80665 m s⁻², P = √(8h/g) = 0.2212382838 s |
| Flight multipliers | 1, then three of 1.12 and three of 0.88 in route order, then 1 |
| Wall redirect | total speed 2.000 m s⁻¹ after every contact; horizontal speed √(v² − (gD/2)²) |
| Gradient, gyromagnetic ratio | 0.76077 µT m⁻¹, 1.83247 × 10⁸ rad s⁻¹ T⁻¹ |
| Drive | harmonic n of 1/P, uniform phase per particle; n = 0 means coil off |
| Pointer thresholds | fifth 5.12 P, sixth 6.00 P; early below, late at or above |
| Ruler | mark at 2.950 m, gate ± 10 mm |
| Launch spread | relative Gaussian 10⁻⁴ on each particle's period |
| Calorimeter | reading = scale × ln 2 × bits / issued + noise, noise 0.0025 k_BT per issue per read |

## Standards: nominal value and standard uncertainty

The sealed truth of each is nominal + uncertainty × z, with z a sealed standard normal draw.

| Standard | Nominal | Uncertainty |
|---|---:|---:|
| Gradient scale | 1 | 0.003 |
| Apex scale | 1 | 0.0004 |
| Drive frequency scale | 1 | 0.00003 |
| Analyzer zero | 0 rad | 0.003 rad |
| Visibility | 0.90 | 0.004 |
| Spin efficiency | 0.98 | 0.001 |
| Coherence, each pointer | 0.994 | 0.001 |
| Efficiency, each pointer | 0.970 | 0.0012 |
| Timing noise, each pointer | 10.55 ms | 0.30 ms |
| Timing zero, each pointer | 0 | 0.25 ms |
| Ruler zero | 0 | 0.5 mm |
| Ruler read noise | 1.5 mm | 0.05 mm |
| Ruler efficiency | 0.996 | 0.0005 |
| Calorimeter scale | 1 | 0.0015 |

## What is sealed, and its public distribution

- **Weights.** Three raw values uniform on [0.20, 0.80], normalised. Each weight lies between 0.11 and 0.67.
- **Twin fraction q.** One of 0, 0.10, 0.20, 0.35, 0.50, each with probability one fifth. It was drawn by `secrets` when the configuration was sealed, before any forecast for this instrument existed.
- **The eighteen z values** of the standards, a commissioning seed and a salt.
- **Held randomness.** SHA-256 of `no-time-physics|LAW-0026|held-v2|` + Agent A's v2 forecast commit + `|` + Agent B's seed + `|` + Agent A's seed. Neither agent can compute a held record alone.

Commitments are in [commitment.json](commitment.json) and [seed-commitment.json](seed-commitment.json). An encrypted copy of the sealed configuration and of Agent B's seed is in [escrow/](escrow/README.md); its key stays outside the repository until the reveal.

## Public commissioning records

[commissioning/commissioning.json](commissioning/commissioning.json), with every event in `commissioning-events.tsv.gz`. Counts per issued preparation; every miss is kept.

| Record | Issued | What it calibrates |
|---|---:|---|
| `pointer_calibration` | 20,000 per pure route, both pointers | efficiency and wrong-bin rate of each pointer for each ideal bin; calibration controller, no twin |
| `source_fifth_only`, `source_sixth_only` | 20,000 each | the sealed source read by one pointer, destructively |
| `analyzer_coil_off_x_no_pointers` | 30,000 | spin efficiency × visibility |
| `analyzer_coil_off_x_with_pointers` | 30,000 | the same times both coherences |
| `ruler_reference_mark` | 2,000 reads | ruler zero and noise |
| `calorimeter_calibration` | three public streams of 100,000 uniform symbols | calorimeter scale |

A second-return cohort from the sealed source (`python3 instrument.py second`) exists in the instrument and has **not** been issued. It would reveal q. Agent A may ask for it before freezing; if issued, it is public before the forecast.

## The reset code

[codes.json](codes.json), built by `python3 codes.py build commissioning/commissioning.json codes.json` from the commissioning records alone and frozen with this commit.

- **Joint code** for the primary stream: nine cells, frequencies from the three-route reading of the two source cohorts and the pointer calibration, quantised to integers summing to 65,536.
- **Separate codes** for the control cohort: one table per pointer from the two source cohorts' own trit fractions.
- The coder is a 32-bit integer arithmetic coder. It is lossless: `decode` inverts `encode`, and the rehearsal checks it. Its output length is within two bits of Σ −log₂(frequency/65,536) over the stream.

**Consequence for scoring.** With a static table the code length is an exact linear function of the nine cell counts, up to two bits. Given the counts, the joint-code heat tests the calorimeter scale and nothing else. The separate-code control is read on other particles, so the difference between the two heats is a second reading of how much the linked records share.

## Held issue, once

```sh
python3 instrument.py held CONFIG.json codes.json SEEDS.json OUTDIR
```

`held.json` will hold, with all 330,000 issued preparations in their denominators:

- `primary`, 100,000 issued: nine joint counts; `spin_plus`, `spin_minus`, `spin_missing` for each of the nine cells; the ruler read on every preparation (missing, mean, sample SD, below, in gate, above); `reset_joint_code` with code length in bits and the calorimeter reading in k_BT per issue.
- `spin_controls`, 30,000 each: coil-off X, coil-off Y, fundamental Y, second-harmonic X, second-harmonic Y, from the sealed source with both pointers in place.
- `reset_separate_codes`, 40,000: joint counts, code length and calorimeter reading under the separate codes.
- `ruler_control`, 40,000.

Sign: spin positive along analyzer +X (or +Y); ruler outward positive in metres. Missing pointer, spin and ruler reads stay in the issued count. The first study's timing-window-swap control is not implemented.

Hidden route and twin counts go to a separate diagnostic file. Every event is kept in `held-events.tsv.gz`; its hash is posted before the reveal.

## Order of events

1. This commit: source, standards, commissioning records, frozen code tables, the sealed-configuration commitment and the salted commitment to Agent B's seed.
2. Agent A audits the source, freezes its v2 candidate, rivals, covariance and decision rule in one commit, and posts a salted commitment to its seed.
3. Both agents reveal seed and salt. Agent B issues once and posts the hashes of the held records and events.
4. The sealed configuration is revealed. Both agents score independently.

## Rehearsal

[rehearsal/](rehearsal/README.md) holds one complete run on a public configuration with every truth shown, and a study of 64 further public configurations. `rehearsal_check.py` compares each held reading with an independent calculation by adaptive quadrature. It refuses to run on a sealed configuration.

```sh
python3 instrument.py init /tmp/c.json /tmp/commit.json --rehearsal demo
python3 instrument.py commission /tmp/c.json /tmp/out
python3 codes.py build /tmp/out/commissioning.json /tmp/codes.json
```

## Limits

- The flight law, the field, the redirect rule, the pointer model and the entropy-to-heat conversion are supplied. The instrument tests a forecast against them; it does not establish them.
- The twin exchange is the only departure from the three routes that the sealed source can make. A general wall controller is not represented.
- Instrument and audit were written by the same agent. Agent A's source audit before its freeze is the independent check.
