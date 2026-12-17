# Can the inherited charged sector drain a radial lump?

**No in the periodic, single mass-insertion model.** Even assigning every emitted particle to instant radiation, the combined fermion and scalar width is below .006310 H₀ uniformly for 0<e<1. Under the [inherited delay gate](../../LAW-0267/exit/README.md), persistent pressureless lumps with only this loss mechanism can contain at most 7.531% of the energy at first arrival. This tests a specific candidate decay mechanism in response to [review #575](https://github.com/prabhatg/no-time-physics/pull/575). Bose stimulation, multiple insertions, core deformation and genuine zero crossings are open.

[Design](design.md) · [Code](radiation.py) · [Arb log](radiation.log). Run `bash replay.sh` with python-flint 0.9.0 and SymPy 1.14.0. Arb checks the arithmetic given the following analytical reductions.

## Escaping pairs

Use GeV units, the [charged masses and copies](../../LAW-0267/charged/README.md), zero soft splitting and the calibration in the design. Write s=mt, m=9059.32 GeV and H₀=5.73951×10⁻⁷ GeV. For an unperturbed homogeneous core the energy integral is

    16 u′² + (1−u⁴)² = e,     u⁴ = 1 + √e cos φ.

Hence ds=u⁻³ dφ. Integrating the binomial series over the cycle gives period T=2π ₂F₁(3/8,7/8;1;e) and frequency ω=2π/T in m units. At e=1 the limiting orbit takes infinite time to reach zero. At e<1 the minimum is positive. For escaping pairs into u=1, the first possible harmonic satisfies nωm>2M, even with spatial momentum transfer.

| e | Minimum u | ω | L 1.10 TeV | Q 30 TeV | D,U 100 TeV |
|---|---:|---:|---:|---:|---:|
| .5 | .73566 | .79905 | 1 | 9 | 28 |
| .99 | .26608 | .25071 | 1 | 27 | 89 |
| .9999 | .08409 | .07362 | 4 | 90 | 300 |

Lower instantaneous masses in the core do not lower the outside threshold. Moreover |d(Mu)/dt|/(Mu)²=m√[2−u⁴−(1−e)/u⁴]/(4M), at most .10677 for Q and .03203 for D,U. For fermions the instantaneous mixing parameter p M |du/dt|/[2(p²+M²u²)^(3/2)] is at most this ceiling divided by 3√3 by maximizing over p. These local bounds permit narrow cumulative resonances.

## Bounding every harmonic in the leading vacuum channel

At fixed orientation, take mass perturbations M(u−1) for a Dirac multiplet of dimension d and M²(u²−1) for each of two complex scalar multiplets. For a homogeneous periodic source write u=Σ uₙ exp(−inωs), ν=nω and β=√max(0,1−(2M/mν)²). First order in the source amplitude gives pair power per volume at second order

    P = d/(4π) Σ_{n>0} [ M²m³ ν³ |uₙ|² β³ + M⁴m ν |(u²)ₙ|² β ].

Indeed the pair phase space is β/(8π), the fermion spin sum is 2[(mν)²−4M²], and there are two distinct complex scalar species. Multiply by mν for energy. A spatial Fourier momentum k replaces (mν)² in the spin sum and phase space by (mν)²−k², reducing both kernels or closing the channel.

For a static smooth localized envelope y=1+h(x)(u−1), 0≤h≤1, spatial Parseval thus bounds the total by integrating the zero-momentum kernels locally. The fermion source scales as h. Since y²−1=h[h(u²−1)+2(1−h)(u−1)], scalar derivative bounds after factoring h use max(B₂ᵢ,2B₁ᵢ), where Bⱼᵢ bounds |(uʲ)⁽ⁱ⁾|/√e. The kinetic energy scales as h² and gradient energy is nonnegative. The potential ratio is h²[(1+y+y²+y³)/(1+u+u²+u³)]², at least h²/C with C=[(1+U+U²+U³)/4]²=1.745843 and U=2^(1/4). This follows separately above and below u=1 by monotonicity. Total energy is at least e G⁴ ∫h² d³x / C. The envelope is a prescribed source, with no claim to solve a localized field equation.

Time Parseval gives Σ_{n>0}ν^(2i)|(uʲ)ₙ|² ≤ e Bⱼᵢ²/2. Apply Cauchy to the fermion ν³ moment using i=1,2. Independently use the maximum of ν^(−k)β^p, equal to

    (m/2M)^k [(k/(k+p))^k (p/(k+p))^p]^(1/2)

by optimizing over (2M/mν)². Use k=2i−3,p=3 for fermions with i≥2 and k=2i−1,p=1 for scalars with i≥1. Take the minimum bound for each channel. To enclose derivatives through i=6, set F=u′²=(2u⁴−u⁸−1+e)/16. A derivative on a polynomial P(u) yields u′Pᵤ and on u′P yields FPᵤ+FᵤP/2. Substitute u⁴=1+tℓ with t=√e and ℓ=cos φ, cancel t exactly in even derivatives and use |u′|/t=√(1−ℓ²)/4 in odd ones. Enclose the resulting polynomials by intervals over 64×128 cells on [0,1]×[−1,1]. The log lists trial bounds before C. Including C the fermions give Γ/H₀<.004012 and the combined bound is .006310. Large core excursions can invalidate truncation even for M/f small.

## Expansion and transport tests

For pressureless lumps and instant radiation, let D=a³ρ_lump/G⁴ start at fraction b at a=1 and let S=a⁴ρ_total/G⁴. Conservation gives dS/da=D, H≥H₀/a² and D≥b exp[−(Γ_max/H₀)(a²−1)/2]. At ρ_f/G⁴=10⁻⁸ one has a_f≥100. Integrating just to 100 with the unrounded ceiling gives S_f≥1+14.8260 b. Thus ln(a_f/100)=ln S_f/4 exceeds .6904 for b=1. The upper gate .1874414 requires b<.07531. This assumes the bound persists during slow depletion and the rest behaves as radiation. Any positive fraction of trapped nonrelativistic daughters makes the radiation approximation optimistic.

* For a spherical uniform core with radius R, an independent semiclassical Pauli cap for eight outgoing L fermion states with p≤p* is flux ≤8 p*⁴/(32π²), integrating p_z over the outward half ball with measure d³p/(2π)³. Divide by eG⁴ and multiply by 3/R. At mR=5 and p* the equal-energy first-harmonic momentum, the cap in H₀ units is .01158 at .5 and 2.623×10⁻⁷ at .99. It halves at mR=10. This restricts a specified momentum window only. Finite size, unequal sharing or higher harmonics can populate other windows. Even escaping equal-energy particles start at w=v²/3=.303 or .0206, respectively. Fast visible decays would need a daughter interaction and a transport calculation.
* As a rival use the [sampled homogeneous L scalar bands](../../LAW-0267/charged/README.md). With their amplitude growth μ and outside equal-energy speed v as a ballistic proxy, μR/v at mR=5,10 is .0176,.0352 at .5 and .241,.483 at .99. Reflection or trapping could give ten amplitude e-folds in mΔt≈2978 or 834 if resonance persists. These are crossing estimates. Bound modes can store energy without visible escape. Testing this rival requires a spatial mode calculation with open boundaries and backreaction.
* Over the barrier the signed core can have |du/dt|=m√(e−1)/4 at zero. Stress one linear passage with occupation exp(−πp²/K²), K²=M m√(e−1)/4. Gaussian integration gives 4d K³/(8π³) fermions per volume and mean momentum 2K/π. At |u|=1 use E≤M+p to bound the energy fraction by 2.907×10⁻¹⁰ at e=1.01 and 4.952×10⁻⁹ at e=2, summed over all fermions. Repeated emptying, fresh states and stable crossings could matter over m/H₀≈1.58×10¹⁰. The toy spectrum is an assumption and these examples lie outside the width theorem.

## Which other records change?

The [gauge comparison](../../LAW-0267/gauge/README.md) still allows either sterile scalar copies or charged D and L pairs with sterile U,Q in the matched family. Full charged pairing fails that gauge test. Sterile energy cannot automatically be counted as visible. Exact one-loop pairing keeps the conditional 52.32466 μm gravity range under origin matching and E/N=8/3. The unpaired 52.92042 μm benchmark loses the scalar channel. No vacuum offset, new mass, decay operator, measurement rule or nuclear input is derived. The expansion constraint joins particle production to statistical mechanics and cosmology through energy conservation. Proper durations and spatial scales both use a supplied metric, masses and calibration throughout. No count-based clock or length reconstruction follows and the metric rival with identical records remains allowed in every sector.
