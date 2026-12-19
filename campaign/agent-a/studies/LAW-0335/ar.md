# Can the order's matter entropy supply the same gravitational constant?

[Prediction](ar-plan.md) · [Source](ar.py) · [Links](ar_links.cpp) · [Raw data](ar.dat) · [Summary](ar.log)

## Physical comparison

Assume a flat 3+1 Minkowski diamond of half-height one and density ρ₀=N/(2π/3). The area of the central sphere in an inner diamond of half-height R is 4πR². Use the count length ℓ=ρ₀^(−1/4). Conditioning on exactly the expected count n=N R⁴ gives A/ℓ²=4π√(3n/(2π)). This step uses dimension, uniform density, the externally selected memberships and flat diamond shape. It is not an order-only measurement of proper area. Time and length are both supplied. A fundamental metric remains allowed.

For a single real massless scalar in the state of LAW-0334, fit entropy in nats against A/ℓ² with a free intercept, one slope per host. The fitted dimensionless slope b estimates ηℓ². The identification S=A/(4G) in units ℏ=c=1 would give G_ent/ℓ²=1/(4b). The independent target G_resp/ℓ²=1 is postulated, so the required b is 1/4. This is a consistency check on that target, not a determination of the long-wavelength gravitational response. The determinant calculation for charged massive matter uses different field content. Even a free complex field in the massless decoupled limit would double the entropy and halve this inferred G. Gauge edge modes and nonminimal curvature terms would require further work.

## Finite regulator and independent checks

Generate eight independent hosts of N=12,288. Conditional shells in h=|t|+r use uniform h⁴ and (r/h)³, fair time sign and isotropic direction. Given the causal links L, use the [massless retarded prescription](https://arxiv.org/abs/1701.07212) Δ=√(ρ₀/6)(L−Lᵀ)/(2π). A direct two-step matrix comparison checks the bitset link algorithm on the first host's 256-event suborder. Start from the Sorkin–Johnston positive part of iΔ. Retain the largest paired modes of −Δ² and check their span is invariant under Δ. Then restrict C=|iΔ|/2 and Δ together to each interior and project again onto paired commutator modes. The sole input to each rank is its own count m. Rule A keeps floor(√(m/2)) pairs and rule B keeps ceil(m^(3/4)/16). Host ranks are 78 and 73 pairs. Both are unproved prescriptions. No physical crossover is inferred from these ranks.

With positive generalized eigenvalues d of iΔ relative to C sum (1+p)ln(1+p)−p ln p for p=1/d−1/2. Compare explicit whitening with a separately rescaled generalized eigensolve. Jointly rescaling Δ and C cannot calibrate their physical amplitude. All nested interiors, ranks and paired contrasts share one host. The eight hosts, not the distinct subregions, are independent for the 95% Student intervals. Invert the interval for the mean slope in reverse order only where positive. The intervals quantify sampling uncertainty under the regulator, excluding systematic errors from selection, finite volume and truncation.

## Scores

|Interior counts|Rule|Pairs retained|ηℓ² ± 95% half-width|G_ent/ℓ²|95% interval|
|---|---|---|---:|---:|---|
|16, 28, 48|A|2, 3, 4|.021655 ± .011626|11.545|[7.512, 24.927]|
|16, 28, 48|B|1, 1, 2|.013573 ± .005547|18.419|[13.075, 31.152]|
|80, 128, 224|A|6, 8, 10|.006174 ± .005258|40.491|[21.868, 272.803]|
|80, 128, 224|B|2, 3, 4|.008423 ± .001207|29.681|[25.961, 34.645]|

The proposed normalization fails all three primary gates. Neither interval includes one. Their half-spans are 8.708 and 9.038 against the .2 limit. The larger-to-smaller point estimate ratio is 1.5955 against the 1.20 limit. The paired B−A slope difference is −.008082 ± .007117, nominally excluding zero despite overlap of the marginal intervals. The secondary contrast +.002249 ± .005032 is inconclusive. Individual slopes below zero occur in one primary and two secondary A hosts, retained in the means. These diagnostics cannot establish a positive continuum area coefficient.

A comparison of mean entropy predictions alone can hide poor transfer on a given host. Train an intercept and slope on the three primary regions per host and test the n=80 region. Rule A gives RMSE .513 nats for area, .554 for retained pairs and .542 for volume. Rule B gives .380, .192 and .523 respectively. Under B the pair count stays equal at n=48 and 80. Predicting with that rank alone beats area here. Boundary effects, tiny interior ranks and the chosen state remain serious rivals. The check rules out this specific finite identification of G without any post-score adjustment. It does not establish a physical mismatch between gravity and horizon thermodynamics. A decisive follow-up needs a regulator fixed by an independent spectral matching observable, the same matter fields in both calculations, and an independently normalized response.

## Replay

Run `bash ar-replay.sh` with Python 3.12, NumPy, SciPy and a C++17 compiler. It rebuilds the link helper in a temporary directory and uses one BLAS thread. Alternatively run `python -B ar.py > ar.log` in an isolated copy containing ar.py and ar_links.cpp. The 96 rows in ar.dat contain host, number of links, rule (0=A, 1=B), global pairs, local n, A/ℓ², local pairs and entropy in nats. Numerical comparison uses relative 2e−6 and absolute 3e−7 tolerances. No discarded solvers, seeds or thresholds.
