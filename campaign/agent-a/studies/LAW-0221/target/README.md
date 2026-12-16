# Closed magnetic and electric targets for the retarded iteration

[Plan](plan.md) · [Independent recurrence](extra.md) · [Lean](Schwinger.lean) · [Arb and Z3](check.py) · [Log](check.log) · [Replay](replay.sh)

**Result.** At strength 40 the signed interior ratio D in the inherited aperture lies in [−19.618,−14.709] for a magnetic field and [−.735,1.118] for an electric field. At 240 both ratios change sign across the aperture. The causal series and closed retarded target agree by an analytical inverse argument. Arb bounds the discrepancy after finite depth uniformly over the aperture. Neither the identity nor the numerical bounds select the multiplicity of charged vacuum loops.

## Constant fields with opposite radial signs

**A/P.** Follow the [LAW-0220 scalar action](../../LAW-0220/field.md), with signature +−−−, c=ℏ=1 and squared mass t∈[0,1]. Remove the straight phase U. Let σ be squared chord, u lab time and r the spatial radius transverse to the applied field. Use b=|qB|, e=+1, Z=r² in the magnetic case and b=|qE|, e=−1, Z=u²−x_parallel²=σ+r² in the electric case. Choose the linear gauge centered on the source. For example with field along the third axis take the two electric connection components proportional to (−x_parallel,u)b/2. The boost generator annihilates a function of σ,Z. The connection square in the wave operator supplies +b² Z/4, even for the electric field. Reversing charge conjugates the removed transport phase.

Write the retarded inverse as U[L−θ F/(8π)], where L is the massless forward sheet and θ the future timelike indicator. With a=b²/12, null transport gives F(0,Z)=t+aZ. The interior equation becomes

    4σ Fσσ + 8 Fσ + 8Z FσZ − 4e(FZ + Z FZZ) + (t+3aZ) F = 0.

Let x=bs. Define two proper-time generators around s=0,

    magnetic     H = (x/sinh x) exp[−ts−Z b(coth x−1/x)/4],
    electric     H = (x/sin x)  exp[−ts+Z b(cot x−1/x)/4].
    H = Σ h_i sⁱ,      F = −Σ_{i≥0} h_{i+1}(Z) (σ/4)ⁱ/i!.

The electric formula here uses only coefficients near zero. No real-axis integration across the electric poles is needed. The imaginary part of an in-out effective action is a different observable.

In either case write the exponent as −ts−Z q/4. Direct differentiation gives q′=b²−e q²−2q/s. The prefactor has logarithmic derivative −e q. [Schwinger.radial](Schwinger.lean) verifies the substitution in

    s H_s + 2Z H_Z + s[(t+3aZ) H − 4e(H_Z+Z H_ZZ)] = 0.

Since h₀=1 and h₁=−t−aZ, coefficient extraction yields the stated interior equation and cone value. Local analyticity near s=0 uniform on bounded complex Z sets and the extra factorial permit differentiation termwise on compact chord sets.

Writing y=e x², the analytic sine quotient S and cosine C (hyperbolic when e=1) are 1+y/6+y²/120+y³A(y) and 1+y/2+y²/24+y³B(y) with continuous remainders by their convergent power series. [prefactor, exponent, prefLimit, expLimit](Schwinger.lean) prove exact divisions with remainders and punctured limits under that continuity assumption. They give

    1/S = 1−y/6+7y²/360+O(y³),
    (C/S−1)/(4s) = y/(12s)−y²/(180s)+O(y³/s).

Multiply the second line by e for q/4. In particular the magnetic **kernel in the negative exponent** has the −b⁴s³/180 term. Expanding the exponent itself reverses this sign. The starting mass shift alone misses the prefactor and quartic term.

## Comparison with two iterations

**A/C.** The [smooth starting kernel](../../LAW-0220/field.md) P uses the free interior Φ(t+aZ,σ). With wave operator K, the error K P−I=P K−I is

    E = e θ U a/(2π) [Φm+aZ Φmm].

The mixed derivative 4Φσm=−Φ still cancels the potential mismatch. Source differentiation exchanges the connection sign, leaving the same radial identity. On a compact window the absolute bounds apply to both signs since 0≤Z≤u². The causal series Σ(−E)^{*j}*P is a left inverse by telescoping. Multiplying the closed retarded right inverse by this identity proves equality, with all convolutions on a compact diamond. This uses retarded support, which makes composition proper there, and the convergence estimate below. It does not assume a stationary electric vacuum.

For lab depth L₀=1.02 and σ≤1.0201 put p=1+a L₀², c=4a(1+aL₀⁴/4), r₀=1.0201/4. The earlier [convolution estimate](../../LAW-0220/field.md) bounds terms starting at j≥1 in spectral F units by

    M₂ cʲ [r₀^(2j−1)/((2j−1)!(2j)!) + p r₀^(2j)/((2j)!(2j+1)!)].

Sum from the first omitted term with ratio no larger than c r₀²/[(2j)(2j+1)²(2j+2)]. The bound is on the actual causal iteration, independent of numerical quadrature. Arb certifies the following absolute errors for **each** field type.

| b | Last j kept | Error in F | Error in D |
|---:|---:|---:|---:|
| 1 | 1 | 8.83×10⁻⁷ | 2.16×10⁻⁵ |
| 40 | 10 | 7.62×10⁻⁸ | 1.86×10⁻⁶ |
| 240 | 50 | 1.72×10⁻⁶ | 4.20×10⁻⁵ |

**P/C, independent characteristic iteration.** Start with the same cone value. For coefficients of σⁱ Zʲ update the next row by

    4(i+1)(i+2+2j) f_{i+1,j} =
        4e(j+1)² f_{i,j+1} − t f_{i,j} − 3a f_{i,j−1}.

Use zero at negative j. [finiteAgreement](Schwinger.lean) proves that after n simultaneous updates the first n+1 rows agree with any fixed solution sharing the boundary. This iteration computes the PDE coefficients directly. At t=0,1, Arb compares every retained row at the center Z=0 or 1 against the proper-time generator. All intervals overlap and the certified summed center radii are below 10⁻¹². This calculation and the causal path bound use different truncation indices.

## Full aperture

**C with analytical remainders.** Use the inherited [positive spectral weights](../../LAW-0218/spectrum/README.md) dν=t²dμ and the [parent readout](../../LAW-0220/aperture.md). F in the table includes dν and D=F_b/F₀−1 relative to zero field in the interior. Positive common collection preserves the interval because F₀≥M₃−1.0201 M₄/8>0. Proper duration is [.99,1.01] and sinh rapidity ≤.01. Thus σ∈[.9801,1.0201], r²≤.00010201. The magnetic 40 and 240 targets are inherited tests. The electric test and b=1 are additional.

| b | Magnetic D at center | Magnetic aperture | Electric D at center | Electric aperture |
|---:|---:|---:|---:|---:|
| 1 | .060140 | [.05892,.06138] | .049014 | [.04824,.04980] |
| 40 | −17.15550 | [−19.618,−14.709] | .212139 | [−.735,1.118] |
| 240 | 121.90719 | [−.437,235.850] | 4.591927 | [−6.488,8.884] |

At b=240 the two rest endpoints give magnetic D of about −.397 and 235.793, electric 8.597 and −6.428. The sign reversals are real within this model. The signed retarded amplitude after removal of U has the opposite sign to F. For example the b=40 magnetic amplitude is positive throughout and the electric amplitude is negative throughout. An amplitude is not a probability.

In the absolute coefficient norm at radius one in x, bound 1/S by I=1/(2−sinh 1), and q/b by C=(cosh 1−sinh 1)I via geometric inversion and cancellation of the constant term. Center Z at Z₀=0 or 1. Put δ=.00010201 or .021 respectively, m=1/b, w=δ b C/4, Y=b·1.0201/4. Keep h through N, powers of t below K and powers of Z−Z₀ below R. The error is bounded by

    M₂ b I exp(m+w+Z₀ b C/4)
        × [Y^N/N!/(1−Y/(N+1)) + exp(Y)(m^K/K! + w^R/R!)].

The first term bounds the missing rows via factorial ratios. The second follows by the exponential Taylor tail in the absolute norm. For b=1,40,240 use (N,K,R)=(48,24,10),(108,18,21),(256,20,52), with R=18 at magnetic 240. At t fixed the independent row test needs only the first term divided by M₂. [Arb](check.py) recenters each polynomial in σ−1 before applying uncertain mass moments, uses 512 subintervals and encloses the zero-field alternating remainder below 10⁻⁶⁰. The log uses e=+1 for magnetic and −1 for electric.

## First excited magnetic projection

**A/P/C.** The full transverse heat Gaussian including the free factor is U b exp[−b Z coth x/4]/(4π sinh x). Acting on the [matched first excited mode](../../LAW-0220/landau/README.md) gives the eigenfactor (cosh x−sinh x)/(cosh x+sinh x)². Indeed the complex Gaussian integral has inverse-width normalization 1/(cosh x+sinh x), and inserting the conjugate transverse coordinate multiplies by (coth x−1)/(coth x+1) by differentiating the linear source. [gaussian](Schwinger.lean) reduces the result to exp(−3x). Integrating against exp[−(Q+t)s] gives 1/(Q+t+3b), also the positive-frequency Laplace resolvent of the retarded wave in this static magnetic setting.

Normalize by M₂. For b=240, Q=24,32 the full lower bounds are 1/745 and 1/753. Apply the [earlier finite-smear allowances](../../LAW-0220/landau/README.md) for longitudinal length 100, transverse cutoff bR²/2=25, stop time 5, .001 preparation and detector norm errors and .00001 read error. Certified floors remain .00124015 and .00125002. A real constant electric field has no analogous stationary magnetic oscillator projection established here.

**Audit.** Seven Lean declarations use Mathlib 4.19.0. The initial continuity proof required an explicit nonzero denominator. Z3 checks the Gaussian algebra and uniform mode floor. The field equations, special-function series input, inverse argument, projection integrals and norm majorants remain analytical outside Lean. Background geometry, time windows, detector lengths, spectral masses and fields are supplied. A fundamental metric remains possible. No experimental data were taken.
