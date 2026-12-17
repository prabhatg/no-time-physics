# Can the order field split the dark doublet?

**The inherited hybrid gives zero neutral splitting.** A single new Majorana singlet whose mass also comes from the order field admits a neutral gap of 2.472 MeV in a trial extension. Its lightest neutral state has zero diagonal tree Z current in the aligned limit. The thermal abundance stays close to the target over a wide range of splittings. The new singlet upsets the vacuum matching. Neither the gap nor the abundance follows uniquely from the earlier spectrum.

[Design](design.md) · [Arb gaps](gaps.py) · [Numbers](gaps.log) · [Charge tests](charges.py) · [Log](charges.log) · [Freeze-out](freeze.py) · [Numerical results](freeze.log). Use bash replay.sh. All masses in GeV unless labeled. Arb certifies the algebraic and one-loop expressions with the specified inputs. Z3 checks linear charge assignments. The kinetic calculation is numerical.

## What can generate a gap?

The [hybrid](../../LAW-0267/gauge/README.md) contains conjugate left Weyl doublets L,Lᶜ with hypercharges −1/2,+1/2. Their linear winding-one Dirac mass and gauge interactions conserve a vector number with opposite charges. Majorana masses violate it by two units. The scalar partners in the diagonal action have no vertex that breaks this symmetry. Electroweak loops can separate the charged and neutral components without breaking the number. A stable unsplit Dirac doublet fails the [parent Z-exchange test](../../LAW-0270/width/README.md).

For a single new operator (LH)²/(2Λ) plus conjugate with unit coefficient, the physical neutral gap is v²/(2Λ), v=246. The dimension-five operator is allowed by the phase charges of the [old one-Yukawa control](../../LAW-0264/controls.md), provided vector number is broken. At Λ=f it gives 20.02 keV. Full kinematic closure requires δ>μ_T v_max²/2. The [inherited screens](../../LAW-0262/dark/README.md) give 404.47 and 511.91 keV for Xe-136 at 800 and 900 km/s, 527.98 keV for W-184 at 800 and 754.30 keV for Fe-56 at 1650. The first needs Λ below 74.81 million GeV. A 200 keV rule is not full closure. These are speed assumptions, without any distribution, exposure or recoil likelihood.

Use the [Nagata–Shirai electroweak integral, Eqs. 25–27](https://arxiv.org/pdf/1410.4549#page=6), with m=1100, α⁻¹=59×5/3+29.57, x=91.19/m,

    Δ_rad = αm/(4π) × 2∫₀¹ (1+t) ln[1+x²(1−t)/t²] dt.

Arb evaluates the analytic form, independently checked by numerical integration. The result is 343.18 MeV. The leading heavy-mass limit overestimates this. Using α⁻¹=137 instead gives 320.39 MeV, a coupling-convention stress rather than a controlled higher-order error.

## Two distinct completions

Keep v, m, f and gauge charges fixed. Write the symmetric neutral matrix in (L⁰,Lᶜ⁰,N) with diagonal (0,0,N) and upper off-diagonal (m,y₁v/√2,y₂v/√2) in row order. H or its conjugate enters as required by hypercharge. Real couplings and mass phases are chosen at the vacuum. The charged gap quoted below adds m minus the light eigenmass to Δ_rad, neglecting mixing-induced changes to the loop.

* Restore the [earlier singlet](../../LAW-0266/dark/README.md) at N=10000 and y₁=.02549897756, y₂=0. Its phase charges permit only one Yukawa. An additional parity protects the lightest odd particle. The second one-Yukawa example uses N=1368.44355 and y₁=.005645369. Both were calibrated in a different model. The exact positive gap solves δ[N+δ−m²/(N+δ)]=y₁²v²/2. The light mass l satisfies l(l+δ)=m²N/(N+δ). The positive eigenvector is proportional to (1,m/l,−y₁v/[√2(N−l)]).
* **Order-generated singlet.** Give (Φ,L,Lᶜ,N,H) integer phase charges (2,−1,−1,1,0). Require ΦLLᶜ, NLH, NLᶜH† and Φ†NN. Both Yukawas now conserve the phase, and the remnant under a π rotation makes the three fermions odd. The winding normalization of Φ is unchanged upon rescaling the phase generator. Other species can take doubled integer charges. Require explicit breaking terms to respect the parity. The singlet has no SM gauge anomaly. This is a mass-sector charge assignment, without a UV proof of stability.

Choose N=9059.320649 from a coupling N/f to Φ†. Equality with the radial pole is a trial choice. Set y₁=y₂=y/√2, y=.02549897756 from the old control. The symmetric doublet mixes with N, while the antisymmetric one has signed mass −m. With U=y²v²/2,

    δ = [√((N−m)²+4U)−(N−m)]/2,   l=m−δ.

The diagonal Z coupling vanishes because the L and Lᶜ probabilities are equal. Alignment is another hypothesis. Reversing y₂ instead mixes the antisymmetric state, replacing N−m by N+m and leaving l=m. Half the aligned norm gives δ=.618 MeV and fails the solar iron test. A quarter gives .154 MeV, failing even the first xenon screen. Radiative running of the splitting, elastic loops, Higgs exchange and residual excited-state populations remain open.

| Model | Neutral gap, MeV | Charged gap, MeV | Thermal Ω h² |
|---|---:|---:|---:|
| Unsplit | 0 | 343.18 | .116546 |
| One Yukawa, 10 TeV | 1.991 | 344.29 | .116548 |
| One Yukawa, 1.368 TeV | 1.991 | 344.98 | .116565 |
| Aligned | 2.472 | 345.65 | .116549 |
| Opposite | 1.937 | 343.18 | .116548 |
| Aligned quarter norm | .154 | 343.33 | .116546 |

The recoil test distinguishes solutions which freeze-out cannot separate. The one-loop gauge crossing is unchanged by adding an uncharged singlet in the symmetric theory. Yukawa feedback and matching need recalculation beyond it. The **new vacuum cost** is substantial. The order-dependent N⁴/(32π²) alone is 2.13×10¹³ GeV⁴. Matching it by a complex scalar at zero Higgs background still leaves the order-dependent fourth-power term 4U(m²+N²+mN)/(32π²)=2.32×10⁷ GeV⁴ at v for the aligned block. These are loop coefficients, not renormalized vacuum predictions. A new cancellation or subtraction is required.

## Coannihilation with the split masses

Use two neutral Majorana states and the two charged signs with two spins each. Include the heavy neutral state in the equilibrium density and neglect its annihilation. Use Maxwell–Boltzmann weights wᵢ proportional to gᵢ Mᵢ² K₂(Mᵢ/T). Normalize to one. Boltzmann suppression uses the actual eigenmasses. Evaluate s-wave vertices at common m to leading order in splitting/m and multiply rates by the doublet probabilities of both participants. This is a small-mixing approximation. Internal conversion is assumed fast and any surviving heavy component decays one-for-one to the light state. No stable scalar population is assumed in the main result.

With W=g₂², Y=g_Y², q=α₃(m)/π, define diagonal and off-diagonal Dirac particle–antiparticle rates for gauge pairs (A) and matter pairs (B),

    256πm² (A,A′) = (3W²+2WY+Y², 4WY),
    128πm² (B,B′) = ((6.25+4.5q)W²+(10.25+5.5q)Y², 2(6.25+4.5q)W²).

A sums squares of half-anticommutators of the gauge generators. B uses the [fermion traces](../occupation/README.md) plus half a Higgs doublet index from the scalar current. The leading inclusive QCD factor 1+q multiplies only quark channels. The identical neutral pair admits the spin singlet into vectors. The unlike neutral pair admits the spin triplet into matter in the pure doublet limit. See the [spin projections](https://arxiv.org/pdf/0706.4071#page=6). The thermally averaged rate is the quadratic form in w with neutral diagonal A, neutral off-diagonal B, charged opposite-sign A+B, charged same-sign zero and each mixed entry (A′+B′)/2. Equal weights reproduce [Strumia Eq. 6](https://arxiv.org/pdf/2508.02778#page=3) for one SM Higgs doublet,

    [(81+54q)W²+12WY+(43+22q)Y²]/(2048πm²).

This replaces the older approximate coefficient as well as the supplied 2×10⁻⁹ GeV⁻² rate. Use g₂=.65 and g_Y=.36, α₃=.08893 from the parent one-loop running to m. Compare to running both electroweak couplings. Use gₛ=gρ=86.25 and multiply H by √(1+R) for the [last bare release](../../LAW-0270/transport/last.log), R=.03940 using the [parent prescription](../../LAW-0270/sky/README.md). This is a fixed radiation stress, not a new cosmological solution with the singlet. Integrate dY/d ln x=s⟨σv⟩(Yeq²−Y²)/H from x=l/T=14 to 500, then integrate the inverse yield to zero temperature neglecting equilibrium. Convert with Ω h²=2.742×10⁸ l Y∞. The extreme tail uses the asymptotic scaled Bessel expansion to avoid numerical overflow. Tightening the solver leaves Ω stable to <10⁻⁷.

The aligned case gives x=27.00 at Y=2Yeq and ⟨σv⟩≈2.071×10⁻⁹ GeV⁻². With no extra radiation Ω h²=.11440. The shifted alternative gives .12177, removing QCD at bare gives .11855, and running both gauge couplings gives .12403. A ±20% rate stress gives .0978–.1445. The nominal result misses the [.120±.001 target](https://arxiv.org/abs/1807.06209), but the theoretical uncertainty is larger. These are conditional estimates. We omit Sommerfeld corrections, velocity dependence, finite-temperature electroweak thresholds, scalar conversion and nonstandard entropy. For comparison [modern minimal-doublet results](https://arxiv.org/pdf/2508.02778#page=2) put the thermal mass around 1.08 TeV before a roughly 1% QCD shift. That agreement in scale cannot validate the present hybrid.

## Where did the scalar partners go?

With only diagonal mass and gauge interactions two complex scalar doublets can have separate stable numbers. A zero-portal, independently conserved single complex doublet with four states gives Ω h²≈.49 in the gauge-only s-wave estimate (A+A′)/2. This is a rival, not a precision sum of relics. P-wave annihilation, splittings and coupled reactions matter. An unsplit neutral complex scalar also couples to Z. The diagonal hybrid does not by itself justify omitting those particles.

One explicit exit is to give both scalars zero phase charge and even parity. Their diagonal |Φ|² masses allow this. Add independent Yukawas χ₋ℓeᶜ and χ₊†ℓ′e′ᶜ in two flavor directions, with χ subscripts denoting hypercharge sign. At λ=10⁻⁷ the massless two-body width λ²m/(16π) is about 102 H at x=27. This permits prompt disposal relative to freeze-out without breaking the fermion parity. Inverse decays, flavor, Higgs mixing and the radiative stability of the mass matching require further checks. A fully mixed scalar mass matrix may require different charges. No decay assumption is free.

The track length and recoil thresholds would use supplied electroweak masses, halo speeds and apparatus geometry. Freeze-out uses a supplied expansion law. Ordered records give event counts. An underlying metric reproducing them remains admissible.
