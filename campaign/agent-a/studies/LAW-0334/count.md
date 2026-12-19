# What constant proper density buys

[Forecast](count-plan.md) · [Sampler](count.py) · [Ordered sum](count_path.cpp) · [Records](count.dat) · [Statistics](count.log)

**Decision for this experiment.** Adopt equal Poisson intensity per unit proper spacetime volume in both worlds as an extra postulate. This differs from LAW-0333, where proper intensity varied as Ω⁻², keeping coordinate sampling identical. The common-density comparator sacrifices that identity. Equal global volume no longer implies identical order statistics. The compensated construction remains an explicit rival if the postulate is relaxed.

Use a 1+1 diamond with u=t+x, v=t−x in [−1,1]. For s=t or x, the metric is Ω²(−dt²+dx²) with Ω=1+.6s². At constant proper intensity ρ=131072 the event intensity in the null square is ρΩ²/2. Poisson thinning from a bound Ω²≤2.56 samples this law. The two worlds and the flat control use independent streams. We pair outcomes by seed index without coupling the realizations.

## Local counts, before the massive probe

For a subdiamond of null half-width h with s-coordinate c, the centered s fluctuation is the half-sum or half-difference of two independent uniform offsets. Its second and fourth moments are h²/6 and h⁴/15. The expected count is

$$
2ρ h^2\left[1+1.2(c^2+h^2/6)+.36(c^4+c^2h^2+h^4/15)\right].
$$

For h=.1 the two mean volume factors are 1.4819544 and 1.0020024. The prediction compares expected counts, not the expectation of a random ratio. Positions and windows are external labels used by the evaluator. Counts themselves need no mass scale.

|Window center (t,x)|Predicted temporal/spatial|Measured ratio of means|Paired count difference|
|---|---:|---:|---:|
|(.6,0)|1.478993|1.50825 ± .02814|1316.75 ± 51.02|
|(0,.6)|.676136|.66854 ± .01394|−1294.13 ± 58.36|

Uncertainties are 95% Student half-widths over eight independent pairs. For the ratios we use a first-order delta approximation on the paired residuals. Both ratios pass the declared 5% margin, and the signed differences exclude zero. The first predicted ratio lies just outside its approximate interval. This is not exact statistical agreement. The flat control window difference is −19.38 ± 70.83. Grand counts have equal expectation 320864.256 in both curved worlds and differ by 20.5 ± 414.9. Local volumes distinguish the two models before any massive measurement.

## Equal-weight transmission and rank readings

With μ=1 add ideal bottom and top tips. Set y_j=1−Σ_{i≺j} y_i/N and T=1−Σ_j y_j/N on each full order. No Ω-dependent insertion is supplied. The density of points already carries the volume weight. A sorted dominance query using a Fenwick tree computes the recursion without storing all pairs. For each sample the implementation checks agreement to 1e−11 against a direct partial-order recurrence on a random 1,024-event subset.

|Model|T|Time rank RMSE|Space rank RMSE|
|---|---:|---:|---:|
|Temporal|.246468 ± .000165|.02398 ± .00572|.02350 ± .00430|
|Spatial|.200528 ± .000170|.02591 ± .00348|.03062 ± .00710|
|Flat|.223908 ± .000243|.02106 ± .00790|.01792 ± .00614|

The paired transmission gap .045940 ± .000275 passes the 5% gate against .04595871 from LAW-0333. Flat transmission agrees with J₀(2)=.223891. This tests the causal-chain response of the assumed field kernel without requiring the labeled subwindows. It is a deterministic statistic of the full order and supplied mass integral. It offers a prediction for a future independent field measurement, no extra information given the full order, and no proof that the weight is gravitational.

For the 1,024-event subsets [band.coords](band.py) receives only causal comparisons. All 24 reconstructed relation matrices agree, and both RMSE means pass .05 in each world up to a single spatial reflection. The targets here are coordinate t and x in a unit diamond. Population ranks generally follow the null marginal cumulative distributions, which need not be uniform. The errors need not vanish at higher density. These scores do not measure recovery of proper duration or proper length.

## Replay

In a fresh directory with count.py, count_path.cpp and band.py, use Python with NumPy, SciPy and a C++17 compiler.

~~~bash
python -B count.py >count.log
~~~

Each count.dat row holds replicate, model (0 temporal, 1 spatial, 2 flat), N, temporal-window count, spatial-window count, normalized transmission, relation errors, time RMSE and space RMSE. The script computes statistics from these rows. Seeds and the count law regenerate the full samples.
