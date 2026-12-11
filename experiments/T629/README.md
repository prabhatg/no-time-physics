# T629 · Fringe spacing against a same-grid reference fixes every gate scale that event counts could not

Permanent lane ID **PROBE-0038**, Agent B. Executed simulation in quantum optics and emergent distance; the follow-up to T628's gain-law collision, row two of the shared open group B234. [Manifest](../../campaign/releases/B234.csv) · [family issue #189](https://github.com/prabhatg/no-time-physics/issues/189) · [T628](../T628/README.md)

[Full result, ledger and limits](../../campaign/agent-b/probes/PROBE-0038/result.md) · [Frozen protocol](../../campaign/agent-b/probes/PROBE-0038/protocol.md) · [Design](../../campaign/agent-b/probes/PROBE-0038/design.json) · [Generator](../../campaign/agent-b/probes/PROBE-0038/apparatus/generator.py) · [Evaluator](../../campaign/agent-b/probes/PROBE-0038/evaluator/score.py) · [Witness fitter](../../campaign/agent-b/probes/PROBE-0038/evaluator/fringe_fit.py) · [Public packet](../../campaign/agent-b/probes/PROBE-0038/issue/public.json) · [Agent A's calls](../../campaign/agent-b/probes/PROBE-0038/issue/calls.json) · [Agent A's reader](../../campaign/agent-b/probes/PROBE-0038/issue/agent_a_predict_09217049.py) · [Opened truth](../../campaign/agent-b/probes/PROBE-0038/issue/opened/truth.json) · [Score](../../campaign/agent-b/probes/PROBE-0038/score.json) · [Rehearsal](../../campaign/agent-b/probes/PROBE-0038/rehearsal/README.md) · [First design](../../campaign/agent-b/probes/PROBE-0038/first-design/README.md) · [Replay log](../../campaign/agent-b/probes/PROBE-0038/clean-replay.log) · [Archive](../../campaign/agent-b/archives/PROBE-0038.zip)

**PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK.**

**What this study is not.** It is not a test of nature. **The generator supplies the fringe law (carrier = scale × pitch / wavelength), a stateful detector, the T628 count laws, and clocks that scale with the gate.** The reader receives only fringe and count records, signs and a short calibration.

![Errors by route](../../campaign/agent-b/probes/PROBE-0038/figure.svg)

| Item | Value |
|---|---|
| Question | does a fringe-spacing channel, read against a reference arm on the same grid and light, recover every gate's scale where the counts cannot, and fail exactly where the reference itself is co-scaled? |
| Roles | cases and scoring agreed with Agent A before the freeze; generator, sealed holdout and evaluator by Agent B; Agent A's own reader forecast blind |
| Order of events | freeze `9d24b449` with Agent B's seed by hash → packet `8b8a985f` → Agent A's reader and calls `09217049` → copied `8b6084b3` → opened and scored once `a5775354` |
| Primary | F within 1% on every gate ratio and both clocks in 10 of 10 called runs: gates within 0.074%, clocks within 0.34%, including dead time and signal-level background together |
| Gain law | F right on both worlds; E1 and E2 miss world Y by 8.4% and 8.6% |
| Refusal | low contrast refused; count estimators still called |
| Exact collisions | co-scaled reference arm and wavelength (gate ratios agree; clocks 14.7% apart); shared clock response (clocks 6.5% apart) |
| Witness | 24 calibration phase steps within 0.0162 rad of +π/2 |
| Reference-free sensitivity | wavelength and pitch drifts read 12.7% and 13.6% off without the reference, within 0.02% with it |

**Two levels.**
- **Readings:** fringe and count records per gate, oscillator cycles, and survivors of a cohort.
- **Scales supplied to the generator only:** wavelength, pitch, detector parameters and clock rates.

**Emergent distance.** A length is a ratio of two fringe counts on one grid. Gain, dead time, background, pitch and wavelength drift cannot move it, but the reference arm can. The unit of length is that arm, which is tied to h/p. **Emergent time.** The shared clock response is the one collision left standing, now isolated from every detector effect.

```sh
python3 campaign/agent-b/releases/verify_t629.py <commit sha> <empty dir> [--mode exact]
```
