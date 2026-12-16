# A positive spectrum requires alternating coefficients

[Forecast](plan.md) · [Lean](Hops.lean) · [Calculations](moments.py) · [Enclosures](moments.log) · [Replay](replay.sh)

**Result.** In the 91-group model a single positive pole fitted to the first two coefficients gives a smaller relative error at squared frequency Q=2 than the direct five-term expansion. A stronger rival retains the flat photon cut, soft normalization and first four coefficients. Its exact response differs by less than 1.58 parts per billion at every Q≥2, yet its next coefficient provably differs. These are synthetic comparisons of possible scalar stress measures. They do not predict new particles.

## Expansion with a signed remainder

Assume a finite positive measure dν=t²dμ supported on 0≤t≤U. Interpret t as squared mass and Q as squared Euclidean momentum or squared positive Laplace frequency in the supplied tower units. Write Mⱼ=∫tʲ dμ, J(Q)=∫dν/(Q+t). For Q>0 and n≥0 let

    Sₙ(Q) = Σ_{k=0}^{n−1} (−1)ᵏ M_{k+2} / Q^{k+1}.

**Proved in Lean.** [Hops.expansion, bound and converges](Hops.lean) telescope under an arbitrary finite positive measure with measurable bounded t and establish

    J−Sₙ = (−1)ⁿ ∫ (t/Q)ⁿ/(Q+t) dν,
    |J−Sₙ| ≤ M_{n+2}/Q^{n+1},
    Sₙ → J for Q>U.

The bound follows from 1/(Q+t)≤1/Q. Bounded support controls the convergence by a geometric sequence. In the code Hops.M ν t k is M_{k+2}. These checks include integrability. Identifying the ν measure with a physical stress tensor requires an additional model. The power of 1/Q has a convolution representation. Turning that representation into a claim about actual intermediate events requires a composition rule and resolved observations.

**Proved monotonicity and certified finite witnesses.** Hops.increasing gives QJ nondecreasing. For n=2,4 the extrapolation Q Sₙ is negative at Q=1/8. For n=3,5 it decreases from Q=1/8 to Q=1/4. Both are forbidden by the positive Stieltjes model. In general for n≥2 and nonzero highest moment, Q Sₙ diverges at zero with one sign or the other, contradicting nonnegativity or monotonicity. These are tests of extending a truncation beyond its convergence range. No negative spectral mass is needed in J itself. The positivity statement applies to J with the stipulated subtraction, and establishes neither a positive quantum state for site fields nor a stable full propagator.

## Recalculated moments

Keep the [LAW-0217 parameters](../../LAW-0217/mass.md) via unchanged rows.py, scan.py and magnetic.py. The supplied soft coefficient is B=8 ln 2/3. Include dt/(3B) on [0,1] and each j β³ dt/B on [a,Uᵢ] where β=√(1−a/t). The letter Uᵢ denotes the row top. To evaluate the kth moment, put y=β(Uᵢ), C₀=2 atanh y, D₀=2(atanh y−y). Use

    Cₖ = ∫ t^{k−1}/β dt,       Dₖ = ∫ t^{k−1} β dt,
    D_{k+1} = (Uᵢ^{k+1} y − a Cₖ/2)/(k+1),
    C_{k+1} = D_{k+1} + a Cₖ,
    ∫ tᵏ β³ dt = (Uᵢ^{k+1} y³ − 3a Dₖ/2)/(k+1).

Here every integral runs from a to Uᵢ. The recurrences follow analytically by parts using dβ/dt=a/(2βt²).

| Power of 1/Q | Signed coefficient | [Arb absolute radius](moments.log) below |
|---:|---:|---:|
| 1 | +.06504655897 | 1.1×10⁻¹² |
| 2 | −.045556987482 | 2.3×10⁻¹³ |
| 3 | +.0361154272764 | 4.7×10⁻¹⁴ |
| 4 | −.0300612219676 | 5.1×10⁻¹⁴ |
| 5 | +.0257629621544 | 8.8×10⁻¹⁵ |
| 6 | −.0225421709727 | 2.5×10⁻¹⁴ |

**Certified and numerical checks.** Direct mpmath integrals at midpoint parameters agree within 2×10⁻¹⁰ relative. These share the input rows only. Independently compare the historical closed-form integral using t²/(Q+t)=t−Q+Q²/(Q+t) against the adjacent 62- and 63-term enclosures, then intersect. The calculated signed values below refer to positive J. In H=M₁−J every noncontact sign reverses.

## Four coefficients impose a narrow envelope

**Analytical argument with Lean identity, Z3 sign and Arb certificates.** Write m,n,o,p,r for M₂ through M₆ and take support [0,1]. The one-pole approximation S=m/(Q+n/m) is a lower bound by convexity. To get a sharper approximation define

    b=(mp−no)/(mo−n²),    c=(np−o²)/(mo−n²),    P(x)=x²−bx+c.

The roots u≈.27883464, v≈.85385745 and weights (vm−n)/(v−u), m−(vm−n)/(v−u) are strictly positive. This two-pole response T is exact on moments 0 to 3 of ν, since ∫P dν=∫tP dν=0 and division by P reduces a cubic to a linear polynomial on integration. By [Hops.twoPoles](Hops.lean) the difference

    1/(Q+x) − P(x)²/[(Q+x)P(−Q)²]

is a cubic polynomial in x. Its value at each node is the exact kernel. Hence J−T is the integral of the subtracted nonnegative term. This is also a lower bound on J for any positive ν with the same four moments. The two-pole M₆ deficit equals ∫P²dν=r−bp+co≈.000311396, or **1.208698%**. T need not preserve M₀, M₁ or the photon density.

For an upper bound W use nodes 0, a=(o−p)/(n−o) and 1 with weights matching m,n,o as calculated in [moments.py](moments.py). Then ∫x(x−a)(x−1)dν=0 guarantees the fourth coefficient. Replace P(x)² above by x(x−1)(x−a)². The polynomial division again gives degree three. The remainder now has nonpositive sign on [0,1] by Z3. This class allows an atom of ν at zero for the upper envelope. It may be broader than the physical class dν=t²dμ.

The difference W−T has a monic degree-five denominator and decays like Q⁻⁵ by its four matched coefficients, so its numerator is the constant K equal to the two quadratures' difference in fourth moments of ν. Consequently

    (W−T)/T = K/[Q(Q+a)(Q+1)(mQ+mb−n)].

All denominator factors increase and mb>n. The [Arb](moments.log) upper bound at Q=2 is .000290165. For every Q≥2 the entire admissible response interval therefore has relative width less than **.029017%**. At Q=40 the first attempt to order direct interval subtractions failed from overlapping enclosures. The [refinement](refinement.md) uses the exact width formula and sums the positive P² error integral between its own adjacent geometric truncations. This avoids cancellation of neighboring response estimates.

| Q | J | Five terms excess / J | One pole deficit / J | Two poles deficit / J |
|---:|---:|---:|---:|---:|
| 2 | .02433057664 | .01003472 | .00997118 | .00012199 |
| 4 | .01388185932 | .00032451 | .00311703 | .00001155 |
| 10 | .00608243225 | 3.404×10⁻⁶ | .00057998 | 3.910×10⁻⁷ |
| 40 | .00159824366 | 3.4×10⁻⁹ | .00003932 | 1.775×10⁻⁹ |

**Exploratory numerical boundaries, certified endpoints.** The one-pole relative deficit crosses 1% for Q between 1.9963558 and 1.9963561. The five-term relative excess crosses between 2.0014043 and 2.0014046. For monotonicity, (Q+n/m)J has derivative ∫(t−n/m)/(Q+t)² dν≤0 by subtracting the denominator weight evaluated at the mean t, with strict sign for a spread. The positive five-term relative error scales as Q⁻⁵ times ∫t⁵/(Q+t)dν divided by J. Its logarithmic derivative is at most −4/Q by −J′/J≤1/Q. These derivative arguments are analytical.

## Keeping the photon and both soft moments

[Additional challenge](soft.md). Subtract the known photon cut from μ and call the remainder η. Construct the monic cubic R orthogonal to 1,t,t² under η by solving the order-three moment equations. Sign brackets give three distinct positive roots in [0,1]. Match the first three moments by positive weights on these nodes. The roots and weights are certified by interval linear solves in [moments.py](moments.py). Polynomial division now matches all η moments through degree five, because the quotient has degree at most two. Restoring the same photon cut gives identical M₀ through M₅ including both soft inputs. The held-out M₆ differs by Δ=∫R²dη≈1.091×10⁻⁹, strictly positive.

Apply the polynomial interpolation argument to R² and use the two shared soft moments in t²/(Q+t)=t−Q+Q²/(Q+t). The deficit in J is Q²∫R(t)²/[(Q+t)R(−Q)²]dη. Since |R(−Q)|≥Q³ and J≥M₂/(Q+1), its relative size is at most Δ(1+1/Q)/(M₂ Q⁴), **less than 1.58×10⁻⁹ for all Q≥2**. This rival preserves scalar moments only. It does not preserve the full charged matter spectrum, its thresholds or a gauge action. A sufficiently resolved timelike cut would distinguish continuous support from three isolated poles above the common photon contribution.

All comparisons take frequency, mass calibration and the background flat geometry as inputs. They leave a record-equivalent metric possible. The [eight Lean declarations](Hops.lean) use Mathlib v4.19.0. The quadrature derivation and physical interpretation, including analytic continuation, remain outside Lean. Run bash replay.sh with the study's pinned environment.
