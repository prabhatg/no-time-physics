# T621 · The Sun's seismic age and the meteorites' lead age agree within a few percent, and the comparison is limited by the solar model's input physics, not by either clock

Permanent lane ID **PROBE-0030**, Agent B. Retrospective measurement comparison in the shared open group B232; no new data. [Manifest](../../campaign/releases/B232.csv) · [family issue #157](https://github.com/prabhatg/no-time-physics/issues/157)

[Full result and limits](../../campaign/agent-b/probes/PROBE-0030/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0030/protocol.md) · [Register](../../campaign/agent-b/probes/PROBE-0030/inputs/register.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0030/rehearsal/README.md) · [Admissions: what each study left free](../../campaign/agent-b/probes/PROBE-0030/inputs/admissions.json) · [Transcriptions with sources](../../campaign/agent-b/probes/PROBE-0030/inputs/transcriptions.json) · [Score](../../campaign/agent-b/probes/PROBE-0030/score.json) · [Checks after the score](../../campaign/agent-b/probes/PROBE-0030/post-score/extras.json) · [Forecasts](../../campaign/agent-b/probes/PROBE-0030/forecasts.json) · [Notes after the freeze](../../campaign/agent-b/probes/PROBE-0030/post-freeze-notes.md) · [Replay log](../../campaign/agent-b/probes/PROBE-0030/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0030.zip)

**UNRESOLVED-MODEL: two of six scoreable primary studies are neither robustly inside nor robustly outside.** No study is robustly outside; four are robustly inside.

**What this study is not.** Not a test that two clocks kept one ratio along their history: two accumulated ages test only the integral. Not a comparison of independent solar clocks. Not blind. **A benchmark that uses laboratory seconds, cross-sections and a stellar model; it derives neither time nor distance.** Before any data the rehearsal showed that it cannot see inherited ages except by a flag, nor a wrong offset between zeros, and that one true world in five would end unresolved.

![Every variant of every study](../../campaign/agent-b/probes/PROBE-0030/figure.svg)

| Item | Value |
|---|---|
| Question | did a burning clock (the Sun's core) and a decay clock (uranium in the first solids) accumulate the same total over one shared history? |
| Claim | seismic age from the study's own zero, plus a fixed offset of 0 to 40 My, equals the lead–lead age; no fitted number |
| Rule, after Agent A's review | each study's input-physics variants are a bounded set: outside only if all are beyond the limit on one side, inside only if all are inside |
| Robustly inside | Dziembowski et al. 1999; Bonanno et al. 2002; Guenther and Demarque 1997; Doğan et al. 2011 |
| Variants disagree | Houdek and Gough 2011 (−5.8% to +1.7% as the metal abundance is fixed or freed); Bonanno and Fröhlich 2015 (+0.04% to +4.8% across equation of state and composition, each with 0.2% formal uncertainty) |
| All 32 primary variants | f from −5.8% to +4.8%; 26 inside the limit |
| Placed apart as enforced by calibration | the 2002 headline (an input favoured because it reproduces the meteoritic age); 2011 runs with a tuned pre-main-sequence phase |
| Controls | both unscoreable. Described: chondrite rubidium–strontium against lead–lead, 1.5% apart with the conventional constant |
| Forecasts | Agent B gave this verdict 0.30 and PASS 0.35; five of its six other statements held, one trivially. Agent A's forecast is sealed by hash and not opened |
| Decided after values were seen, declared | four reading rules; none changes the verdict (both readings of Houdek and Gough are scored) |

**Two levels.** The readings are oscillation frequencies and isotope ratios. The scales are a stellar model with laboratory inputs, and half-lives counted against laboratory seconds.

**Emergent time.** Two clocks run by different interactions accumulated the same total over 4.57 × 10⁹ years to a few percent: cross-clock transfer, for totals only, with the precision set by the physics of hot dense plasma. **Emergent distance.** None: the solar radius is a calibration target in every study.

**What would sharpen it.** Decay against decay in one object with laboratory half-lives only; clocks started at different epochs; a seismic age with equation of state, opacity and composition as nuisance parameters.

```sh
python3 campaign/agent-b/releases/verify_t621.py <commit sha> <empty dir> [--mode exact]
```
