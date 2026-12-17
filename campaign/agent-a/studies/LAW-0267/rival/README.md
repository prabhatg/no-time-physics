# The same trace moments can hide a 65-fold spectral contrast

**Two histories with the same endpoints, total variation and all three trace moments give different total energies.** In a specified finite momentum band the first emits over 65 times as many quanta on average as the second. The sign of the integrated energy difference follows from positivity of a Fourier measure. This attacks point identification. Bounds on energy based on moments survive.

[Design](design.md) · [Exact integrals and Arb inequalities](interference.py) · [Results](interference.log). Run `bash replay.sh`. The mathematical arguments below are analytical. SymPy checks the rational integrals, Arb checks the reduced inequalities. No evolving mode solver enters this test.

## Same calibration

Take one real massless field with positive kinetic coefficient I² in flat space. Set s=t/T, q=kT and h=d ln I/ds. Give h two identical nonnegative pulses, each with unit support length and area H=1/2. The first starts at s=0, the second at s=D. Choose D=32 or 48 in a common window of length 50. In the explicit test

    h₁(s)=6006 s⁶(1−s)⁶ on [0,1], zero outside,
    h(s)=h₁(s)+h₁(s−D),   V=h′+h².

Both I ratios are e and both logarithmic variations are 1. Both can be realized at the same constant speed along an externally driven field path by translating its second coupling feature. The field endpoints and total work available are common. The work actually done on the quanta need not be equal. Every additive local density of h and its derivatives has the same integral. In particular the common spectral moments Mⱼ=∫₀^∞ qʲ ln(1+n) dq given by the trace formulas are

| j | Local formula for both pulses | Mⱼ |
|---|---|---:|
| 0 | π∫V/2 | 1.676289 |
| 2 | π∫V²/8 | 12.075992 |
| 4 | π∫(V′²+2V³)/32 | 240.298963 |

The argument below also proves equality of the moments independently of those formulas.

## Exact transfer and support

For v=Iχ use the positive and negative frequency amplitudes a,b defined by v proportional to a exp(−iqs)+b exp(iqs) and v′−hv proportional with the same normalization to −iq[a exp(−iqs)−b exp(iqs)]. The dynamics gives

    a′=h b exp(2iqs),    b′=h a exp(−2iqs).

Start at (1,0). Write (α,β) for the outgoing amplitudes of one pulse. Then |α|²−|β|²=1, n=|β|². For the double pulse, multiplication of the two transfer matrices gives

    α_D=α²+n exp(2iqD),
    n_D=4n Re[α exp(−iqD)]²
       =2n |α|²+2 Re[n α² exp(−2iqD)].

Use Fourier convention exp(2iqx). The ordered integrals for α have even order, nonnegative weights and x equal to the sum of disjoint intervals inside [0,1]. For β the odd orders give negative sums in [−1,0]. The absolute series sums are cosh H and sinh H, attained at q=0. Thus α and β are Fourier transforms of positive finite measures on [0,1] and [−1,0] respectively. The measure of α includes the unit atom at zero. The measure for n is supported on [−1,1]. The zero-drive null gives β=0, and the zero-frequency limit for either double pulse saturates n_D=sinh²(2H).

For convergence, a,b are bounded independently of q. On one interval set f=h a, c=b exp(2iqs), so a′=h c and c′=f+2iqc. Integrating the b equation once by parts with bounded f′ gives c=O(1/q) uniformly, hence c′,a″,f″ are bounded. Repeating gives c=−f/(2iq)+O(q⁻²) since h,h′ vanish at the endpoints. Then c′=O(1/q), so c″,a‴,f‴ are bounded. A third integration using the endpoint zeros through f″ gives β=O(q⁻³) outside the pulse. The required moments and energy integrals converge.

**Independent equality proof.** The difference ln(1+n_D)−2 ln(1+n) is twice the real part of log[1+exp(2iqD)n/α²]. In the convolution algebra of finite measures, α⁻¹ has a geometric expansion supported on [0,∞) because the nonconstant part of α has norm cosh H−1<1. The shifted n/α² has norm at most sinh²H/(2−cosh H)²<1 and support in [D−1,∞). The logarithm series converges in this algebra with the same support bound. Taking the real part adds only its reflection. The resulting Fourier measure vanishes near zero. Since the frequency function times qʲ is integrable for j≤4, Fourier inversion gives a density with j continuous derivatives, all zero at zero. Its even moments on the positive half line therefore vanish for j=0,2,4. This also explains why an odd absolute power such as |q|³ escapes the calibration.

## Total energy and a held-out count

The positive Fourier measure μ of n α² has support in [−1,3] and mass W=sinh²H cosh²H. For D>3 its contribution to ∫₀^∞ q³ n_D dq is exactly

    C(D)=(3/4) ∫ dμ(x)/(D−x)⁴.

To see this, first insert exp(−εq) into the interference integral. Integration gives twice the real part of 6/[ε+2i(D−x)]⁴. The support gap allows dominated convergence as ε tends to zero, and the original integrand is absolutely integrable. Consequently C(D) decreases strictly and lies between 3W/[4(D+1)⁴] and 3W/[4(D−3)⁴]. For one real species with ρ_D=∫ q³n_D dq/(2π²T⁴), Arb gives

    7.8629×10⁻⁹ < T⁴(ρ₃₂−ρ₄₈) < 1.6273×10⁻⁸.

This small difference needs the entire momentum range. In the band q=(π/32)(1±.005), write q₊ for the upper endpoint. Centering the β measure gives |β|≥sinh H cos q₊. The cosine in the real part of α exp(−iqD) stays near −1 for D=32 and near zero for D=48. The support bound gives

    n₃₂ ≥ 4W cos²(q₊) cos²(q₊+.005π) > 1.34988,
    n₄₈ ≤ 4W sin²(q₊+.0075π) < .020531.

The band alone gives T⁴ times a density difference above 6.25×10⁻⁸. Other momenta cancel much of this contrast. For a resolved opposite-momentum pair in the incoming vacuum the outgoing pair-number probabilities obey P(j+1)/P(j)=|β_D/α_D|², by annihilating the state with the inverse transformed annihilator. Thus an ideal record of one or more pairs has probability n_D/(1+n_D), above .57444 versus below .02012 per preparation. The probabilities assume a free final region, unit detection and no background. Lost preparations or a randomized separation phase would require a new likelihood.

This rival requires control over the location of the second feature. A full history measurement breaks the degeneracy. With a finite ultraviolet cutoff the integrated difference needs a tail analysis. The band contrast survives if the band is retained and its modes are unaffected. Neither the short-pulse assumption nor local kinetic matching ensures a self-consistent source in an expanding universe. Recoil, work supply, interactions and entropy production need separate tests. The count reads the dimensionless product kT. The duration T and wavelength 2π/k use external standards separately. A fundamental metric giving the same records remains allowed.
