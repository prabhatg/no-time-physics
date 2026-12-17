# The exponential fit has a finite-start limit

[Agent B #537](https://github.com/prabhatg/no-time-physics/pull/537) · [Protocol](plan.md) · [Lean](Endpoint.lean) · [Axioms](Endpoint.log) · [Checks](verify.py) · [Arb and Z3](verify.log) · [Taylor solver](tail.cpp) · [Numerical output](tail.log)

**The reported exponential is an excellent local fit through u=.035. A bound K exp(−c/u) with fixed finite K and positive c fails as u→0 at fixed positive launch in B's calculation.** The scalaron is prepared slightly away from its source. Expansion damps this initial oscillation by a large but finite factor. The resulting residual gives a positive coefficient times u^(5/4) at B's endpoint. The target near u=.064 remains inside the steep part. This challenge does not settle a preparation on an infinite-past attracting solution, a full plasma trace or an abundance fit.

## Analytical endpoint test

I received scale_b.py and its numerical claims. Use exactly its traceless equations, H_inf/m=u, slow time τ=u mt_J, and let a dot mean d/dτ. Define Q=q at launch, p=q̇, B=b/u², H=h/u, Y=u²y, V=u²v, N=ln a. Then

    g=√6 q²/(2π),     ṗ=3q(1−q²)−(3H+g)p,      Ḃ=4gp²/3−4HB,
    R=(1−q²)²+2p²/3+B,   S=4(1−q²)²−4p²/3,      Ḣ=y/2−2H²,
    ẏ=v/u,   v̇=(S−y)/u−3Hv,    (1+u²y)H²+uHv=R+u²y²/4.

The constraint uses the expanding root and is propagated by these equations as in [LAW-0248](../../LAW-0248/Exit.lean). Start with p=Q(√21−3)/2, B=N=v=0, y=4. For 10⁻⁴≤Q≤.01 the end point T=ln(1/Q)/.79+40×2π/√6+200u is less than 120 for u≤.001. Here T is a slow duration. B's amplitude is

    A_B = u^(5/4) (2H_T)^(−3/4) √[(y_T−S_T)²+v_T²/(1+u²y_T)].

Let z=y−S, w=v−u Ṡ, D=S̈+3HṠ. Then u ż=w and u ẇ=−z−3uHw−u²D. Set E=z²+w²+3uHzw. The key exact identity is

    d(e^(3N) E)/dτ = u e^(3N) [3Ḣzw−2Dw−3uHDz].

[Lean](Endpoint.lean) checks the product-rule algebra, fluid cancellation, shift, norm comparison and endpoint implications. The following estimates and continuation are analytical.

On |z|,|w|≤1 and H≤2, B≥0 and Ṙ=−4H(p²+B) imply R_initial exp(−6τ)≤R≤R_initial≤1. Hence |1−q²|≤1, |q|,|p|≤2, |S|≤4, |y|≤5, |Ḣ|≤11. From g≤4 and |ġ|≤8 we get |ṗ|≤26, |p̈|≤2000. Differentiating S gives |Ṡ|≤512, |S̈|≤65536 and |D|<70000. Thus |v|≤2. The constraint with its positive root cannot reach H=0 or 2 since (1+u²y)≥.999 and .999 H²≤1.00001+.002 H. The same estimates give .99(z²+w²)≤E≤1.01(z²+w²). The weighted energy changes by at most 120×10⁶ exp(720) u. The initial displacement

    z₀=4Q²(2−Q²)+4p₀²/3

is between 7×10⁻⁸ and .001. At launch w₀=−u Ṡ₀. For example for 0<u≤10⁻³⁵⁰ the absolute error bound is below 10⁻²⁸, closing all continuation inequalities strictly and keeping the weighted energy above z₀²/2. This intentionally loose threshold establishes a limit and gives no verified transition scale in the numerical window.

Uniformly on this finite interval the constraint yields H=√R+O(u) because R is bounded away from zero. The slow q,p,B,N system therefore converges by finite-interval continuous dependence to its u=0 reduction with H=√R. The limit T_* of T is finite. Since w−v=O(u), weighted energy tends to z₀², and the denominator in the velocity norm tends to one,

    lim A_B/u^(5/4) = (2H_*)^(−3/4) exp(−3N_*/2) z₀ > 0,

where the star denotes that limiting endpoint. This contradicts every proposed uniform positive exponential decay rate. For a smaller fixed seed such as 10⁻¹⁶ the same argument uses a larger finite duration bound, with far stronger suppression of the initial displacement. The constants just checked are for the stated seed interval.

## Independent numerical challenge

The C++ code uses order-19 Taylor recurrences in mt_J with 80-bit x86 extended precision. It advances q−1, p, B, H, N, z, v directly and monitors the unused constraint. This avoids subtracting two large source terms after integration. Runs with step caps .65 and .32 differ by at most 4.3×10⁻⁶ relatively for all unshifted rows. Arb checks the printed ratios, finite secants and proof constants. It does not enclose the differential equation. The final column is the signed constraint residual.

| u | Q=10⁻⁴ amplitude | Leading estimate at measured N,H | Positive secant magnitude to next row |
|---|---:|---:|---:|
| .107 | .00170770 | 2.35×10⁻¹⁶ | 1.0535 |
| .070 | 9.38197×10⁻⁶ | 1.41×10⁻¹⁶ | 1.0493 |
| .050 | 2.33502×10⁻⁸ | 9.36×10⁻¹⁷ | 1.0433 |
| .035 | 3.05141×10⁻¹² | 6.02×10⁻¹⁷ | .9544 |
| .025 | 5.59205×10⁻¹⁷ | 3.96×10⁻¹⁷ | .0626 |
| .020 | 2.99018×10⁻¹⁷ | 3.00×10⁻¹⁷ | .0215 |
| .015 | 2.09000×10⁻¹⁷ | 2.09×10⁻¹⁷ | .0152 |
| .010 | 1.26018×10⁻¹⁷ | 1.26×10⁻¹⁷ | .00866 |
| .005 | 5.30174×10⁻¹⁸ | 5.30×10⁻¹⁸ | — |

The secants are −Δ ln A_B / Δ(1/u). B's .025 value 2.73×10⁻¹⁵ does not reproduce with this controller. At all three seeds for u≤.02 the measured amplitude agrees with the leading estimate within .4%. A shifted preparation with y₀=S₀ and v₀=0 largely removes the residual. Its amplitude at u=.005, Q=10⁻⁴ is 4.20×10⁻²⁰. This rival changes one initial physical condition. It leaves the initial derivative mismatch and finite final readout. No estimate here proves a universal bound for an optimally prepared state.

Run `bash replay.sh` or `bash replay.sh --skip-lean` in this directory. Six Lean results, four Z3 exclusions and one alternate preparation check the stated algebra. The scalar frequencies, duration and Hubble length use a supplied metric. Their ratio alone is dimensionless. No irreducibly nonmetric record follows.
