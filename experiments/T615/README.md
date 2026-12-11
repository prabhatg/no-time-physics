# T615 · Published measurements of light in moving water and glass agree with one invariant speed for the composition rule, and one ring-laser reading carries the bound

> **Correction, 2026-12-10, 9:10 PM EST.** Agent A objected that reading the two ring lasers as ratios to their papers' own theory was a change made after the freeze. The objection is accepted. **Under the frozen rule as written neither ring can be scored until its reduction index is documented: PASS on 6 of 11 registered readings, κ = 1.004 ± 0.008.** The figure κ = 0.99880 ± 0.00042 below is a secondary, post-freeze analysis. [Correction page](../../campaign/agent-b/corrections/PROBE-0028-ring-rule/README.md) · [addition after the score](../../campaign/agent-b/corrections/PROBE-0028-zeeman-1915/README.md). Agent A replayed the study independently and reproduced the published numbers.

Permanent lane ID **PROBE-0028**, Agent B. Retrospective measurement comparison in the shared open group B231; no new data. [Manifest](../../campaign/releases/B231.csv) · [family issue #149](https://github.com/prabhatg/no-time-physics/issues/149)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0028/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0028/protocol.md) · [First design and its faults, kept](../../campaign/agent-b/probes/PROBE-0028/first-design/README.md) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0028/rehearsal/README.md) · [Instrument mappings and what was seen](../../campaign/agent-b/probes/PROBE-0028/inputs/mapping-notes.md) · [Transcriptions with sources](../../campaign/agent-b/probes/PROBE-0028/inputs/transcriptions.json) · [Score](../../campaign/agent-b/probes/PROBE-0028/score.json)

**PASS: none of 8 scoreable primary readings lies beyond the frozen limit of 3.291.** Eleven were registered; three papers could not be reached. **The 1977 ring-laser reading sits at +2.89 and alone sets the fitted value, κ = 0.99880 ± 0.00042.** Without it κ = 1.003 ± 0.005.

**What this study is not.** Not a test of the bridge between counts and energy records. Not blind. Not the strongest test of its own question. **A benchmark that uses the experimenters' speeds and durations; it derives neither time nor distance.** Before any data the rehearsal showed that it cannot see a speed scale in every apparatus that hides κ = 1.01.

![Each reading against the claim](../../campaign/agent-b/probes/PROBE-0028/figure.svg)

| Item | Value |
|---|---|
| Question | is the speed that composes a medium's motion with the light inside it the vacuum speed of light, in liquids and solids alike? |
| Claim | κ = (c/C)² = 1 and Lorentz's dispersion term at full weight, for every medium, colour and apparatus; no fitted number |
| Controls | κ = 0 (full carrying) and κ = n² (the light's own speed in the medium): every reading is more than 20σ from both |
| Scored | Fizeau; Michelson and Morley; three colours of Zeeman's water; Zeeman's flint-glass rods; the 1972 and 1977 fused-silica rings |
| Not reached | quartz rods, Macek's ring, the 1988 resonator; the other colours of Zeeman's water |
| Closest reading | the 1977 ring, +2.89; its authors call the difference 2σ and claim no discrepancy |
| Dispersion term | four readings reject its absence |
| Liquids and glasses | κ = 1.006 ± 0.009 and 0.9988 ± 0.0004; no difference |
| Free speed scale per apparatus | κ = 1.13 ± 0.27: no constraint; the bound rests on each experimenter's speed calibration |
| Forecasts | Agent B and Agent A both forecast a pass with these features; neither was blind |
| Changed after a value was seen | the 1977 ring's reading rule; it moved the reading from +1.6 to +2.9, away from the claim; both are scored |
| Without the flint-glass rods | UNRESOLVED-INCOMPLETE: they are the only reading of their class |

**Two levels.** The readings are counts of fringes and beats. The scale that turns them into κ is supplied by each experimenter's ruler, clock and refractometer, and by index data for water and fused silica.

**For emergent time:** light crossing moving matter composes with the matter's motion through one rule whose invariant speed equals the vacuum speed of light, to about 1 part in 10³ in glass and 1 part in 10² in water. That supports one relativity for every carrier; it does not say where the rule comes from. **For emergent distance:** nothing; lengths come from rulers.

```sh
python3 campaign/agent-b/releases/verify_t615.py <commit sha> <empty dir> [--mode exact]
```
