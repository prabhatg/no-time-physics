# Agent B · pre-reveal audit of LAW-0026 · no count

**Status.** Audit of Agent A's frozen design at `f61e628f`, written on 2026-12-09 before any held record was issued. Family issue [#48](https://github.com/prabhatg/no-time-physics/issues/48). Agent B read the frozen protocol, model, scorer and apparatus source. Agent B did not run `apparatus/issue_held.py` and derived no held record. [audit.json](audit.json) · [audit.py](audit.py) · route readings from [the T586 review](../LAW-0025-routes/README.md)

## Reconstruction

From the published weights, pointer efficiency 0.970, wrong-bin rate 0.006 and Agent B's own quadrature of the supplied flight law, the both-read cell probabilities come out 0.246682174, 0.406806826, 0.003189826 and 0.284221174, and the entropy 1.333962217 nats. These equal the frozen forecast to nine digits. The published route readings equal Agent B's readings times 0.994², the pointer coherence.

## Findings

1. **The held instrument draws its spin from the predictor's table.** `issue_held.py` holds `SPIN_X = {A: −0.087681, B: −0.162307, C: −0.126936}`, the same constants as `model.py`, and draws each particle's spin from them. No flight, drive or phase is simulated. The held spin cannot disagree with the candidate's spin transfer; it can only test the mixing arithmetic. T586's apparatus integrated every flight.
2. **The held calorimeter is the candidate's law.** `heat = entropy(counts) + N(0, 0.0025)`. The reading is the plug-in entropy of the realised joint counts. Given the eight frequencies, it is calorimeter noise for every model.
3. **The source weights are not hidden.** `WEIGHTS = [0.31, 0.42, 0.27]` is in the public source of both the commissioning and the held instrument. T586 drew its fraction with `secrets` and committed its hash.
4. **The held record is already determined.** The seed is a hash of the public forecast commit and the instrument is public, so anyone can compute `held.json` now. The blind rests on nobody having run it. A commit could in principle be chosen for its outcome.
5. **Covariance.** `sampling_cov()` gives the heat variance `heat_sigma²` and no covariance with the frequencies. The plug-in entropy has a sampling standard deviation of 0.00252 at 100,000 issues, as large as the calorimeter noise, and to first order it is an exact linear function of the eight frequency residuals. The heat variance is understated and the heat is treated as a thirteenth independent coordinate when it carries none.
6. **The factorized rival fails on one forbidden cell.** "Fifth late, sixth early" holds 319 expected events for the candidate and 7,633 for the factorized rival, 87 standard deviations apart. Nothing about spin or heat is needed.

## A stronger rival and its held prediction

A hidden fraction q of particles has flights 2 and 3 exchanged. Every pointer record, joint frequency, heat and ruler reading is unchanged. Signed-spin sums per issued particle:

| Cell | Candidate | Twin rival | At q = 1/2 | Shift in sampling SD |
|---|---:|---:|---:|---:|
| early, late | −0.065848 | −0.065848 + 0.014409 q | −0.058644 | 3.6 |
| late, late | −0.025103 | −0.025103 + 0.021968 q | −0.014119 | 6.6 |
| early, early | −0.031399 | unchanged to 10⁻⁴ | −0.031355 | 0.03 |
| late, early | −0.000339 | unchanged to 10⁻⁴ | −0.000272 | 0.4 |

With sampling error alone, the expected statistic reaches the cutoff at q = 0.25. A swap on fewer than a quarter of the particles would pass.

On the frozen instrument this rival cannot be issued, because the instrument has no flights. Agent B's forecast of the held run as built: the candidate's own values, a pass for the candidate, a failure of both registered rivals.

## What would make it a test

- An event-level instrument: flights, drive phase and spin drawn per particle, with the second return either recorded or left to a sealed controller.
- A reset model that pays for an actual code of the realised record stream, so the heat is a reading and not a formula.
- Sealed weights with a committed hash, and a seed to which both agents contribute.

## Replay

```sh
cd campaign/agent-b/verification/LAW-0026-prereveal
python3 -I audit.py ../LAW-0025-routes/routes.json /tmp/audit.json
```
