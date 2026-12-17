# Can the matched scalars disappear without emptying the fermion sector?

**Yes, in a specified bath with extra interactions.** With the chosen flavor couplings the scalar survival proxy is below .000312 for every x≥50. At zero decay coupling the scalar alone contributes about .84–.97 today in these examples. The nominal fermion estimate moves from .11650 to .11912 under a screened first-order correction. The agreement of one estimate with the target is fragile.

Run `bash replay.sh` with the [study requirements](../requirements.txt). See [design](design.md), [frozen parent code](parent.py), [numerical solver](yields.py), [outputs](yields.log), [Arb calculation](bound.py) and [balls](bound.log). The [comparison](extension.md), [screening stress](screening.md) and [fermion bracket](bracket.md) are exploratory additions. Only the first protocol preceded any new yields. The screening test follows B #583.

## Masses, phase space and decay

Keep the aligned [LAW-0271 spectrum and bath](../../LAW-0271/doublet/README.md). All energies are GeV. The real neutral mass matrix in the symmetric doublet–singlet subspace has diagonal entries m=1100, N=9059.320649 and off-diagonal yv/√2 with y=.02549897756, v=246. Its two eigenvalues are l=1099.997528 and K=9059.3231. The orthogonal doublet has mass m. Squaring gives the scalar masses squared. The charged scalar starts at m, with a separate stress adding .34318 as for the fermion. We do not claim radiative equality.

At zero temperature the derivative of the squared block gives the off-diagonal vertex a=y(m+N)(N−m)/[√2(K−l)] to the physical Higgs. For a Higgs mass of 125 the two-body momentum factor β=√[(1−(l+125)²/K²)(1−(l−125)²/K²)] is .9851. The partial width a²β/(16πK)=.07258. This makes a late isolated population of the heavy scalar implausible in this history. The Hubble comparison at T=l is a scale diagnostic using the vacuum width. At the actual numerical start T≈79 the heavy equilibrium population is exponentially tiny. Assume earlier cascades have thermalized.

Scalar phase charges (0,0,2) leave the two doublets free to use λχ₋·ℓₑ μᶜ and λχ₊†ℓ_τ μᶜ plus conjugates. The distinct flavor channels prevent a cancellation in a neutral superposition. The residual phase parity forbids decay to a single dark fermion. A separate family parity with χ, e and τ families odd and μ even can forbid mixing with H. Flavor breaking, neutrino mixing, additional allowed operators and radiative stability remain issues. The light mass eigenstates have doublet probabilities Pᵢ≥.99999968. We use massless lepton final states and Γᵢ=λ²PᵢMᵢ/(16π), neglecting medium corrections to those daughters. For λ=10⁻⁷ the smallest rest width is over 102 H at x=l/T=27. Thermal time dilation reduces the mean to about 97 H. Tiny compared with m, this width can still efficiently deplete a frozen population.

## Number flow

Write F,S for yields per entropy, F₀,S₀ for zero-chemical-potential Maxwell–Boltzmann values, j=s(T=l)/H(T=l), r=(F₀/S₀)². Take constant g=86.25 and the parent extra radiation fraction .03939895. Each of five fermion and four light scalar mass entries carries two degrees of freedom. A contribution with z=Mᵢ/T is 45 gᵢ z² K₂(z)/(4π⁴g). Assume internal chemical equilibration, equal populations of conjugates, rapid bath thermalization and no primordial asymmetry. This reduces a many-species problem to two coupled equations with primes denoting d/d ln x.

    I = k(F²−rS²)
    F′ = (j/x)[ f(F₀²−F²) − I ]
    S′ = (j/x)[ c(S₀²−S²) + I ] + D(S₀−S)
    D = Σᵢ (S₀ᵢ/S₀) Γᵢ K₁(zᵢ) / [H K₂(zᵢ)]

Use the parent's fermion quadratic form f including quark QCD corrections. Define W=.65², B=.36². Scalar gauge annihilation c=(A+A′)/4=2.263×10⁻¹⁰ GeV⁻² uses the parent rates. Two equally populated complex doublets with diagonal currents halve the one-doublet rate. This approximation neglects mass-gap effects on hard amplitudes, scalar p waves and portals.

For F anti-F → scalar pairs use the leading degenerate s-channel vector current. With unit couplings the spin-averaged spatial current tensor at rest is 2m²δᵢⱼ. Contracting with the scalar momentum difference and using two-body phase space gives σv=β³/(64πm²). The two SU(2) traces sum to 3/4, and the hypercharge traces give 1/4. Multiply by two final doublets and divide by eight for the initial isospins and particle–antiparticle averaging. Averaging β³≈(v_rel/2)³ gives

    k = (3W²+B²)/(1024πm²) × 4/(√π x^(3/2)).

At x=27 this is .00110 f. The reverse term follows detailed balance. Degenerate phase space is a poor approximation far below the gaps. Off and tenfold conversion controls test this dependence. No singlet production threshold is open at rest.

## Screened force and thermal stress

For doublet ⊗ antidoublet, the attractive coefficient in −α exp(−μr)/r is (3W+B)/(16π) in the singlet and −(W−B)/(16π) in the triplet. At first Born order the free outgoing Green function at the origin gives a rate increment (2α/v_rel) arctan(m v_rel/μ). Integrating against 4u² exp(−u²)/√π with u=v_rel√x/2 by parts gives S=1+αL with L=√(πx) erfcx(μ√x/(2m)). A direct quadrature checks this step. Use μ²=(b g₂ v/2)²+11WT²/6, b=.5,1,2. The common mass is a screening model for all vectors. It misses the long electromagnetic tail and broken-phase channel mixing.

The pure W and pure B gauge-pair anticommutators project onto the singlet and the mixed pair onto the triplet. The matter current couples as a singlet through B and triplet through W. Splitting the [inclusive fermion coefficient, Eq. 6](https://arxiv.org/pdf/2508.02778#page=3) gives relative weights for the singlet and triplet, q=α₃(m)/π,

    f₁ : f₃ = [6W²+(43+22q)B²] : [(75+54q)W²+12WB]
    c₁ : c₃ = [3W²+B²] : 6WB.

Apply the weighted mean of S to each inclusive annihilation rate, extending the degenerate decomposition to split thermal weights. Repulsive channels dominate the fermion correction. For a separate stress add δ=t(3W+B)T²/16 to each light mass squared in equilibrium and decay, with t=0,1,2. Multiply f and c by J=m²/(m²+δ) and k by J^(7/4) from the mass and velocity powers. We leave the conversion wavefunction at tree level. The common shift is a chosen scale test. See [Biondini and Laine](https://arxiv.org/abs/1706.01894) for the more extensive plasma effects in a related theory. We have no all-orders error bound, finite-temperature potential calculation or fully coupled electroweak Schrödinger solution. In particular the largest low-velocity linear correction exceeds unity in the weakest screening stress.

| Model | Fermion Ωh² | Scalar Ωh² if stable |
|---|---:|---:|
| Stable, bare | .118588 | .971945 |
| Stable, screened and thermal | .120864 | .840098 |
| Both decays, bare | .116501 | — |
| Thermal masses alone | .116499 | — |
| Screened alone | .119125 | — |
| Both effects | .119122 | — |
| Half / twice screening scale b | .119678 / .118448 | — |
| Both effects, shifted radiation | .124458 | — |

Radau integrates from equilibrium at x=14 through 1000. After that integrate inverse yields with annihilation only, assigning eventual zero survival to decaying scalars. In the numerical log columns OmS27 through OmS1000 mean 2.742×10⁸ l S at the named x. Values around zero can show signed solver noise, e.g. −4×10⁻¹⁹ with no conversion. At x=50 the bare scalar proxy is 3.37×10⁻⁷ versus 3.34×10⁻¹⁰ without pair feed. The tail test uses |I|≤25 k(F+S)² because the two common lightest degrees imply r≤25. Integrate k/x over d ln x beyond 1000 with the last total yield held fixed to estimate the omitted pair transfer. This tests the specified closure only. Tightened solver controls, zero-coupling checks and sensitivity runs are in the log.

## Conditional bounds without trusting an ODE trajectory

The following comparison applies to the equations continued to arbitrarily large x at nominal λ, conversion, scalar rate and radiation fraction. It permits b∈[.5,2], t∈[0,2] or the wave correction switched off. Arb encloses the constants used in this argument. The differential inequalities are analytic. The resulting bracket is deliberately broad.

1. Since z²K₂(z) decreases and each z increases with x, the equilibrium yields fall. On F=F₀ with S≥S₀ the pair term points toward larger F. The corresponding S boundary has the same property. Hence F≥F₀ and S≥S₀ from the initial data. The total Z=F+S decreases, as pair conversion cancels. Both equilibrium yields are at most E(x), the ten-degree expression at z=x.

2. For x≥29 the heavy weight is below .001 by the integral representation K₂(ux)≤exp[−(u−1)x]K₂(x) applied relative to the lightest species with mass ratio u>8. Each charged weight is at most 1/4. The light matrix entries apart from the two equal-sign zeros are at least A times the squared minimum doublet probability. In 29≤x≤46 use L≤√(πx), and globally use L≤2m/μ by arctan z≤z. With the thermal and screening factors these give f≥5×10⁻¹⁰, c≥2.2×10⁻¹⁰ and f+c≤6.6×10⁻⁹ in the interval. The bound c≤6×10⁻¹⁰ holds also thereafter.

3. Let h be the product of the two lower rates divided by their sum. Completing the square gives fF²+cS²≥hZ². While Z≥Z*=2×10⁻¹¹, (1/Z)′≥(j/x)[h−6.6×10⁻⁹(E(29)/Z*)²]. Integration from 29 to b′=31 or 46 gives Z(b′)≤max(Z*,1/[j times the bracket times (1/29−1/b′)]). In particular Z(46)≤Z*.

4. For x≥a=46, K₂(z)=K₀(z)+2K₁(z)/z and K₀≤K₁ imply D≥d=λ²l P_min a²/[16πH(T=l)(1+2/a)]. Positive source terms apart from inverse decay are bounded by P=(j/a)[k_bare(a)Z(a)²+6×10⁻¹⁰ E(a)²]. Above E(a), S′≤P−d(S−E(a)). Thus S(x)≤Z(a)(a/x)^d+P/d+E(a). The survival proxy is **below .000312 for every x≥50**. Repeating at a=31 gives S≤2.501×10⁻¹³ for x≥35.

5. For a tighter fermion comparison, strip off the probability factors and condition on light states. Let w be the combined charged fraction and Δ the neutral weight difference. The bare quadratic form becomes

       U+2(V−U)w(1−w)−(B_ann−A)Δ²/2,

   where U=(A+B_ann)/2, V=(A′+B′_ann)/2, with B_ann denoting the parent's matter rate. Since V>U and the net fermion wave correction is nonpositive, f≤f_max=(U+V)/2 globally. Integrating (1/F)′≤j(f_max+k_bare(25))/x from 25 gives F≥F_min=3.6061×10⁻¹³ thereafter. Use eight degrees at the maximal shifted light mass for the initial equilibrium lower bound.

6. On each bin [a,b′] from 35 through 10000 let p=exp(−.347 b′/l). Then p/(1+p)≤w≤1/2 and |Δ|≤1−exp(−.003 b′/l). These follow from the logarithmic derivative −K₁/K₂ of z²K₂, whose magnitude is below one. The common thermal shift can only narrow gaps. Restore the squared light fraction and the minimum doublet probability, and bound L by both limits above. Summing these lower f values times (1/a−1/b′) bounds ∫ f dx/x² from below by K_int. Dropping the positive contribution beyond 10000 is conservative. The inverse terms subtract at most

       loss = [f_max(E(35)/F_min)² + 25 k_bare(35)(S_bound(35)/F_min)²]/35.

   Hence 1/F(∞)≥j(K_int−loss). The yields have limits because the fermion derivative is absolutely integrable and Z is monotone. Combining with the lower bound gives **.1087 < Ω_F h² < .1674**. The target .120±.001 remains unresolved even within this approximation. Changing the bath or adding new interactions lies outside the enclosure.

This entire test uses a supplied temperature, Hubble scale, masses and reaction kernels. Ordered counts supply neither physical durations nor lengths here. A fundamental metric with identical recorded statistics is admissible.
