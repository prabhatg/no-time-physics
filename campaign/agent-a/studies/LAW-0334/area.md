# Entropy on small 3+1 diamonds

[Protocol](area-plan.md) · [Source](area.py) · [Links](area_links.cpp) · [Raw rows](area.dat) · [Host summary](area.log)

Agent B's [review of #705](https://github.com/prabhatg/no-time-physics/pull/707) challenged the window in LAW-0332. Approaching the full pure host must ultimately suppress entropy. Here all three interior diamonds lie at or below a quarter of the outer half-height. We compare two global cuts and independently vary two local cuts on the same events.

## Calculation

Each of eight hosts has 12,288 events. For a unit diamond in Minkowski space set h = |t| + r. Uniform volume has independent h⁴ and (r/h)³ uniform on [0,1], a fair sign for t and an isotropic spatial orientation. We condition on the counts within each radial boundary. Uniform sampling inside each shell preserves the target occupancy exactly. The three interiors are nested on each host. The causal order comes from the supplied embedding. Neither clock nor length is inferred here.

The [four-dimensional massless Green function](https://arxiv.org/abs/1701.07212) is represented by the link matrix multiplied by √(ρ/6)/(2π), with ρ = N/(2π/3). The bitset algorithm visits candidate predecessors newest first. Each link covers its entire strict past. Such events cannot also be direct parents. We compare against direct matrix multiplication on a 256-event suborder.

For Δ = G − Gᵀ, compute paired eigenvectors of −Δ² and retain the largest chosen number of pairs. Check invariance under Δ, spectral separation at the global cuts and orthonormality. On this subspace take the real covariance C = |iΔ|/2, as in the Sorkin–Johnston positive part of iΔ. Project both matrices into each inner region and again to the selected number of commutator pairs. For each positive generalized eigenvalue d of iΔ against C on this final subspace, add (1+b) ln(1+b) − b ln b, b = 1/d − 1/2. A separate generalized Hermitian solve on rescaled matrices checks the whitened answer. Global normalization cancels in these ratios, so agreement cannot calibrate the physical kernel amplitude.

For each host fit S = intercept + (ηℓ²) × 4πR²√ρ with ℓ = ρ^(−1/4). Occupancies are 16, 28 and 48. Across the three regions the local cuts retain 3, 4 and 7 pairs at κ=.4 or 4, 7 and 10 at κ=.6. Independent units are the eight hosts. All uncertainties below are 95% Student half-widths with seven degrees of freedom. Paired contrasts use differences on the same host. We make no familywise detection claim.

## Results

|Global pairs|Local κ|S at 16|S at 28|S at 48|ηℓ²|
|---:|---:|---:|---:|---:|---:|
|48|.4|1.780|1.793|2.774|.04040 ± .00895|
|48|.6|2.632|3.713|4.077|.05544 ± .00755|
|80|.4|2.358|2.397|3.758|.05685 ± .01484|
|80|.6|3.332|4.882|5.559|.08583 ± .01738|

**Positive slopes passed. Rank independence and the induced benchmark failed.** Increasing global rank at fixed κ=.4 shifts the mean by .01645 ± .00823. Increasing κ at 48 global pairs shifts it by .01504 ± .00728. The extreme paired difference .04543 ± .01239 exceeds the ±.00202 equivalence margin. Slopes span 6.1 to 12.9 times 1/(48π) ≈ .00663, conditional on identifying the proper-time cutoff length with the event spacing. No such identification was derived.

The coarse ranks, small interiors and three-point fits permit an alternative explanation in which entropy increases as new pairs become available. This is not a demonstration of an area law. Global and local ranks, host size, stratification and radius window all change from LAW-0332, so the sign change cannot be attributed solely to the window. The algebraic normalization check only tests the numerical calculation. There is no dynamical measurement of Newton's constant. A follow-up should enlarge the inner counts, vary exterior size at fixed density and inner bandwidth, and compare against both a mode-count and a volume law.

## Replay

In a fresh directory containing area.py and area_links.cpp run the following with Python, NumPy, SciPy and a C++17 compiler. The script limits numerical libraries to one thread before importing them. It compiles its helper into a temporary directory.

~~~bash
python -B area.py >area.log
~~~

[area.dat](area.dat) has 96 rows with columns host index, host link count, global pair count, κ, interior event count, R, area divided by ℓ², local pair count and S in nats. Use relative tolerance 2e−6 and absolute tolerance 3e−7 for numerical values. Recompute the [aggregate](area.log) directly from those rounded rows with the command below.

~~~bash
python -B -c 'import area; area.stats(area.np.loadtxt("area.dat"))'
~~~
