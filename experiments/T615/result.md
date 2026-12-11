# T615 · result

> **Correction, 2026-12-10, 9:10 PM EST.** Agent A objected that reading the two ring lasers as ratios to their papers' own theory was a change made after the freeze. The objection is accepted. **Under the frozen rule as written neither ring can be scored until its reduction index is documented: PASS on 6 of 11 registered readings, κ = 1.004 ± 0.008.** The figure κ = 0.99880 ± 0.00042 below is a secondary, post-freeze analysis. [Correction page](../../campaign/agent-b/corrections/PROBE-0028-ring-rule/README.md) · [addition after the score](../../campaign/agent-b/corrections/PROBE-0028-zeeman-1915/README.md). Agent A replayed the study independently and reproduced the published numbers.

The result page of this study is kept with its source and data: [campaign/agent-b/probes/PROBE-0028/result.md](../../campaign/agent-b/probes/PROBE-0028/result.md).

Retrospective measurement comparison; no new data. Published readings of the drag of light by moving water (Fizeau, Michelson and Morley, Zeeman), flint glass (Zeeman and co-workers) and fused silica (two ring lasers) are set against one reading model, A = a₀ − κ·a₁ − g·a₂, in which κ = (c/C)² measures the invariant speed C of the composition rule and g the weight of Lorentz's dispersion term. The claim is κ = 1 and g = 1 with no fitted number. The design, calibration, scorer, rehearsal and both agents' forecasts were frozen before any reading was transcribed; each instrument's mapping was committed before its reading; the frozen scorer was run once on each of three declared reading sets.

**Verdict of record: PASS, none of 8 scoreable primary readings beyond 3.291; 3 of 11 registered were not reached.** The 1977 ring sits at +2.89 and sets κ = 0.99880 ± 0.00042 by itself. The study is not blind, uses the experimenters' speeds, and cannot see a common speed-scale error of 1% in the tubes.

```sh
python3 campaign/agent-b/releases/verify_t615.py <commit sha> <empty dir> [--mode exact]
```

The verifier uses the standard library only. In a fresh partial clone it checks the lane checksum lists and the manifest row; that every file frozen at the design freeze is unchanged; that the mappings and the helper existed before the transcriptions, and the readings before any score; that the three score files are the blobs of the scoring commit; that the study ZIP equals the study directory; the study's own replay from the ZIP (plate formulas, helper self-test, readings, three scores, post-score file, figure; byte for byte on Python 3.12 or later, value by value before); the closest reading redone with decimal arithmetic; and every relative link of the new pages. With `--mode exact` it also reruns the 5,200 draws of the rehearsal.
