# A certified rate crossing for a specified gas

**For the seven colored fermions, the inherited equilibrium rate crosses H once on 1–537 TeV.** A narrow mathematical bracket does not fix the temperature of the Universe. The calculation assumes a previously prepared radiation bath and a thermal-shaped perturbation. It is independent of any claim that the simulated waves reach that state.

[Design](design.md) · [Arb calculation](cross.py) · [Output](cross.log). Run `bash replay.sh` with python-flint 0.9.0. The closure and numerical estimates were known from [LAW-0269](../../LAW-0269/kinetics.md). The closed integrals, derivative tests and exclusion of other crossings within this domain are new here. Analytical identities below feed 200-bit Arb bounds. This is independent of the parent's SciPy solver and piecewise integral bounds.

| Equilibrium prescription | Unique crossing in GeV | Visible gₛ | Instantaneous ΔN |
|---|---:|---:|---:|
| Hybrid, heavy color | 4968.2566–4968.2567 | 124.52493 | .02180209 |
| Sterile scalar partners excluded from bath, heavy color | 4945.8164–4945.8165 | 116.54033 | .02381615 |
| Hybrid, add L scattering | 4196.2894–4196.2895 | 122.91835 | .02218286 |
| Also include hard light cut | 4091.1877–4091.1878 | 122.74651 | .02222428 |
| Instead triple that hard cut | 3807.5178–3807.5179 | 122.34167 | .02232239 |

These digits test the fixed equations. The light channel variations are sensitivities, not a controlled uncertainty on real plasma transport. ΔN=(4/7)(10.75/gₛ)^(4/3) assumes one equilibrated relativistic real field decoupling instantly with no later heating and no nonthermal survivors. A fundamental metric providing the same records is allowed. Time uses the supplied Hubble law and the spatial mode density uses calibrated volume and temperature.

## What makes 124.52?

| State | Multiplicity | gρ | gₛ |
|---|---:|---:|---:|
| Standard Model, massless approximation | 28 Bose + 90 Fermi | 106.75000 | 106.75000 |
| L Dirac doublet, 1.1 TeV | 8 | 6.97483 | 6.96289 |
| Two Q Dirac doublets, 30 TeV | 48 | 3.40532 | 2.88140 |
| D and two U Dirac triplets, 100 TeV | 36 | .00002707 | .00002123 |
| L scalar partners | 8 | 7.95093 | 7.93061 |
| D scalar partners | 12 | .00000902 | .00000708 |

The axion adds 1 to gρ for H, excluded from the visible entropy. The assumed bath omits any residual radial gas, spectator energy and sterile partners. Omitting L *scattering* in the first row of the rate table does not remove the charged L states from the equation of state.

For each degree of freedom at z=M/T the ideal-gas sums are (15/π⁴) Σ(3pⱼ+dⱼ) for gρ and (15/π⁴) Σ(3pⱼ+3dⱼ/4) for gₛ with pⱼ=z² K₂(jz)/j², dⱼ=z³ K₁(jz)/j. Alternate signs for fermions, beginning positive. The integral representation of K implies Kν((j+1)z)≤exp(−z)Kν(jz), so the absolute remainder is bounded by the last positive energy term divided by exp(z)−1. Both gas counts increase with T because the energy integral at fixed y=E/T is proportional to ∫ y²√(y²−z²)/(exp y ±1) dy above z and the pressure uses (y²−z²)^(3/2)/3. The entropy uses their positive sum.

## Closed thermal integrals

Take Mₚ=2.435×10¹⁸ GeV and f²=.938272 GeV × Mₚ. Let g=1+gρ. Use [the parent tree amplitudes and matched coupling](../../LAW-0269/heavy/README.md) with α⁻¹=8.47+[7 ln(T/91.19)−(8/3)ln₊(T/30000)−(2+h/3)ln₊(T/100000)]/(2π), temperatures in GeV, h=1 hybrid or h=0 sterile, ln₊ clipped below at zero. The ratio Γ/H is α Σ n M²(C+A) divided by 2π²(f²/Mₚ)T√(gπ²/90). Use four 30 TeV and three 100 TeV flavors. The L addition replaces α by .013625 and counts one 1.1 TeV doublet. The light option adds the parent's finite angular cut, with the identical rounded ζ(3) input, and coefficient proportional to α³T² before division. No claim is made for the local hard operator above the heavy thresholds. The heavy-only sign already suffices there.

Put p=z²/x² and W=−ln p−(1−p)−(1−p)²/2. C integrates (x²−z²)W K₁(x) from z to infinity. A integrates 2x² acosh[x/(2z)] K₁(x) from 2z. Write Kν for Kν(z) below. Integrating by parts with (x²K₂)′=−x²K₁ and substituting x=2z cosh t yields A=8z²∫ cosh²t K₂(2z cosh t) dt from zero to infinity. Changing to half-sum and half-difference variables in the product of two whole-line representations Kν(z)=½∫ exp(−z cosh u+νu)du gives

    Kμ Kν = 2∫₀^∞ K_{μ+ν}(2z cosh t) cosh[(μ−ν)t] dt.
    A = 2z²(K₁²+K₀K₂).

For C put H₀=∫_z^∞ K₀(x)dx/x. Bessel differentiation expresses the three integrals with kernels K₁(x)/x², K₀(x)/x³ and K₁(x)/x⁴ as P=(K₁/z−H₀)/2, Q=(K₀/z²−P)/2, S=(K₁/z³−Q)/4. Expand W and integrate the logarithmic terms by parts to get

    C=2(zK₁+2K₀)−2z²H₀−3z²K₂/2+7z²K₀/2−5z⁴P/2+z⁶S/2.

With l=ln(z/2)+Euler's constant, bⱼ=(z²/4)ʲ/(j!)² and Hⱼ harmonic numbers for j≥1,

    H₀ = l²/2+π²/24 + Σ_{j≥1} bⱼ (l−Hⱼ−1/(2j))/(2j).

This follows by integrating K₀=−l+Σ bⱼ(Hⱼ−l), the regular logarithmic series from the modified Bessel equation. The integration constant follows by subtracting the small-x expansion from the Mellin integral 2^(s−2)Γ(s/2)² at s=0. That integral follows by integrating x first in the whole-line representation. For z≤41 and |l|<20, omitted terms after j=100 have multiplier below one in absolute value and bⱼ ratio below .042. The code adds radius 2 b₁₀₀. For z>40 the two integrands together are bounded by 4x³exp(−x)/z on x≥z. Here K₁(x)≤exp(−x) follows by cosh t≤exp(t²/2) and cosh t≥1+t²/2 in the prefactor and exponent respectively.

## Excluding additional roots

For 1000≤T≤5500 the bound dg/d ln T<100 follows directly from the per-state derivative

    (15/π⁴) z² ∫₀^∞ y/(exp y ±1) dq,   y=√(q²+z²).

For L use y/(exp y−1)≤q/(exp q−1) and z≤1.1. For the other 96 states use (q+z)/√2≤y≤q+z. The upper bound is (15/π⁴)z²(2+√2 z)exp(−z/√2)/(1−exp(−z)), decreasing for z≥30000/5500. Combining gives <95.58.

In both thermal integrals scale x by z. The logarithmic temperature derivative of the integrand including dx now gives −2+x K₀(x)/K₁(x) times that integrand. Integration by parts gives K₁(x)=x∫ sinh²t exp(−x cosh t)dt≥2x(K₁(x)−K₀(x)). The heavy-only log slope of Γ/H thus exceeds 1.41 after accounting for the explicit 1/T, running and gas. Endpoint signs prove uniqueness there. Above 5500 through 537000 the unscaled kernels C,A increase with T. Divide into the six intervals in the log, combine the left kernel with right α and T and g≤208.25. Even the smallest lower bound exceeds 1.31. Extrapolating these equations formally to 10¹⁰ GeV yields Γ/H<.259 in the heavy-only cases. The extra mathematical crossing lies outside the tested range and need not be physical.

For the extensions, adaptive bisection bounds Γ/H on entire subintervals outside the bracket. Use monotonicity of C,A and the temperature powers, monotonic α, and anchor g at the nearest root endpoint with the above derivative bound. Inside each bracket [a,b] we check a positive log slope. D denotes d/d ln T. We use

    DC=2[z²(2H₀−3K₀/2+2z²P−z⁴S/2)+z²K₂−3z²K₀+3z⁴P/2−z⁶S]
    DA=2z³K₁(K₂+3K₀).

Indeed the differentiated C kernel is 2[z²W+(x²−z²)(1−p)²]K₁(x) at fixed x and zero at the moving endpoint. Its positive parts divided by z² are nondecreasing with T. Likewise DA/z³ is nondecreasing. Thus D(C+A)≥(a/b)³ times its value at a. The light T² term is direct. The script uses the most negative coupling derivative, divides the resulting positive lower bound by the upper numerator, then subtracts the denominator slope bound. All three extended brackets have log slope above .43. This proves a unique crossing for each named equilibrium prescription on the stated interval, not unique physical freeze-out of a general distribution.
