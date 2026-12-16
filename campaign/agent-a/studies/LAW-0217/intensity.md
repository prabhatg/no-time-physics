# Absolute count and exposure in chart units

[Exploratory forecast](intensity-plan.md) · [Exact arithmetic and Arb](intensity.py) · [Log](intensity.log) · [Record readers](records/README.md)

**Analytical result with certified constants.** Fix the form, unit lattice, [Palm law](chart.md) and height profile. The unknown intensity multiplier is

    λ = L(2,χ₄)/(2 L(3,χ₄) ζ(4)) ≈ .436709404069.

Thus the hard [1,2] density is 15λ/4≈1.63766026526, the (0,2] density is 4λ≈1.74683761627. A global scaling of spacetime by ℓ divides both by ℓ⁴. Neither λ nor this calculation chooses ℓ in physical units.

## An arithmetic determination without the six-dimensional covolume

Start at height b with a partner of height c. For n≠0 let m=|n|. Drop primitivity temporarily. The integer j exists uniquely iff 2m divides v². Under the uniform shear z the translates v+n z from each good residue tile ℝ⁴ once before Λ. This gives constant density r_m in y′, the fraction of good residues modulo 2m. Define χ₄ to be zero on even integers and alternating +1,−1 on odd residues 1,3 modulo four. Then

    D_m = 2m r_m = Σ_{q|m} χ₄(q) φ(q)/q².

To see this insert additive characters for the congruence and reduce each frequency to denominator q dividing 2m. The normalized four-fold sum for a reduced numerator a is G conjugate(G)³/q⁴, with G=Σ exp(2πi a k²/q) over k modulo q. For odd q, the invertible change (k,l)→(k+l,k−l) gives |G|²=q. Also conjugate(G)=χ₄(q)G. For an odd prime this follows by counting roots using the quadratic character and replacing k² by its negative in the character sum. For higher prime powers summing the final digit forces divisibility by the prime and gives G(p^e)=p G(p^(e−2)) with a fixed. Combine coprime moduli by Chinese remaindering, which merely changes the unit numerators. For 2-adic exponent one the sum vanishes. For exponents two and three it is 2(1+i^a) and 4 exp(2πi a/8) respectively. At exponent ≥4 the odd terms cancel under shifting by a quarter period and the even part gives twice the sum two exponents lower. Thus for 4 dividing q the square of G is purely imaginary, and opposite numerators cancel. This leaves the displayed divisor sum, including the constant character.

Remove common factors l of j,v,n by Möbius inversion. The dilation y′→l y′ costs l⁻⁴ and n is divided by l. The primitive version of D_m is therefore

    P_m = Σ_{l|m} μ(l) l⁻³ D_{m/l}.

[Integer convolution](intensity.py) checks every residue count and inversion through m=40. For example P₃=20/27 while P₅=144/125. The Cesàro mean is

    P̄ = (Σ μ(l)/l⁴)(Σ χ₄(q)φ(q)/q³) = L(2,χ₄)/(ζ(4)L(3,χ₄)).

Indeed each divisibility indicator has average 1/(lq), and the resulting absolute series converges. The ratio follows from φ(q)=q Σ_{d|q} μ(d)/d. L(2,χ₄) is Catalan's constant. L(3,χ₄)=π³/32 follows by twice integrating the Fourier series Σ sin(kx)/k=(π−x)/2 on (0,2π) with zero boundary values for the cubic series and evaluating at π/2.

To transform the primitive density P_m/(2m), insert δ(c+b y′²/(2n)) dc and substitute y′=c x. The full non-null Palm measure per dc d⁴x at fixed b is

    Σ_{n≠0} (P_|n| c²/b) δ(x²+2n/(bc)).

For an independent check at large separation, rescale x=R X and divide mass by R⁴. The delta contributes R⁻². The sheets have spacing 2/(bcR²) in X². For continuous compact tests the sheet integral is continuous even at zero, by integrating out spatial radius with factor 2π√((t²−s)₊) and angular averaging. Weighted Riemann sums thus converge by the Cesàro result, first on step functions, then uniformly approximating the sheet integral with the bounded total mass on a fixed interval. The estimates are uniform for b,c in [1,2] by nonnegativity and bounded partial averages. The null component vanishes as R⁻² and the point at zero as R⁻⁴. The limiting density per dc is P̄ c³/2.

Why equate this to ordinary intensity? Take the expected product of counts tested by two continuous compact windows, translate the second by R X and integrate against a smooth compact X weight of integral one. Mixing and finite second moments give the product of means by dominated convergence. The Palm formula computes the same integral using the above rescaling, with the X weight shifted by bounded offsets divided by R. Uniform continuity and the compact mass bound remove those shifts. Cancelling the first mean gives λ=P̄/2. The hard band suffices to determine the universal constant for all profiles. The large-window identification, harmonic sums and unfolding are analytical outside Lean.

## Three predictions beyond ratios

1. In a small hard-band diamond with independent visibility the [factorial clock](records/README.md) reads T²=(2C_raw/ρ)(E N)²/E[N(N−1)]. The prefactor is **1.26477764370** in chart units. Uses a ratio of ensemble moments. The empirical factorial estimate has infinite variance despite finite count variance.
2. For the first spacelike sheet n=1 one has P₁=1. Multiplying the Palm measure by λ b³ and changing to the delta of the ambient pairing gives K=λ/2 in the [incomparable-pair onset](records/README.md). The expected ordered incomparable count just above threshold is asymptotic to **.766248721137 (T²−1/2)⁶**. This is a pair count, with no equality asserted for flag probability.
3. For **(0,2] with perfect detection** a small diamond is a segment of one null line when populated. Along a chain of N sites the number of consecutive pairs minus the number separated by exactly one site is 1 if N≥2 and zero otherwise, checked in Z3. An intervening site cannot be outside the diamond by causal convexity. The two coefficients are precisely C_open and C₀ H_open from [the repeat calculation](chart.md). Integrating one oriented sheet gives π²T⁶/576. Thus

       Pr(N≥2) = 4λ (C_open−C₀ H_open) π² T⁶/576 ≈ .0210470901219 T⁶.

   This calibrates the open-bottom variant of the earlier conditional trial, which uses the same scale-free label probabilities. At T=.5 the probability is .000328860783155. The clock panel needs about 5,406 offers per flag on average, the independent arm panel 2,444. A million accepted flags per panel would require billions of offers. With loss, sixth-power scaling survives common independent detection but the coefficient changes. Neither trial simulates full lattice draws.

These statements extend the conditional scores after their calibration was frozen. A fixed unknown rescaling shared by the laboratory and lattice remains invisible.
