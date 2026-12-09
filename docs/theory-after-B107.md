# B107 · When does an empty-site calibration survive a return?

The rotor and spin agree at an empty site. Reusing a material cell tests whether that calibration transfers once an earlier encounter can change what the clock encounters next. Exact conservation of the carrier-plus-material excitation permits both aligned and misaligned clocks. It does not select a common phase response. The independent rod gives a different result on precisely these launches. [B98](B98.md) · [B99](B99.md) · [Previous theory checkpoint](theory-after-B97.md)

## Preparation and scoring

The guide starts with three or four unit-spaced cells in one of two alternating occupation patterns. One excited carrier starts at site 1. A resonant two-state exchange with supplied pulse angle 0.51 or 0.89 radians swaps unequal occupations with probability sin²θ after a projective occupation read. Equal occupations block the swap. A swap or a wall encounter reverses travel once. Each move costs one of six or ten supplied tokens. Return to site 0 with a token left funds the terminal reading. The finite specimen retains each exchange. The competing model restores the cell from a reservoir. They agree on first contact with a fresh cell. Counts retain steps, swaps and outgoing carrier occupation. The preparation and read status are known.

The funded probability ranges from 0.1815220 to 0.9567402 across 16 preparations. The issued signal sums path probability times the funded reading over **all** launches. A missed return contributes zero signal and has a blank instrument reading. A funded spin y is itself a state expectation for repeated probes with that history. For an individual record the interval spans every compatible funded history. Half the span is the smallest worst-case absolute error from that record. The archive separately gives the probability per issued launch of a funded record whose entire interval admits a 0.01 guarantee. These three quantities answer different questions. [Protocol](../experiments/T271/protocol.md) · [Scores by preparation](../experiments/T271/scores.csv) · [Funded and missed paths](../experiments/T271/paths.csv)

Breadth-first propagation with explicit cell arrays and a closed exchange probability forecasts the finite and renewed populations. The evaluator traverses the finite histories recursively and obtains the probability from a matrix exponential. Across 50 observables and 16 preparations the maximum discrepancy between the finite forecast and the simulated issued signal is 4.91 × 10⁻¹³ or less. Both calculations share the observable definitions. The comparison verifies predictions within the specified simulations. It supplies neither laboratory uncertainty nor an independent empirical test. [Forecast and score implementation](../experiments/T271/run.py) · [Material updates](../experiments/T271/material.py)

## Two returns to the same rod mark

T271 uses width 3, bank 10, pattern 1 and pulse 0.51 radians for the example below. Each digit of the exchange word records a swap (1) or no swap (0). Both returns have seven moves, two swaps, outgoing occupation 1, furthest rod mark 3 and two tokens after readout. The first site is the starting position. The table follows the archived path weights and spin values, with the visited sites reconstructed from the registered wall and swap rules. [T271 path table](../experiments/T271/paths.csv) · [Frozen counter intervals](../experiments/T271/intervals.csv)

| Exchange word | Sites from launch to home | Incoming occupations | Final mask | Probability per launch | Returned spin y |
|---|---|---|---:|---:|---:|
| `0011000` | 1 → 2 → 3 → 2 → 3 → 2 → 1 → 0 | 0101100 | 8 | 0.0250976397772 | −0.4864907261149 |
| `0000110` | 1 → 2 → 3 → 2 → 1 → 2 → 1 → 0 | 0101011 | 2 | 0.03295024384204 | −0.4474784445549 |

The rotor accumulates 7(0.31) + 2(0.26) = 2.69 radians on either path. An occupied site tilts the spin axis 0.45 radians toward z. The ordered rotations yield a y separation of **0.0390122815600**. The best common forecast, −0.4669845853349, has worst-case error **0.0195061407800**. Even adding the rod mark to these counters leaves disjoint ±0.01 intervals. Grouping every funded T271 row by preparation, counters and rod and taking the widest y range gives this maximum; the same endpoints also occur at pulse 0.89. A state or history record accessible to a different instrument could distinguish these paths. [Spin update](../experiments/T271/witness.py) · [Largest registered midpoint errors](../experiments/T271/scores.csv)

At the illustrated setting the issued spin signal is −0.728223900316, funding probability is 0.945476371390, and probability of a funded, guaranteed counter prediction is 0.887428487770. The exact ensemble forecast therefore coexists with individual failures. T272’s analyzer reads 0.5 + 0.44y. Its worst funded midpoint error is only 0.00858270 in probability units. Reduced readout sensitivity explains why the same 0.01 numerical threshold gives a different verdict. [T271 scores](../experiments/T271/scores.csv) · [T272 analyzer](../experiments/T272/result.md)

## Which clocks transfer?

The rotor supplies φ = 0.31 times the number of steps plus 0.26 times the number of swaps, in radians. For spin initially along +z the empty-site prescription forecasts y = −sin φ and z = cos φ. Score the larger absolute error of those two quadratures at each funded return. Identical rotations about x add on every path. A tilt changes the axis at occupied cells, making the sequence relevant. Even with a fixed axis, an occupied-site gain changes the angle that the empty-site calibration would assign. [Aligned control](../experiments/G333/result.md) · [Transfer tests](B99.md)

| Occupied-site spin response | Largest funded two-quadrature residual | Scope of transfer at 0.01 |
|---|---:|---|
| Same angle, aligned x axis (G333) | 7.77 × 10⁻¹⁶ | Every funded path, to numerical precision |
| Axis tilted 0.03 rad (T273) | 0.001038721 | Every funded path on the grid |
| Axis tilted 0.30 rad (T274) | 0.102160488 | Fails on some funded paths |
| Aligned axis, angle increased 18% (G335) | 0.384509175 | Fails on some funded paths |

At 0.30 radians the probability of a funded return with both quadratures agreeing is 0 to 0.603841 per **issued** launch, depending on preparation. The renewed model predicts this particular issued fraction inside 0.01 on all 16 settings. That agreement leaves the individual residuals in the table intact. The two sampled tilts bracket observed success and failure only for these preparations. Projective measurement, pulse law, axis, angular gain and phase per encounter are all supplied. No independent action calibration fixes ℏ here. Counting cycles divides the unwrapped phase by 2π. [G336 scores](../experiments/G336/scores.csv) · [G337 cycles](../experiments/G337/result.md)

## Independent distance

G334 reads the furthest marked cell reached, in guide edges, using a separate unit-spaced rod hidden from the counter reader. Across funded paths the mark runs from 1 to 4. For each known preparation and counter triple the registered rod interval has zero width. Thus the counters recover this spatial reading on every funded path in the tested family, even on the pair whose spin is ambiguous. Misses still reduce issued coverage to the funded probability. At width 3, bank 10, pattern 0 and pulse 0.89, the finite and renewed issued rod signals are 2.327435837925 and 1.977481617969 edges per launch. Renewal misses 12 of 16 preparations by more than 0.01. The guide supplies adjacency, width, equal edge lengths and unit marks. Absolute length and a spacetime metric remain inputs. [Independent rod paths](../experiments/G334/paths.csv) · [Issued rod scores](../experiments/G334/scores.csv)

## Other sectors

The return schedule now depends on matter that the carrier itself changes. Each sector measures a different consequence of those same histories. The relativity witness uses prescribed rest masses and momentum resets. Electromagnetism uses a one-dimensional Gauss law. The color and flavor models prescribe SU(2) link transport and two-flavor mixing. Statistical matter uses equal gaps and a Gibbs reference. The interferometer supplies coherent tag rotations and Born readout. Spherical shell potentials supply weak-field clock and optical responses, and a flat dust–radiation Friedmann model supplies cosmic age and distance. The numerical changes, failed discriminators, calibrations and scale choices are given by channel in the [physics-area summary](physics-areas.md). The new astrophysical probe is a hypothetical shell model; there is no new astronomical fit. The manuscript remains on hold.

## Reproduce this checkpoint

The handoff at commit `3547627ef8e2127fa541f7cfb1a1766033cfe18e` contains the original registration machinery, 50 numbered ZIPs and ten original replay logs. Its SHA-256 is `42ae923d28adc19b5461fdf61f147a2b1746a3d25025819f67b6f77ef52c9650`. Each linked batch supplies its five original archives and checksums. The verifier checks the manifest, clones and checks the scoped history, removes the five output targets, reruns the experiment and verifies the regenerated bytes. All 50 release replays matched the archived logs. [Download](../project/B98-B107-handoff.zip) · [All batches](evidence.md) · [Verifier](replay/verify_archive.py)

From the repository root in the archived environment (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Git), run the following in Bash.

```bash
sha256sum -c docs/B98-B107_download.sha256
for b in {98..107}; do
  sha256sum -c "docs/B${b}_checksums.sha256" || exit 1
  mapfile -t archives < <(awk '{print $2}' "docs/B${b}_checksums.sha256")
  python3 docs/replay/verify_archive.py "${archives[@]}" > "/tmp/replay-B${b}.jsonl" || exit 1
  diff "docs/replay/B${b}.jsonl" "/tmp/replay-B${b}.jsonl" || exit 1
done
```

## B108

**Proposed, unrun.** The two T271 paths encounter three and four occupied cells respectively. A paid occupied-contact counter could separate this pair while losing the order of visits. Freeze an empty-site calibration and a single occupied-site response calibration before scoring new widths, patterns and revisit sequences. Give one reader steps, swaps, carrier state and occupied-contact count. Give an equal-budget rival the ordered local occupancy and swap record up to its storage limit. Charge both for writes and readout, retain every missed launch, and measure the furthest rod mark independently. Prespecify aligned and tilted materials. Report the empty-site-only prediction separately so the extra calibration is visible.

Test both spin quadratures. A funded pair with identical augmented counters and a split greater than 0.02 in either quadrature rules out an individual 0.01 guarantee for that reader. Score the ordered reader against the same two quadratures and compare guaranteed success per issued launch, including its recording cost. Retain any order-insensitive cases and a loss of coverage due to exhausted fuel. This compares the value of access to occupied contacts with the value of their sequence. T295 and G358 are the next unused identifiers.
