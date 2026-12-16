# A matched Landau mode reverses the sign

[Forecast](plan.md) · [Finite aperture](finite.md) · [Lean](Landau.lean) · [Checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Independent prediction, A/P/C.** At b=|qB|=240 and either squared Laplace frequency 24 or 32, the normalized first excited transverse response is **above +.0012** for a minimally coupled scalar. Both full [straight Wilson rules](../../LAW-0219/probe/README.md) instead give **below −.00035**. This persists at finite spatial and temporal support with the preparation and readout tolerances below. The negative full Laplace value excludes a positive-energy commutator representation without contact terms. The calculation assumes an external static field, coherent mode preparation and a calibrated response. The field strength is in tower units. This test neither assigns charge to gravity nor identifies actual charged species.

## The positive reference

**A/C.** Keep the earlier stress spectrum as a measure dν(t)=t² dμ(t) of squared masses in [0,1] and average each answer with dν/M₂. All channels have the same positive test qB=b. Work in flat 3+1 dimensions with c=ℏ=1 and prescribed uniform field along z. Assume the action with density |∂ᵤφ|²−|(∇−iqA)φ|²−t|φ|², where u is time and qA=b(−y,x,0)/2. The spatial operator is H=−Δ+i b(x∂ᵧ−y∂ₓ)+b²(x²+y²)/4. The final quadratic term is required by the same derivative as the linear one. Take its nonnegative realization by the closed covariant gradient form. At fixed longitudinal momentum p the transverse functions

    f₀(X) ∝ exp(−b|X|²/4),     f₁(X) ∝ (x−iy) exp(−b|X|²/4)

are eigenfunctions of the transverse part with eigenvalues b and 3b. Direct [symbolic differentiation](check.py) checks both and repeats after the Landau gauge transformation χ=bxy/2. Dropping the quadratic term fails on both. Here fᵢ are normalized in the transverse L² norm, not point sources. For a general real time-independent χ, qA→qA+∇χ conjugates H by exp(iχ). Thus the inverse R=(k²+t+H)⁻¹ and the paired source and receiver transform consistently. Differentiation on test functions yields −R δH R=i[χ,R] along that pure gauge direction. This is a background Ward identity. No quantized Maxwell field, loop identity or backreaction is assumed.

The positive-frequency covariance uses exp(−iEu)/(2E), E=√(H+t), with the opposite-charge field conjugated. The retarded kernel is θ(u)sin(Eu)/E and its Laplace transform in either mode is

    Rₙ(Q,t)=1/[Q+t+(2n+1)b],     Q=k²+p², k>0, n=0,1.

More generally the real part of a matched retarded commutator iθ(u)⟨[O(u),O†(0)]⟩ in a stationary ground state has nonnegative Laplace transform if its spectral integral converges without subtractions. Each transition of energy E>0 with nonnegative weights a,c contributes (a+c)E/(k²+E²), as in [Landau.positive](Landau.lean). The sign applies to the full transform, and does not constrain an arbitrary finite-time truncation by itself.

## What straight phase transport actually propagates

**A/P.** A bare forward massless segment with the straight parallel phase, after temporal Laplace and longitudinal Fourier transformation, has transverse kernel

    W(X,Y) = exp[i b(Y₁X₂−Y₂X₁)/2]
             ∫₀^∞ exp(−Qs−|X−Y|²/(4s)) ds/(4πs).

Indeed at zero field the spatial transform is 1/(Q+|p_perp|²), whose inverse follows by elementary Gaussian integration. The phase has no time or longitudinal dependence. The absolute spatial kernel has integrated mass 1/Q, bounding the operator norm by the same number. A change by a pure gauge again induces conjugation. That alone does not fix the magnetic response.

For clarity, put Z=x+iy, U=Y₁+iY₂, a=1/(4s), c=b/4. Acting on f₀ the exponent in the transverse integral is

    −a|Z|²−(a+c)|U|²+(a+c) Z U*+(a−c) Z* U.

Integrating the two real Gaussians leaves exp(−c|Z|²)/(1+bs). Inserting U* for the first excited state multiplies by (a−c)Z*/(a+c), by differentiation of the same integral. With x=Q/b, y=bs this gives eigenvalues

    b w₀=I(x)=∫₀^∞ exp(−xy)/(1+y) dy = exp(x) E₁(x),
    b w₁=∫₀^∞ exp(−xy)(1−y)/(1+y)² dy = 2−(1+2x)I(x).

Here E₁(x)=∫ₓ^∞ exp(−v)dv/v. [Landau.primitive, decay and transform](Landau.lean) prove the integration by parts on finite intervals and its limit given convergence of I, which follows from exponential domination. [Arb](check.log) uses E₁(x)=−Ei(−x) on x>0. At b=0 the original spatial Fourier modes recover the common free kernel. The Landau wavefunctions themselves depend on b.

For small b, w₀≥1/(Q+b) follows from [Landau.gdiff](Landau.lean). For w₁ the [proved polynomial remainder](Landau.lean) bounds the factor (1−y)/(1+y)² between 1−3y+5y²−7y³ and 1−3y+5y². Integration gives w₁=1/Q−3b/Q²+10b²/Q³ with error in [−42b³/Q⁴,0]. The exact minimally coupled massless answer has coefficient 9 in place of 10 by geometric expansion. The discrepancy begins at the field-squared term even on these matched modes.

## Full massive segment rules

**A/P/C.** For Q>1 the resolved insertion series converges absolutely in operator norm since t≤1 and ‖W‖≤1/Q. The mode eigenvalue is wₙ/(1+t wₙ)≤wₙ by [Landau.wilson](Landau.lean). In the compressed rule the one-hop term gives the same wₙ. The remaining two-hop factor is −G(A)/M₂, with A the endpoint chord square. Its magnitude is at most M₃/M₂ by the uniform-disk cosine expansion. Indeed the even coordinate moments (2j)!/[4ʲ j!(j+1)!] of a unit disk reproduce the [parent series](../../LAW-0218/response.md) at argument √(tA). The absolute mass of two forward sheets with Laplace weight is k⁻⁴. Consequently the compressed correction has operator norm at most (M₃/M₂)/k⁴ on spatial L² by integrating against absolute values. The norm bound uses k even for nonzero p. No diagonalization of this correction is needed. The inherited [moments](../../LAW-0218/spectrum/moments.log) give M₃/M₂≈.70037506.

The negative w₁ also diagnoses the instability of continuing the resolved rule. At t=1,b=40 the denominator 1+w₁ is negative at x=exp(−50) and positive at x=1 by [Arb](check.log). The meromorphic continuation thus has a pole at positive Q because the numerator cannot vanish at a denominator zero. This checks a single channel. It does not apply the high-frequency series outside its convergence range or infer an isolated pole of a continuous mass average.

## How finite can the probe be?

**A/C.** Use the same normalized spatial mode on emission and detection, and a causal impulse. Let Q₀=k². The ideal longitudinal mode p=0 is replaced by √(2/L) sin(πz/L) on [0,L], zero outside, L=100. Its mean p² is π²/L² by the gradient norm. The minimal mode has derivative in Q bounded by 1/Q₀². The bare derivative is bounded by the same number by integrating s exp(−Q₀s). The resolved derivative is bounded by 1/(Q₀−1)² by the denominator estimate. For the compressed upper bound apply this argument to the bare term only and keep the full k⁻⁴ bound on the correction.

Truncate f₁ at bR²/2=25 and renormalize. The lost squared norm is ∫₂₅^∞ v exp(−v)dv=26 exp(−25), so the mode changes in norm by at most twice the square root of this number. At time u the spatial operator norm is ≤u for minimal propagation. For resolved Wilson the sum of absolute sheet weights is ≤Σ u^(2j+1)/(2j+1)!=sinh u, by temporal convolution of the one-leg mass u. Compressed transport has bound u+u³/6≤sinh u. Thus all Laplace operator norms, even truncated, are ≤1/(Q₀−1). Total one-sided allowance on the bounds due to finite spatial support and stopping at time 5 is

    π²/[L²(Q₀−1)²] + 4√(26 exp(−25))/(Q₀−1)
      + exp(−5(k−1))/[2(k−1)] < .00001.

This uses two normalized vectors in each matrix element and the absolute late-time tail. Allow further norm perturbations .001 of each unit preparation and matched receiver, costing .002/(Q₀−1), and .00001 absolute reading error. All allowances are included in this table of **outward-rounded bounds** on the real response divided by M₂.

| b | Q₀ | Minimal floor | Resolved ceiling | Compressed ceiling |
|---:|---:|---:|---:|---:|
| 40 | 24 | .006794 | .004566 | .005782 |
| 40 | 32 | .006457 | .005148 | .005832 |
| 240 | 24 | .001240 | −.001637 | −.000421 |
| 240 | 32 | .001250 | −.001036 | −.000352 |

The sign theorem refers to the ideal full response and also holds for the finite spatial smear with complete time integration. A rival with an unconstrained late-time tail could mimic a truncated negative reading without violating positivity. The calculation assumes full spacetime kernels, and cannot be applied directly to a restricted chord band. Coherent support across a length 100, a magnetic field standard, duration gate, impulse, phase and readout precision are all externally supplied. A statistical shot budget and a construction from order-only records remain open. A fundamental metric is allowed.

**Audit.** Seven theorems use Mathlib v4.19.0. The Gaussian reduction, spectral theorem, integral convergence, mode projection and physical interpretation are analytical. SymPy checks the exact eigenfunctions, Z3 the listed algebra and Arb the bounds. During formalization the continuity and at-infinity arguments needed explicit function types and interval-integrability instances. Run [the driver](replay.sh) with the study environment. No experimental data were used.
