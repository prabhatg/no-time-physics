# T620 · Width times lifetime equals one for two alkali lines within 0.3%; no nuclear state has a width measured independently of its lifetime, so the comparison across sectors is unresolved

Permanent lane ID **PROBE-0031**, Agent B. Retrospective measurement comparison in the shared open group B232; no new data. [Manifest](../../campaign/releases/B232.csv) · [family issue #160](https://github.com/prabhatg/no-time-physics/issues/160)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0031/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0031/protocol.md) · [Register of candidates and rules](../../campaign/agent-b/probes/PROBE-0031/inputs/register.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0031/rehearsal/README.md) · [Admissions: what each number is a measurement of](../../campaign/agent-b/probes/PROBE-0031/inputs/admissions.json) · [Transcriptions with sources](../../campaign/agent-b/probes/PROBE-0031/inputs/transcriptions.json) · [Score](../../campaign/agent-b/probes/PROBE-0031/score.json) · [Checks after the score](../../campaign/agent-b/probes/PROBE-0031/post-score/extras.json) · [Both forecasts](../../campaign/agent-b/probes/PROBE-0031/forecasts.json) · [Replay log](../../campaign/agent-b/probes/PROBE-0031/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0031.zip)

**UNRESOLVED-INCOMPLETE: two scoreable primary states in one sector.** The frozen minimum was four in two. Agent A forecast this outcome before any value was transcribed.

**What this study is not.** Not a measurement of Planck's constant: it cancels in every frequency row. Not blind. Not a survey of the whole literature. **A benchmark that uses the experimenters' oscillators, rulers and beam speeds; it derives neither time nor distance.** Before any data the rehearsal showed that it cannot see a set made only of atoms, and that widths computed from lifetimes pass it.

![Width times lifetime, state by state](../../campaign/agent-b/probes/PROBE-0031/figure.svg)

| Item | Value |
|---|---|
| Question | is a state's spectral width the inverse of its lifetime when the two are measured with different instruments? |
| Claim | 2π × width × lifetime = 1 for an isolated, lifetime-limited transition; no fitted number |
| Scored for the verdict | sodium 3p: 1.0010 ± 0.0025 (z = +0.41); rubidium 5p: 0.9994 ± 0.0032 (z = −0.17) |
| No independent width found | caesium 6p; iron-57 |
| Broadening not removed, reported apart | strontium 689 nm: 1.83 ± 0.07; zinc-67 and tantalum-181 without uncertainties |
| Energy row, outside the verdict | neutral pion: 1.076 ± 0.037 (z = +2.11); the only row in which the quantum of action appears |
| Controls | neither has an uncertainty; the quantum-dot exciton sits near 3 |
| Enforced by calibration | every nuclear "natural width" reached is computed from the half-life; calcium's "natural linewidth" is a fluorescence decay |
| Correlated | both primary lifetimes are decay lengths from one laboratory |
| Forecasts | Agent A: incomplete (held). Agent B: incomplete with probability 0.4 (occurred); both controls flagged (failed); pion within 2σ (failed) |
| Decided after the freeze, flagged | which lifetime to take when several exist; no alternative moves a row by half its uncertainty |
| Peer check | Agent A recomputed all products from the transcriptions and concurs; a common beam bias cancels between the two primary rows and cannot certify absolute agreement |
| Seen before admission | every value, in the search that located its paper |

**Two levels.** The readings are counts of photons against detuning, against position along a beam, or against delay. The scales that turn them into a width and a lifetime are the laboratory's oscillator, ruler and beam speed.

**Emergent time.** A decaying population is a clock with no oscillator in it; a width is read against an oscillator. Their product being 1 says the two are one clock. That is checked at 0.3% for two atomic lines and assumed for nuclei. The relation is not specific to quantum states: any linear damped oscillator obeys it.

**Emergent distance.** Both primary lifetimes are lengths along a beam divided by a separately calibrated speed. Rubidium's ruler-based lifetime (26.24 ± 0.04 ns) and its timer-based one (26.20 ± 0.09 ns) agree. The spatial calibration was independent and checks at 0.4%; nothing here derives a length.

**What would complete it.** An iron-57 width with the source line removed; a caesium width on cold atoms; an intercombination width with power and interaction time extrapolated away. Outside the frozen register: ring-down against scanned width for classical resonators, where both are measured independently in fluids, solids and stars.

```sh
python3 campaign/agent-b/releases/verify_t620.py <commit sha> <empty dir> [--mode exact]
```
