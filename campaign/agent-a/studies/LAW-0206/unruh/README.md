# Does a vacuum thermometer fix the lapse?

**No for this aperture.** Of LAW-0205's 154 wrong agreements on Poisson histories, 127 now fail the agreement test, 21 still agree on the wrong answer and only **six** agree and pass the lapse test. Correct local detailed balance does not guarantee that averaging across a detector of finite spatial extent gives the desired clock rate at its center.

[Agent B #447](https://github.com/prabhatg/no-time-physics/pull/447) · [Late forecast](plan.md) · [Freeze](freeze.sha256) · [All records](data.csv) · [Summary](summary.log) · [Replay](replay.sh)

## Instrument and supplied resources

**Assumed analytical reduction.** For every original H event in either Rindler mask, prescribe an orbit of radius R=√[(x+.75)²−(t−1)²] and constant proper acceleration 1/R. [Generator](therm.py) reuses the original fixed and Poisson point sets, permutation, role assignment and integer coordinates at 10⁻⁷ resolution and checks every near and far count. No reselection. The order alone does not encode an eternal accelerating worldline or its proper acceleration. This maps the same sites to hypothetical new receivers. It does not claim that the old finite histories contain Unruh clicks.

In c=ℏ=k_B=1 units use the stationary weak-coupling Minkowski vacuum benchmark. At gap E=1,2,3 put u=1/(exp(2πRE)−1). Upward and downward transition rates are proportional to E u and E(1+u). This is the massless scalar response shape, with a derivative-coupled benchmark for d=2. See [Louko and Satz](https://arxiv.org/abs/gr-qc/0611117) and [Juárez-Aubry and Louko](https://arxiv.org/abs/1406.2574). In four dimensions the invariant squared timelike separation on the orbit is 4R² sinh²(Δτ/(2R)). The imaginary proper-time period 2πR and vacuum boundary prescription yield the detailed balance factor. The reduction assumes stationarity, supplied proper exposure, mechanical support doing work, a prepared field, the stated spectral prefactor and negligible transients. No finite switching or interacting tower response has been derived.

The near and far apertures span .25<R<.75 and .75<R<1.25. Compare the far-to-near inverse temperature ratio with the **center** lapse 1/.5=2. A hypothetical pair of probes constrained to those centers passes exactly by construction. In the primary test pool upward rates and downward rates separately with equal proper exposure at every registered site. At each aperture the effective inverse temperature is

    β(E) = log[Σ(1+u) / Σu] / E.

Require each ratio within 10% of two and the largest divided by the smallest below 1.01. In a separate control take the logarithm at each site first and average the inferred inverse temperatures. The second method always agrees across all gaps since each β=2πR. Its ratio is the ratio of **sample** mean radii. It need not be two. Empty masks stay blank.

## Decisions and competing explanations

**Certified given numerical sites**, Arb intervals, [Z3](checks.log) and [Lean](Balance.lean). A common rate factor cancels locally. For two sites at distinct exponents x=exp(2πR₁E) and y=exp(2πR₂E), Z3 verifies the squared pooled directional ratio is strictly below xy. Averaging and taking a logarithm do not commute here. Lean checks common factors and reciprocal scaling in cleared integer units. R→sR, E→E/s leaves every exponent unchanged. Detailed balance alone cannot distinguish the two matched high-energy filters by a common multiplicative factor. A change in spectral shape with site-dependent amplitudes could change the pooled result. Testing those amplitudes requires a calibrated coupling, proper exposure and a model for the detector's transition matrix elements. No horizon entropy measurement follows.

| Panel | Readable | Pooled agreement | Wrong agreement | Both gates | Local average wrong |
|---|---:|---:|---:|---:|---:|
| Fixed 8 | 6 | 0 | 0 | 0 | 3 |
| Poisson 8 | 7 | 0 | 0 | 0 | 3 |
| Fixed 256 | 206 | 34 | 24 | 10 | 114 |
| Poisson 256 | 205 | 33 | 24 | 9 | 111 |
| Prior wrong fixed 152 | 152 | 27 | 21 | 6 | 83 |
| Prior wrong Poisson 154 | 154 | 27 | 21 | 6 | 82 |

In d=4 alone the Poisson subset gives four joint hits in 128. The comparison tests a center-lapse interpretation. Local thermometers can be correct at their own stations while failing this interpretation.

## What would be readable?

**Certified conditional budget.** The ideal rates above assume exact averages. For a finite control grant 32,768 independent re-equilibrated two-level preparations per site per gap. Excited probability is p=1/(1+exp(2πRE)). Before estimating temperatures by empirical populations require at least one excited observation in each aperture for each gap. Multiply 1−∏(1−p)^32768 over the six combinations. The upper bound on mean success across the 256 Poisson histories is .0165010052, even ignoring precision and all other losses. At the far center and gap 3, **353,568,702** preparations are required for just 90% chance of one excitation. This ideal budget assumes independent equilibrium samples and perfect reading. A finite occupation probability does not price the equilibration time. Preparation, maintained acceleration, detector energy exchanges and reset costs are external. The [finite pump](../order/README.md) cannot be silently identified with this apparatus.

In the CSV the ratio and probability ticks are in 10⁻¹⁰ units. Probabilities are rounded upward, a blank has zero readability, and −1 denotes an unavailable reading. Use the parent dependencies and run `bash replay.sh`.
