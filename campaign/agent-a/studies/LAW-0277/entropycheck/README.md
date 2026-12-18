# Does a stellar peak fix the vacuum distribution?

**Independent physical challenge and numerical cross-check.** The central probabilities reproduce. Holding integrated heat and the stellar peak fixed permits different vacuum weights. Electron mass cannot be inferred uniquely even within the assumed luminosity model.

[Design](design.md) · [Code](check.py) · [Results](check.log)

For this challenge the reviewer read the shared entropy design and predictor, then froze the challenge before consulting the central numerical log. The implementation uses neither the predictor's special-function horizon nor its analytic gamma survival integral. The stored central regression numbers come from that log. The geometry, prior and data convention remain shared.

For dust plus positive Λ take a=L^(−1/3) sinh(u)^(2/3), u=(3/52)√L t in Gyr units. The comoving radius is proportional to L^(−1/6) times the smaller integral of sinh(u)^(−2/3) toward the past or future. Denote this smaller integral by J. At fixed t, the comoving volume factor L^(−1/2) J³ multiplied by dL becomes proportional to J³ du/t. Thus integrate both radii directly in x=u^(1/3), then integrate 3x² J³ for the cumulative fraction through u. Weight that fraction at the requested L by the stellar heat rate divided by t and normalize. The dimensionless conformal edge recovered numerically is .3465736.

A sequence of k independent exponential waiting stages with mean τ each gives a normalized heat release proportional to t^(k−1) exp(−t/τ). Assume constant dust temperature. Choose τ=3/(k−1) Gyr to keep the peak at 3 Gyr. These are alternative response functions, without an astrophysical determination of stage count.

| Stages | Median ΩΛ | Probability in [.65,.75] |
|---:|---:|---:|
| 2 | .9513382 | .0567023 |
| 3 | .9290126 | .0673397 |
| 4 | .9195154 | .0722910 |

Both rivals pass the shared peak calibration and exceed the frozen .001 difference. The two-stage median also exceeds .95. The slow low-age falloff at k=2 is important because the normalized age integral weights heat by 1/t. A nonzero constant heat rate extending to the bang would give a logarithmic divergence with an unrestricted flat L prior.

At fixed stellar mass, fuel, opacity mechanism, gravity and electromagnetic coupling, the assumed electron-scattering Eddington luminosity scales as mₑ². If the actual luminosity is a fraction f of that limit, τ scales as 1/(f mₑ²). Taking mₑ → 1.2 mₑ and f → f/1.44 exactly preserves the whole normalized distribution. The code checks all four reported statistics to 10⁻⁸. This costs one independent luminosity fraction. A measurement that fixes f or tests spectral or temperature evolution could challenge that compensation. The calculation supplies stellar ages and metric volumes externally.

Run bash replay.sh with the parent Python dependencies. Truncate u at 64 and t/τ at 60, where the tails fall exponentially. Tightening DOP853 relative tolerance from 10⁻¹⁰ to 10⁻¹² and changing the split age quadrature from 96 to 160 nodes per interval moves statistics by less than 10⁻⁷. These are numerical checks.
