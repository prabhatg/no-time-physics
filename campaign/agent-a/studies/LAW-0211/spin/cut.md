# What changes with a Planck momentum limit?

[Forecast](cut-plan.md) · [Spectral input](rates.log) · [Exact comparison](cut.py) · [Result](cut.log) · [Spin model](README.md)

**Analytical reduction with certified bounds.** For the main transverse model restrict both CM momenta to p,q≤Λ=M_P/m_e, working in electron units. Its ground binding, defined by minus the bottom of the rest-subtracted spectrum, lies between .99992 and 1.01 times B₀=κ², κ=α/2. The same reduction extrapolated to infinity fails. This added cutoff uses background units. An exploratory extension to the off-shell ζ=4 rival **without** a cutoff gives [.9996,1.01] in the same units.

## Upper bound on the binding

Set y(p)=p²+κ², h=3 and φ=1/y²+h/y. Apply the symmetric positive Schur comparison to the norms of the spin amplitudes, which the singlet attains pointwise. In the notation of the [prior proof](../../LAW-0210/gravity/README.md), it suffices to check Vφ≤(T+1.01κ²)φ, T=2(√(1+p²)−1). The cutoff only reduces the row, so a positive majorant can be integrated over all q once established on the domain.

Denote by C the convolution with 4παD_P without spin factors and by u the Yukawa mass. The Fourier identities used in the previous proof are

    C(1/y²)=∫dμ/[p²+(κ+u)²],
    C(1/y)=α∫atan(p/(κ+u)) dμ/p.

Thus C(1/y²)≤1/y+L, C(1/y)≤α(U+S), C(1/(1+q²))≤α(1+S) with U=atan(p/κ)/p. The [shared inputs](base.sha256) give ∫dν/u²≤L=.00016 by the subtracted low moment, ∫dν/u≤S=.19 by Cauchy and W<175. Also H²D_P(H²)−1<1 at H=10¹¹ and QD_P(Q)≤89.632 for Q≤4Λ². The latter replaces W by 90 under the cutoff. Using only F≤2 with this spectral ceiling gives the inconclusive UV ratio 1.0274.

1. Below p=1, use F≤2−1/(E_p E_q)≤1+p²/2+q²/2. For the 1/y² term this gives (1+p²/2)(1/y+L)+α(U+S)/2. For h/y, the first estimate hF≤2h fails the sufficient inequality at p=.02 but works through κ with U≤1/κ. Above κ use the sharper F≤1+p²/2+q²/(1+q²), giving for this part hα[(1+p²/2)(U+S)+1+S]. Use U≤π/(2p)−κ/y by differentiation of atan x−x/(1+x²). The kinetic lower bound is p²−p⁴/4.
2. For 1≤p≤10, use F≤2 and T≥2p²/(2+p). The two row bounds above with U≤π/(2p) suffice.
3. From 10 to 10⁷, split the spectral mass at H. At most two extra units have u≤H because each contributes at least half its weight at H. Use F≤2 and T≥2p−2. The majorant is 2[3/y+175/H²+hα(3π/(2p)+175/H)].
4. Above 10⁷ use W_eff=90. The first term is at most 2W_eff/y. For h/y, bound 1/y(q) by 1/q² and integrate the homogeneous angular numerator. When q≥1000 the finite-mass correction adds at most .006 to f<1.703. For q≤1000 add the entire F≤2 contribution with transfer at least p−1000. In total the second term is bounded by

       hα W_eff [1.709π/(2p)+(4/3)1000/(p−1000)²].

    The constant uses 4/π<4/3 for the small ball. For ζ=4 replace W_eff by 175 and 1.709 by .930 from f₄<.918 and 11(1/p+1/q)≤.012 on the large part. In earlier bands the taper is at most one.

[Exact checks](cut.py) use π<3.141593. Map finite [l,r] to p=(l+rx)/(1+x), x≥0, and the last interval to p=l+x. Clear denominators. Positive constant and nonnegative coefficients suffice. When coefficients have mixed signs isolate all real polynomial roots by rational intervals and check all are strictly negative. [Z3](formal.py) checks the kinetic and spin envelopes. The infinite-domain ζ=4 row applies to compact test states first.

## Lower bound on the binding

In the singlet take the Schrödinger Coulomb ground wave ψ∝1/y², normalized before truncation. Then C_Coul ψ=yψ, with ⟨p²⟩=κ² and ⟨p⁴⟩=5κ⁴ by the rational beta integrals. Kinetic is at most p². Discard all extra Yukawa attraction. The spin factor satisfies F≥1−(E_p−E_q)²/Q≥1−(p²+q²)/2. For the taper ζ≥0 this gives F/(1+ζ(E_p−E_q)²/Q)≥1−(1+ζ)(p²+q²)/2. The loss in Coulomb expectation is bounded by (1+ζ)⟨p²y⟩=6(1+ζ)κ⁴. The discarded Coulomb tail with either leg above Λ costs at most 2⟨p²y⟩/Λ². Normalizing the truncated wave can only make the negative energy bound more negative. Thus the fractional losses are below .00008 with the cutoff and ζ=0, and below .0004 with infinite Λ and ζ=4.

The spin, velocity and kinetic rules are those of a no-pair instantaneous model. The thresholds and intervals do not bound full interacting QED. In particular, exact scattering kinematics by itself has not selected a unique ultraviolet or bound-state prescription.
