# A transient that exceeds the thermal pressure bound

[Protocol](plan.md) · [Synthetic calculation](score.py) · [Results](score.log) · [Follow-up](extension.md) · [Interval check](counter.py) · [Agent B #502](https://github.com/prabhatg/no-time-physics/pull/502)

**An absolute curvature calibration matters more than counting more samples.** The lightly loaded leaf at the reference peak has C=R_L/(3H_L²)≈1.138. For a flat Einstein cosmology with zero vacuum term, any positive-density bath with total P≥0 and any additional positive conformal radiation give C=(e−3P)/(e+e_rad)≤1. Z3 verifies this inequality and finds an exception for negative pressure even with positive bath enthalpy. This null includes conventional running QED, QCD, the crossover and massive thresholds when total pressure stays nonnegative. See [the thermal comparisons](../../LAW-0233/thermal/README.md). No assumption that their curves match the temperature of the tracer is needed. A vacuum term, a scalar with potential energy or unconstrained stress can evade the test.

## Joint records

We use the LAW-0233 reference split e_L/e_R≈.008678 and E/p=10.36560 at the central tag. Define s=ln(T_free/T★) by an independent collisionless tracer redshifting as 1/a_L. It needs a calibrated spectral standard. Set s=−.3,−.2,…,.3. The model solves for y_L at given y_R by Newton iteration, evaluates the lapse analytically and interpolates in s=ln(E/p)/4−ln y_L plus a constant. The target uses the fixed action. It gives

| s | −.3 | −.2 | −.1 | 0 | .1 | .2 | .3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| C | 1.0401 | 1.0934 | 1.1263 | 1.1377 | 1.1252 | 1.0837 | 1.0029 |

The first seven readings estimate C=4−Ric(ℓ,ℓ)/H_L² with a unit-energy null ray in the local matter frame. This ideal optical reading requires calibrated angular bundles and local Ricci focusing. Projected lensing shear by itself is insufficient. The other six are interval means of C, taking adjacent differences of 4s−ln H_L² divided by .1. This follows because d ln H_L²/ds=4−C. Absolute expansion normalization is removed in both models. These readings are different measurements of one geometry.

One complete block has independent errors across target tags, with Gaussian standard deviations .028 for log H_L², .006 for log tracer temperature and .085 for compressed focusing. Within a tag log H_L² and focusing errors correlate at .15. Temperatures are read at known target events with noise on the reported readings. Unknown selection or tag errors require another likelihood. If D is the 6 by 7 forward difference divided by .1, the covariance V has blocks

    V₁₁=.085² I₇,     V₂₂=(.028²+16×.006²) D Dᵀ,     V₂₁=−.15×.028×.085 D.

Thus even independent raw tags induce correlations. For n complete blocks and one common Gaussian offset of width σ shared over all records, the Fisher matrix for the 13 means is (V/n+σ²11ᵀ)⁻¹. For the local two-parameter forecast A C(s+b), sandwich this matrix by the Jacobian of the seven point values and six interval means. At A=1,b=0 and n=1,σ=0 the resulting matrix has diagonal (1402.35,319.85) and off-diagonal −124.80. Projecting out an arbitrary common offset reduces it to diagonal (2.201,307.03) and off-diagonal 9.170. A is a diagnostic amplitude, held at one in the action comparison.

## Power against a composite thermal class and Bayesian sensitivity

Let t be the predicted 13-vector. Enlarge the entire positive-pressure null to arbitrary independent means μᵢ≤1. With Σ=V/n+σ²11ᵀ choose fixed weights w≥0 minimizing wᵀΣw−2wᵀ(t−1) before observations. Then wᵀ(data−1)/√(wᵀΣw) has variance one and nonpositive mean under every allowed null. At the target its mean is z=√(wᵀ(t−1)) by the optimality equations. At zero floor one returned block gives z²=11.840, versus 9.403 for optics alone. Use a one-sided 3σ threshold with 90% power, requiring z≥4.28155. Assume every fifth attempted seven-tag block is flagged missing with no revocation. Count complete batches of five attempts. These are synthetic costs with a stipulated covariance. They do not count independent universes or real observing nights.

| Shared offset width | Attempts for 90% power | Power at that count | log₁₀ BF leaf over pure Einstein radiation | log₁₀ BF lower bound over thermal class |
|---|---:|---:|---:|---:|
| 0 | 5 | .99995 | 1217.31 | 9.526 |
| .03 | 60 | .9022 | 233.31 | 1.868 |
| .10 | No finite exposure for this enlarged null | ≤.0524 | 26.45 | −.390 |

At σ>0 any nonnegative score has z≤(max t−1)/σ. In the enlarged null, shifting t down by max t−1 also gives a single Gaussian competitor bounding any level-controlled test. This floor is marginalized over experiments. It is not a coverage guarantee conditional on a fixed unknown bias.

The Bayesian columns always use **five attempts**, four returned, with the synthetic mean exactly t. A pure Einstein dark-radiation addition has zero trace at all densities. Extra abundance is unidentifiable after removing normalization. The other model uses a uniform b between −.2 and .2, predicting the trace at s+b. E/p runs from 1.318 to 140.693, within the reference sign window. Viability beyond the quadratic sign tests is assumed. We integrate exp[−(t−t_b)ᵀΣ⁻¹(t−t_b)/2] over this prior. The thermal column bounds every proper prior on the enlarged means by the maximum likelihood exp(−z²/2), attained at μ=t−Σw. The pure-radiation comparison is easy because it disallows any trace. The lower bound can be uninformative. These are design sensitivities conditional on the specified peak family and error law. Jointly doubling background sampling and quadrature changed the log₁₀ results by less than .001. No measured evidence for a new sector follows.

## An exactly degenerate thermal history under a shared bias

The offset is physically demanding. It requires both a bias in optical C and a matching drift in the expansion versus temperature slope. A constant error in the normalization of H cancels. If such a shared offset δ is allowed, define an Einstein total density and pressure in central-density units by

    e(s) = H_L²(s) exp(δs) / H_L²(0),     P(s)=e(s)[1−C(s)+δ]/3.

Conservation de/ds=3(e+P) holds identically. Subtract dark radiation R=.01 exp(4s) and R/3 from the total density and pressure. A residual barotrope with positive pressure, monotonic density and 0<dP_bath/de_bath<1 is sufficient to realize this background. A zero-chemical-potential equilibrium temperature can be chosen proportional to (e_bath+P_bath) exp(−3s), independently of the collisionless tracer. Its microphysics is free. Adding δ to the reported trace and interval slopes exactly recovers the predicted records.

δ=.15 fails the sampled sound test. **δ=.30 passes continuously** on −.30≤s≤.30. This value was chosen after scoring. [Arb](counter.log) verifies the inequalities for the entire interval and C>1 without relying on the interpolant. It encloses y_L by interval Newton at each y_R using the same ratio equation as the [parent certificate](../../LAW-0233/certificate.md). For 1.3≤y_R≤2.4 the derivative in y_L is positive throughout y_L≥1, giving one continuous branch. We bound the tracer origin by bracketing E/p=10.36560, check monotonicity and use derivatives with respect to ln B. For X=3H², qᵢ=X+3yᵢ(yᵢ−1), jᵢ=6yᵢ−3+2qᵢ/yᵢ, the differentiated equations are jᵢ yᵢ″=−X″−4qᵢ′−jᵢ′yᵢ′ and X″=(p/r)Σ[6yᵢ(yᵢ′)²+3yᵢ² yᵢ″]. Dividing C′ by −w_L gives dC/ds. The residual derivative inequalities are checked before division. This rival absorbs the homogeneous experiment, leaving independent clock calibration, pressure and directional perturbations as necessary next tests.

Times and lengths enter through the supplied metric expansion, tracer redshift and optical geometry. Counting successful blocks derives neither. A fundamental metric with identical records is allowed. Run **bash replay.sh** with the parent package versions.
