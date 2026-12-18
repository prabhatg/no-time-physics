# Where the repaired spectrum goes negative

**The continuum cannot be a positive population.** For the massless variant and δ=.01 the global minimum of the continuous spectral density per unit s lies between −3.3490×10⁻⁵ and −3.3354×10⁻⁵. It is negative throughout 1.9≤Mℓ≤2.5. A spectral sum rule gives total signed continuum weight exactly −1 in addition to a positive unit massless pole.

[Forecast](../spectral.md) · [Coefficients](coeff.py) · [Arb program](scan.py) · [Intervals](scan.log) · [Lean identities](../Budget.lean) · [Previous stability proof](../../LAW-0277/operator/README.md)

## The same operator, without a sign projection

Use z=L²p² with signature −+++, δ=ℓ/L, s=L²M², q=δ√s, x=(mL)². L is the nonlocality length in this section. Weight every empty interval by 3 and every one-element interval by −4, multiplied by bδ², b=1/(2π√6). On this strictly retarded matrix G use

    F = −2(1+2G)/[(1+G)(1+4G)],
    D = −1/F = G + 3/4 − 1/[4(1+2G)],     Dₓ=D/(1+xD).

For the flat Poisson mean use the parent path convolution transform. On z=−s−i0 define ρₓ=Im Dₓ/π. The sign agrees with a positive pole 1/(z+s₀) contributing a positive atom at s₀. Off the atom,

    ρₓ = −δ² A(q) [1+1/(2|1+2G|²)] / |1+xD|²,
    A(q)=bπ ∫₀∞ r³ exp(−c r⁴)(3−4c r⁴) 2 J₁(qr)/(qr) dr,   c=π/24.

Indeed G=δ²k(δ²z). The log coefficient of k on the cut is A(q) by the parent K₁ expansion or direct continuation. The inverse rational maps preserve the sign of its imaginary part. The real-axis correction to G is not needed for the sign.

## Global certificate

* The series for A is Σ aⱼ(−q²)ʲ where aⱼ is generated in coeff.py from LAW-0277. For q≤32 and j≥245, the ratio of absolute terms is <.4 by Γ(u+1/2)/Γ(u)≤√u from Cauchy–Schwarz, u=1+j/2, and (2j+3)/(2j+1)≤2. The omitted tail is below 10⁻⁵⁷.
* Evaluate the polynomial in 330-bit Arb on 6401 equally spaced q including both endpoints. The normalized Bessel factor is the angular average of cos(qr cos θ) on the three-sphere. Its second derivative in q is bounded by r²/4 after averaging. Integration gives |A″|≤2.15. Thus linear interpolation adds at most 2.15/(8·200²). A is negative for 0≤q≤1, exceeds .18 on [1.9,2.5], and its maximum is between .222807 and .222815. A witness at q=2.185 suffices for the lower bound.
* For q≥32, apply the four-dimensional radial Laplacian twice to exp(−t)(3−4t), t=c r⁴, moving it from the Bessel factor by parts. The result is r⁻⁴ exp(−t) times the polynomial printed in scan.log. Its termwise absolute radial integral times bπ is <8760. Therefore |A|≤8760/q⁴ and there is no larger maximum in the tail.
* At q≥1 the previous Bessel bound |K₁(y)|≤√(π/(2|y|))+1/|y| gives |G|≤15δ². This follows by replacing the interval polynomial with 3+4t inside the absolute integral. Bound each denominator above and below by triangle inequalities. At q<1 the sign precludes a negative minimum. No real pole is missed at q>0. For q≤1 the imaginary part is strictly positive and at q≥1 the small norm excludes the rational singularities for these masses.

| δ | x | Lower and upper magnitude of the worst negative density |
|---:|---:|---:|
| .01 | 0 | [3.3354, 3.3490] ×10⁻⁵ |
| .01 | .01 | [3.2695, 3.4171] ×10⁻⁵ |
| .005 | 0 | [8.3510, 8.3598] ×10⁻⁶ |
| .005 | .01 | [8.1864, 8.5296] ×10⁻⁶ |

The numerical inequalities are interval certified. The continuation, radial identities and interpolation estimates are analytical. The [Lean file](../Budget.lean) checks sign and rational identities and the integrated budget algebra. The scale in the density matters. Halving δ reduces the depth by roughly four and moves the negative band outward in s by four.

## Sum rule and stress

For δ>0 in the tested range the [stability proof](../../LAW-0277/operator/README.md) excludes poles off the cut. Subtract the constant 1/(2+x) at infinity. The K₁ bound gives uniform decay there, at least O(|z|⁻³ᐟ⁴), and the series leaves at most a log at zero after the x=0 pole is removed. The cut is integrable by the q⁻⁴ bound, with no missed singularities by the preceding checks. A slit contour gives the signed dispersion formula

    Dₓ(z) − 1/(2+x) = Z/z + ∫₀∞ ρₓ(s)/(z+s) ds ,

where Z=1 for x=0 and 0 for x>0. On the positive spacelike ray the stronger estimate is O(z⁻²) for the left side by rescaling the exponentially decaying K₁ transform. Multiply by z and use dominated convergence. Hence ∫ρₓ ds=−Z. For x=0 the integrated negative magnitude is ≥1. Even the identified band contributes magnitude >.708. The x=.01 cut integrates to zero, with both signs present. None of these signed weights is an occupation probability.

For a concrete stress test localize this exact *linear response* with real source J and a continuum of canonical oscillators φ_s. Use physical masses √s/L, signature factor e_s=sign ρₓ(s), source coupling √|ρₓ(s)| J φ_s, and free action density −e_s[(∂φ_s)²+(s/L²)φ_s²]/2. Include the massless atom when present, and the local J² contact, with L units restored to the response normalization. Integrating the sourced equations with retarded data produces the signed transform. On a minimally coupled background each free mode has

    Tμν=e_s[∂μφ_s ∂νφ_s − gμν((∂φ_s)²+(s/L²)φ_s²)/2],
    ∇μ T^{μν}= e_s (□−s/L²)φ_s ∂^νφ_s .

Free stress is conserved. A driven mode exchanges momentum with the source, which must have its own action. At e_s=+1 the free Hamiltonian is nonnegative. At e_s=−1 smooth compact wave packets in the indicated band have arbitrarily negative energy as their amplitude increases. Equivalently a positive-norm Hermitian scalar with positive spectral weights cannot realize the given transfer as its diagonal propagator. Cross-responses of different operators can be signed even in a positive theory. No diagonal identification follows from such a measurement alone.

This localization is one completion of the flat response. A single-history real action with a strictly retarded nonsymmetric Hessian would vary to its symmetric part. The order matrix by itself does not prescribe metric variation, a vacuum or compensating matter. Neither the sign failure nor the flat Ward identity supplies an Einstein equation.

## Conditional gravity test

In ordinary weak-field GR with this stress the Newtonian equation for slow sources is ∇²Φ=4πG_N ρ_total. The vacuum scalar does not automatically mediate a new force. As a separate falsifier, **assume** the Newtonian exchange itself is shaped by D at x=0 with unit long-distance strength. Fourier transformation for two point masses gives

    Φ(r)=−G_N M/r [1+∫ρ₀(s) exp(−√s r/L) ds] ,   r>0.

For the force insert another factor 1+√s r/L in the integral. To bound absolute corrections split at s=.25. Below this value the log expansion in the parent proof gives |G+1/s|≤.05/s, using |δ²s log(δ²s/4)|≤.01 log 400. Thus |1+2G|>6 and |ρ₀|<.5δ². Above .25 use total variation <280. Indeed negative magnitude is bounded by 1.51 times [.223·256+8760/256] <140 by splitting the q integral at 16 and the sum rule bounds the positive part. With R=r/L the potential correction is at most δ²/R²+280 exp(−R/2), the force correction at most 3δ²/R²+280(1+R/2)exp(−R/2). In particular the long-range power correction scales as ℓ²/r². More precisely ρ₀(0+)=−δ² A(0), so the leading force term is −6 A(0)ℓ²/r².

At 1/L=10 TeV, δ=.01, r=52.325 μm the force bound is 4.27×10⁻³⁵ using ℏc=1.973269804×10⁻¹⁶ GeV m. [Lee et al.](https://arxiv.org/abs/2002.11761) report a 38.6 μm upper range for a single unit-strength Yukawa at 95% confidence. This response is a signed superposition with extremely small effect for the chosen scale. That single-Yukawa limit cannot be applied directly. No torsion likelihood or model-independent bound on ℓ is inferred.
