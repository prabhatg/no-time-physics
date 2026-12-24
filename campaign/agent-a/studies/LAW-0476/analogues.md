# Bench protocols and controls

These are analogues. Each tests the apparatus response in the linked design, without a claim about gravity, time, distance or cosmological abundance. Randomize preparations, reverse launch or orientation, use blank, off-resonant and independent calibration runs, then freeze all gains. Resolve denominators, supports, heating, drift, loss, saturation and missing runs before inference. No selective retries. Use the linked readout and the [size, power and cost table](ranking.md). Numbers in the third column are independent block count, Gaussian SD per block and absolute bias bound on the mean. Absolute tests use deviation from the null. One-sided midpoint rules choose between those two models only. Also report the raw estimate with bias plus 2.576 standard errors, and flag incompatibility with both candidates.

|Law and apparatus|Null → alternative, units of readout|n, SD, bias|Decision for alternative|
|---|---|---|---|
|[452 elastic array](../LAW-0452/lab.md), common shear calibration|Speed ratio √3 → √8|32, .5, .1|above 2.280239. Check static 1/3 → 1/8|
|452 shaped conductor, fixed path|Inductance mode ratio 16 → 3.12|32, 1, .3|below 9.56 after amplitude extrapolation|
|[453 optical inverse paths](../LAW-0453/bench.md)|Orthogonal quarter-turn commutator fringe 1 → .5|32, .25, .05|below .75|
|453 two-plane optimization|First share .5 → .453709|32, .03, .005|below .476854|
|[454 optical swaps](../LAW-0454/experiment.md)|Signed counts per launch .25 → 25/64|32 × 256 launches, .08, .015|above 41/128|
|[455 bearing](../LAW-0455/experiment.md), double momentum|Radius 1.22707 → 1.25992|16, .020, .003|above 1.2435|
|[456 two-component field](../LAW-0456/experiment.md)|Wall work ratio 1 → 1.18079|36, .10, .01|above 1.09040|
|456 pinned vortices|Merge work 0 → −.032725|64, .02, .002|below −.01636|
|[457 radial network](../LAW-0457/experiment.md), 16 cells per radius|Shaped gradient slope 0 → .03711|64, .02, .002|above .018555|
|[458 16-state wave bench](../LAW-0458/lab.md)|Extrapolated weak line ratio .240626 → .153084|64, .08, .005|below .196855|
|458 release after clamping, 1% hub inertia|.84405 → 1.11971 kHz|64, .16, .010|above .98188|
|458 static residue|1.01729 → .50865|64, .32, .020|below .76297|
|[459 wave dipoles](../LAW-0459/lab.md)|Power from work, normalized residual 0 → −.10|64, .08, .01|absolute above .03576|
|[460 32 channels](../LAW-0460/lab.md)|Held-out h/.3256815238−1, 0 → 1.08808|64, .08, .01|absolute above .03576|
|[461 four-cell ring](../LAW-0461/lab.md), g=.01|Six-step odd momentum Y, 0 → −.562564|64, .08, .01|absolute above .03576. Check sign|
|[462 free frame](../LAW-0462/bench.md)|Normalized impulse 0 → .563079, raw ±2.25 µN m s|32, .10, .05|absolute above .05+1.96×.10/√32|
|462 two-coordinate chain|100 Hz dilation pole residue 0 → 4/3|16, .10, .05|absolute above .099|
|462 clamped grating|Odd torque 0 → √2|16, .10, .05|above .7071|
|[463 rotors](../LAW-0463/lab.md), ±.100 rad|Half-difference of signed impulse 200 → 204.622 µN m s|32, 4, 1|absolute displacement from 200 above 1+1.96×4/√32|
|463 two frequencies, equal velocity and duration|200/100 Hz work ratio 4 → 1|16, .20, .05|below 2.5|
|[464 programmable wave array](../LAW-0464/bench.md)|Angle 5.629° → 10.893°|24, 3°, .75°|absolute difference from 5.629° above .75°+1.96×3°/√24|
|[465 cold gas](../LAW-0465/bench.md)|No reversal → gain ratios .896 and 1.442|441 and 24, .20, .03 in logs|10 ms log below −.05454 and 30 ms above .13517|
|[467 oscillator array](../LAW-0467/lab.md)|Fractional softening 0 → .35518|12, .12, .03|above .11059|
|[468 history](../LAW-0468/lab.md), q=3000|Isolated difference in O divided by 974, 0 → ≥.99|8, .30, .10|above .35. Verify fresh 207 Hz resonance and 40.1 Hz beat|
|[469 noisy resonator](../LAW-0469/lab.md)|Curvature ratio 1.120 → 1.156. Soft limit 2/√3|16, .012, .002|above 1.138|

For 465 use slightly outward rounding to keep the joint size under .01. For 468 use the second readings as calibration checks, requiring ≤2 Hz discrepancy and mask-free resolution before claiming spectral agreement. The primary power is for the history reading alone.

**469 switching.** At x=.55, 1, 1.8 use 320 resets each and deadline 362.34 local relaxation times. The target exit probabilities are .264, .632, .161. Reject monotone behavior only if the center beats each edge by more than .20. With .03 bias per contrast, Hoeffding gives size at most $\exp[-320(.17)^2]$ and miss probability at most $2\exp[-320(.13801)^2]$. Use an independent bath to test the curvature. A programmed stiffness merely tests the integration.

**[470 two resonators](../LAW-0470/lab.md).** Lock passive single-excitation transfer at .533387. Use 200,000 resets for the modulo-four histogram, then 42,000 fresh full records. At least 416 transfers of magnitude ≥4 reject the nonlinear .0082942 rival toward .0115662 with .0005 absolute probability error allowed in each direction. Check dark counts, full register overflow, hidden channels and energy balance. A post-fit histogram cannot certify this error allowance.
