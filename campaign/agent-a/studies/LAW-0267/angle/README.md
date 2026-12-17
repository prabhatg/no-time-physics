# A hidden bath and an angular clock give different tests of the same transfer

**No choice of nonincreasing relaxation per e-fold can both satisfy the radiation test and preserve the initial angle within one radian of π/2 in the hot model below.** An arbitrarily late pulse can pass both at the selected endpoint, with a different angular velocity. Rapid departure need not erase the original phase information. The bound concerns a specified excursion, not a final relic yield.

[Design](design.md) · [Angular extension](followup.md) · [Arb and Z3](bounds.py) · [Certificates](bounds.log) · [Pulse tests](delay.py) · [Numerical results](delay.log). Run `bash replay.sh`. The entropy and comparison arguments are analytical. Arb checks their constants and Z3 checks four exclusions and two algebraic witnesses. The fluid examples use numerical integration.

## What visible fraction is needed?

Take N real neutral fields with kinetic factor I² and ln I=λ(z−1)/2. After settling at z=1, free massless excitations redshift like radiation. The action need not equilibrate them with ordinary matter. Consider a final radiation mixture at decoupling, with hidden fraction x, visible temperature T and g relativistic visible energy and entropy degrees of freedom. Assume visible entropy conserved afterwards, no hidden heating, standard neutrino decoupling at g=43/4 and free relativistic χ through BBN and recombination. Then T a g^(1/3) is constant in the visible sector before neutrino decoupling. Relative to one two-helicity neutrino species,

    ΔNν = (43/7)[10.75/g]^(1/3) x/(1−x) = Cg x/(1−x).

Use the [Yeh, Shelton, Olive and Fields comparison, Eq. 4.5](https://arxiv.org/pdf/2207.13133#page=14), ΔNν<.226 at 95.45% with a positive extra component, and separately the [earlier .1 design target](../../LAW-0264/thermal/README.md). These are one published likelihood convention and a design sensitivity. Different neutrino histories, non-free-streaming χ, changed entropy or other observables require a new likelihood. This assigns the whole extra budget to χ.

| g | Cg | x max at .226 | x max at .1 | N max in equilibrium at .226 / .1 |
|---|---:|---:|---:|---:|
| 106.75 | 2.85792 | .073283 | .033807 | 8 / 3 |
| 187.25 | 2.36973 | .087066 | .040490 | 17 / 7 |

Here the second g adds 23 internal Dirac components times 7/2 in the lighter seven-flavor example. It is an optimistic ideal relativistic stress requiring those species to annihilate into visible radiation. The equilibrium columns assume x=N/(g+N) at decoupling. If a fraction .955–.985 were **still hidden at decoupling** with the rest visible and g=106.75, the result would instead be ΔNν≈61–188. The initial fraction alone is not this test. Late radial dust, subsequent entropy or pressure work could alter the ratio.

In the exact zero-trace limit start all hidden and let F=1−x obey F′=γ(F★−F), F★=g/(g+N), with prime d/dn, n=ln(a/aᵢ). This implements detailed balance at equal temperature for ideal gases. γ is a supplied relaxation rate divided by H. It is not computed from λ. For total optical depth τ=∫γ dn, F=F★(1−exp(−τ)). When F★ exceeds the required fraction, τ>−ln[1−(1−x_max)/F★] suffices and is necessary. For N=1, g=106.75 this gives τ>2.740 approximately at the .226 cut and τ>3.699 at the .1 cut. A rate γ=γᵢ exp(−3n) during one e-fold would require γᵢ above 8.65 or 11.68 respectively. The log lists additional rates and multiplicities. The hot model below bounds the correction.

## Pressure work included

Stress a complete rapid initial release into χ with no residual dust, fixed radius f, no angular impulse and no subsequent production except energy exchange. Use the [lighter arrival](../../LAW-0266/fall/README.md), θ=1.564104027, angular rms 2.158×10⁻⁶. The [parent non-extended calculation](../../LAW-0266/fall/bridge.py) with input (.1,nat,0,1,130,1) gives dθ/d(H₀t)=−1.252×10⁻⁹. Set δ=π/2−θ, take δ₀≥.00668 and δ′₀≥0 tiny. The initial displacement is about 3101 quoted rms widths. The proof requires the stipulated preparation, not Gaussian statistics.

Follow [the work equations](../../LAW-0266/heat/README.md) with visible trace fraction ξ=1−3w, free hidden component, ε=f/(√6 M), Tₐ=εξ sin θ, f²=.938272 M, M=2.435×10¹⁸ GeV. Let v,h,b be physical densities in visible radiation, hidden radiation and angular kinetic energy. Set ρ=v+h+b=3M²H², F=v/(v+h), k=b/ρ=ε²δ′². Assume constant .0004≤ξ≤.03 during the interval and negligible vacuum torque. Use the effective exchange Q=γ(v+h)(F★−F) per e-fold.

    v′=−(4−ξ)v+Q+Tₐ′v,    h′=−4h−Q,    b′=−6b−Tₐ′v.
    δ″+(3−D/2)δ′=C ξ F(1−k)sin δ,   C=3M/(√6 f),   D=−ρ′/ρ=(4−ξF)(1−k)+6k.

Total work closes exactly. The hidden component has no trace coupling here. The ideal F★ and endpoint entropy map are phenomenological approximations for a small-trace plasma, with the latter applied after matching to a traceless gas at fixed energies. The same relationship need not hold over real mass thresholds. No claim of a positive lower trace in the actual plasma is needed or available. See [trace uncertainty](../../LAW-0264/trace/README.md).

Since |Tₐ′|≤ξ√k, direct differentiation gives

    k′ ≤ (1−k)(ξ√k−2k),
    F′=γ(F★−F)+(ξ+Tₐ′)F(1−F).

Hence k<.001 for the inherited input and 0≤F′−γ(F★−F)≤ξ/2. For F(0)=0, F lies between F₀=F★(1−exp(−τ)) and F₀+ξn/2 by integrating factors. Take any nonincreasing γ≥0 on an interval of length .022≤L≤4.61 e-folds. F₀ is increasing and concave. The looser radiation cut requires F(L)>.912. Throughout the last half,

    F(n) ≥ F₀(L)/2 ≥ [F(L)−ξL/2]/2 > .42.

While δ≤1 its velocity stays nonnegative. Using sin δ≥δ sin(1) and drag ≤1.015 gives δ″+1.015δ′≥w²δ with w²=Cξ×.42×.999×sin(1). The comparison solution from rest at the midpoint has growing coefficient at least .00668/2 and positive decaying coefficient. Its Green function for additional nonnegative forcing is positive. With r the positive root of r²+1.015r=w², a hit at δ=1 occurs by ln(2/.00668)/r after the midpoint unless already reached. The longest delay is below .010813 e-fold, shorter than half the shortest interval. This is an endpoint visibility versus phase excursion bound for an entire family of relaxation functions. At ξ=.01 the upper delay is .002161 e-fold. A constant product ξF above about 2.31×10⁻⁸ suffices for a hit within one full e-fold under the same kinetic and drag bounds.

## A way to evade the timing claim

For N=1, g=106.75, L=1, τ=4, the numerical control γ=4 and ξ=.01 hits δ=1 at n=.010348 with only .0402 of radiation visible. The null ξ=0 instead ends at F=.972574 and δ=.0066923. Delaying the entire optical depth to the final .0001 e-fold gives F=.972574 and δ=.007104 at ξ=.01, failing an exploratory tight .007 test while easily staying below one radian. At ξ=.03 the same pulse gives δ=.007955, but shortening to .00001 e-fold gives δ=.006705. These cases require a new late trigger. The delayed .01 case predicts δ′≈10.09 versus essentially zero for the null. Positive trace continuing past the selected endpoint would restart the fast departure. The code compares two tolerances and checks integrated work. The sharp switch is an external prescription.

A measurement of extra radiation and an independent phase-sensitive record at a specified thermal milestone would distinguish a large relic hidden bath from some efficient transfers. Equal final fractions alone cannot reconstruct the optical depth history. Final angle survival also requires a model for torque, losses and phase recovery after that milestone. A sign-changing trace, a nonzero matching impulse, an evolving radius, dust or hidden trace, or a late second reheating invalidates the general comparison. Ratios of scale factors and phase records still require a supplied expansion and temperature calibration for durations. Wave numbers and surveyed distances need a separate metric calibration. A fundamental metric reproducing the records survives.
