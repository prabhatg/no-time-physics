# Positive controls and the cost of a shared bias

[Data](pairs.dat) · [Half-plane test](projection.py) · [Certificate](projection.log) · [Coherent solver](joint.py) · [Scores](scores.log) · [Physical domain](../domain.md)

Assume zero-mean second-order exchangeable marks, so their diagonal variance is v and every distinct pair has covariance c. For arbitrarily large samples, positivity requires 0≤c≤v by the difference variance and variance of the sum. At fixed count N the sum has variance (v−c)N+cN². Thus this class of correlations adds a volume-independent density scale to the white-noise term. With Poisson N, averaging adds c times the mean count to the linear coefficient. Absorb that in β². Equivalently condition on the count or work with a continuum white measure plus a common random offset. A coherent random offset is not sampled many times by observing one universe. In fixed volumes the covariance is c M⁸+β²M⁴V₁₂/(V₁V₂). Disjoint pairs isolate the offset in an ensemble. After conditioning on the shared offset the local covariance alone cannot determine it. Correlation depending on actual order intervals escapes the exchangeability assumption.

In H² units let T=β/(3√V), b=M²√c/3. Three different homogeneous pressure prescriptions result from setting the density to T, √(b²+T²)−b, or √(b²+T²). Each postulates the RMS as a positive fluid. Conservation sets its pressure. In a given realization a constant *signed* bias can instead be removed before taking the fluctuation variance. That leaves T. No unimodular principle selects subtraction after averaging.

## A prior-independent distance bound

The [analytic proof](../math/README.md) for either of the first two cases gives n≥3/2. Integrate H(z)/H(t)≥[(1+z)/(1+t)]^(3/2) to obtain DM/DH≥A=2(1+z)(√(1+z)−1). For each [DESI DR2 II Table 1](https://arxiv.org/html/2503.14738v2) pair m,h in units of rd, minimize the Gaussian loss over the half-plane m_true≥A h_true. Projection onto the normal gives

    χ² ≥ Σ max(0,A h−m)²/(σₘ²+A²σₕ²−2 A Corr σₘ σₕ).

This even allows unrelated distances at each bin. With the six printed pairs and independent bins, Arb gives ≥333.8302 for training and ≥418.0684 for all, with the reserve 9.178 standard deviations below the bound. The weaker [q≥0 result](../drift/README.md) has a very different significance. The printed errors are a working likelihood, without a tail calibration at these large residuals.

## Retaining the constant

For the third case keep b. Neglect radiation for this low-z control, as in #588. Define f=β/βᵣ and ℓ=ln a+ln(b/H₀²Ω)/3, with the log argument understood as b/(H₀² Ω). Set d=exp(3ℓ), C²=f²∏uⱼ/1680=(T/H²)². The density fraction X obeys X²=C²+d²(1−X)². Advance the [four moment equations](../math/README.md) from the dust asymptote using n=1.5(1−X)+u₃ C²/(4X). For each ordinary matter fraction invert X=1−Ω for the present ℓ. This calibrates b. On the regular trajectory X increases from f βᵣ/βₘ. Numerical inversion checks monotonicity on the retained mesh and E(0) normalization. The β=0 amplitude limit with no fluctuating term is U, at f=0. Direct nested quadrature of the past cone agrees to relative 2×10⁻⁸ at three checks. For Ω=.3, f=.4, b/H₀²=.68385 and q₀=−.51666. The independent scale needed to achieve this is supplied by flatness.

Log evidence ratios to U with uniform B=c_light/(H₀rd) and Ω conditional on allowed f follow. The primary box is Ω=.15 to .50 and B=20 to 40. The wider box is Ω=.1 to .6 and B=15 to 45. U uses two coordinates. The retained model adds f. Integrate B analytically with Arb conditional on templates, then Ω and f by Gauss quadrature.

| f prior | Box | Train | All | Reserved predictive |
|---|---|---:|---:|---:|
| 0–1 | primary | −1.578 | −1.922 | −.344 |
| 0–1 | wider | −1.575 | −1.922 | −.347 |
| 0–.1 | primary | −.069 | −.096 | −.027 |

The jointly normalized physical rectangle instead gives −1.862 all-data for the primary box, −1.811 for the wider one. Resolution changes shift log ratios by about 10⁻⁹, a numerical check. The constant permits acceleration and recovers U when fluctuations vanish. The data offer no reward for the extra parameter. These are positive-envelope controls. The [signed model](../signed/README.md) keeps the full noise and includes radiation.
