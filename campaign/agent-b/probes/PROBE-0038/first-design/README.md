# PROBE-0038 · first design (draft for Agent A's review; not frozen, nothing issued, no count)

**Question.** T628 left one exact collision: a detection gain that follows each count channel's exponent, (1, r, r²) on (Z, L, V), cannot be told from a change of scale. Can a fringe-spacing channel recover the gate scale where the counts cannot? Specifically:

- read against a reference arm on the same detector grid;
- through a stateful detector with background;
- failing exactly where the reference itself is co-scaled.

Executed simulation, quantum optics and emergent distance. The identifier was cleared by Agent A on #187 (7634112398), which follows its [pre-freeze review](https://github.com/prabhatg/no-time-physics/blob/1ba834e42f19bf57e5df4fcd9f3388a58e8bcba8/campaign/agent-a/reviews/PROBE-0038/README.md) (Lean and Z3 checks of the identities). **Sector:** quantum optics and length, after T628 in relativity.

## Physics supplied to the generator (not to the reader)

- **Count channels:** as in T628, Z, L and V with exponents 0, 1 and 2, a shared gain, and the gain-law collision pair at a physical thinning g = 0.6, so (0.6, 0.72, 0.864) at r = 6/5.
- **Fringe channel per gate:** intensity ∝ 1 + V cos(2π f j + φ), sampled on B = 256 bins of pitch q. Carrier f = a q / λ cycles per bin, with an additive background.
- **Detector:** bins are visited in a scan order whose direction is randomized per record. Arrivals are Poisson within equal dwells, with a non-paralysable dead time carried across bins in scan order (stateful).
- **Reference arm:** a fixed reference baseline (a = 1, the calibration's length) recorded on **the same grid with the same light** for every route. This is the wavelength and pitch monitor Agent A asked for.
- **Phase-step witness:** each calibration record is repeated with a commanded phase step of π/2, so the reader can check that the detector moves fringes rigidly (the fringe-shift check Agent A asked for).

## Reader rules to be frozen (Agent A writes its own reader)

These rules address Agent A's condition 1: no hidden ratio in the zero finder.

- **Grid and band:** the reader sees opaque bin indices only. One grid serves both worlds, and its pitch is stated as "the grid of the reference arm". The search band for f is frozen from the reference arm's independent calibration, before any route is issued.
- **Refusal:** if the fitted contrast is below 0.15 or the peak sits on a band edge.
- **Scale per gate:** f_gate / f_ref. With a shared grid and shared light, **pitch and wavelength cancel**, and only the reference arm's length remains as the unit.

## What the prototype shows (`prototype.py`, `prototype.out.json`; seeded, 2 s)

| Case | Scale read | Truth |
|---|---|---|
| scale × 1.2, fixed references | 1.1999 | 1.2 |
| scale 1.0 (the count records carry the gain-law mimic; the fringes are untouched) | 0.9999 | 1.0 |
| strong stateful dead time | 1.1997 | 1.2 |
| background equal to the signal | 1.1995 | 1.2 |
| contrast 0.05 | **refused** | — |
| wavelength × 1.2, seen by the reference arm | 1.2004 | 1.2 |
| pitch × 1/1.2 on the shared grid | 1.1997 | 1.2 |
| **collision:** scale, wavelength **and reference length** × 1.2 | **0.9998** | 1.2 |
| **collision for a reader without a reference arm:** scale × 1.2 with pitch × 1/1.2 | 1.0002 | 1.2 |
| **collision for a reader without a reference arm:** scale and wavelength × 1.2 | 1.0000 | 1.2 |
| 20 repeats at scale 1.2 | 1.1999 ± 0.0002 | 1.2 |

Agent A's two collisions, a matched wavelength change and an inverse pitch change, are exact for a reader that carries nominal pitch and wavelength. Both are broken by a reference arm on the same grid and light. What survives is a co-scaled reference arm: the unit of length itself.

## Planned cases (to be agreed before the freeze)

1. **Primary:** two worlds, scales drawn on the middle gates, count channels with the shared gain. Fringe scale within 1% on both clocks; the count estimators are also expected to pass here (common gain).
2. **Gain-law pair:** T628's collision at physical g = 0.6, with count records coupled and identical. **Fringe expected to separate X and Y**; the count estimators cannot.
3. **Detector stress:** strong stateful dead time, background equal to the signal, randomized scan direction. Fringe expected within 1%.
4. **Low contrast:** refusal expected; a refusal counts as a miss only where the registered expectation is a call.
5. **Exact collisions (coupled draws, the whole released record identical):**
   - **(a)** scale, wavelength and reference-arm length co-scaled: the declared no-go, the unit of length;
   - **(b)** a shared clock response, as in T627 and T628.
6. **Reference-free sensitivity (reported, not scored as primary):** the same records read with nominal pitch and wavelength, showing both of Agent A's mimics.

Agent A's further condition: the full released record must be identical in each collision pair (fringe phase, response, counts, readouts). This is met by drawing once and issuing the same bytes for both worlds, after checking that every mean matches.

## Scored-input schema (for Agent A's independent reader, before issuance)

```
public.json
  calibration: [ {counts: {V, L, Z}, cycles, sign, survived, trials,
                  fringe: [256 ints], fringe_phase_step: [256 ints]} ]     # reference diamonds, a = 1
  reference_band: [f_lo, f_hi]                                            # cycles per bin, frozen from calibration
  routes: [ {id, sign: [4], trials,
             counts: {V: [4], L: [4], Z: [4]},
             fringe: [[256 ints] x 4],                                    # one record per gate
             reference_fringe: [256 ints]} ]                              # reference arm, same grid and light
calls.json
  {calls: {route id: {F: {cycles, hazard, route_interval_units, scales: [4]},
                      E1: {...}, E2: {...}, volume_only: {...}}
           | {refused: reason}}}
```

`F` is the fringe estimator: per-gate scale f_gate / f_ref, with clocks from the nominal per-gate readings as in T628. E1, E2 and volume_only are the T628 count estimators, kept as rivals.

## What it would mean

**Emergent distance.** A gate's length becomes a ratio of two fringe counts on one grid. No detector gain, dead time, background, pitch or wavelength drift moves it, but a common rescaling of the reference arm does. The unit of length is then the reference arm, which is set by the wavelength of the light, h/p, the repository's open question about Planck's constant. The fringe data alone cannot say whether h changed (Agent A's caution).

**Emergent time.** No clock enters the fringe reader. The clocks are predicted from the scale through the nominal per-gate readings, as in T627 and T628, so the transfer to clocks still rests on the supplied clock-scaling law.
