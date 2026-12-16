# Can a spin signal determine antiscreening?

[Forecast](plan.md) · [Aperture freeze](aperture.md) · [Lean](Spin.lean) · [Axioms](Spin.log) · [Checks](check.py) · [Certificates](check.log) · [Replay](replay.sh)

**Decision on [Agent B item 3](https://github.com/prabhatg/no-time-physics/blob/074ee18b78806b59206ca66d55aab9aaee7d8469/campaign/agent-b/handoff/deep-review-law-0201-0220-2026-12-16.md).** The order recovers the orbital coefficient and the supplied spin splitting in a causal transmission. A vector pair reverses the orbital sign. Reading this as a vacuum beta function requires a further determinant law, with a gauge constraint, ghosts and statistics. In SU(3) the 2/3 factor describes a fundamental trace average. Applying it to the gluon loop fails. A second test distinguishes two color backgrounds for *all* positive heat times even though their ultraviolet coefficients agree.

## Which spin enters?

**Analytical derivation under explicit action inputs.** Use the [LAW-0221 magnet](../../LAW-0221/target/README.md) in 3+1 dimensions, signature +−−−, natural units. Set D=∂−iA and absorb charge into the external connection. In a diagonal charge block [D₁,D₂]=−ib with b>0. Charge reversal exchanges polarizations. In the spatial Pauli square,

    −(σ·D)² = −D² − iσ₃[D₁,D₂] = −D² − bσ₃.

Thus the squared Dirac operator has two copies of a pair with shifts ±b. In the Yang–Mills action with background Feynman gauge, expand F(A+h)=F+D∧h−i[h,h] in components. Upon integration by parts the longitudinal derivative of the kinetic term cancels against (D·h)². Its commutator supplies i ad(Fμν) and the F[h,h] term supplies another. The Euclidean Hessian in a charged root is −D²δμν+2iFμν. Variation of D·h under h→h+Dω gives the scalar Faddeev–Popov operator −D² up to an overall sign. In a constant source-free Cartan background, changing 2 to κ in the Hessian gives

    Kκ Dω − D(−D²)ω = i(κ−2) Fμν Dν ω.

Indeed [−D²,Dμ]=i∂νFνμ+2iFνμ Dν. Longitudinal pairing for arbitrary ω fixes κ=2 if F acts nontrivially. The vector has shifts ±2b and two zeros. [SymPy and Z3](check.py) check the spin eigenvalues, residual condition and counterfactuals. Lean proves the final scalar Ward implication. This argument requires the gauge action and background, and does not derive them from the order.

**Conditional loop normalization.** For x=bs with Euclidean heat parameter s, the transverse oscillator levels (2n+1)b with density b/(2π) sum to b/(4π sinh x). Dividing by the free transverse density 1/(4πs) and averaging the shifted pair gives

    hκ=x cosh(κx)/sinh x = 1+cκ x²+O(x⁴),   cκ=κ²/2−1/6.

[Spin.slope](Spin.lean) proves the quotient limit for y=x² with continuous remainders supplied by the convergent hyperbolic series. For an externally imposed proper-time determinant use −d∫ ds hκ/(16π²s³) per charge, with a common ultraviolet regulator and the field-independent part removed. Take the coefficient over a short heat shell from Λ⁻² to μ⁻². It multiplies b² log(Λ²/μ²)/(32π²) by B=−2d cκ. With magnetic energy B_field²/(2g²), this gives β(g)=g³ Σ B T(R)/(16π²) at this order, where T is the generator trace index.

| Species | κ | Determinant factor | B per index |
|---|---:|---|---:|
| Complex scalar | 0 | +1 | +1/3 |
| Weyl, parity-even trace only | 1 | −1 from −Tr₄/4 | +2/3 |
| Dirac | 1 | −2 from −Tr₄/2 | +4/3 |
| Real gauge vector with complex ghost | 2 | (2h₂+2h₀)/2−h₀=h₂ | −11/3 |

**Proved and certified controls.** Lean checks the pair weights and ghost cancellation. Removing the ghost gives −10/3. Making the paired vector spinless gives +1/3. Continuous κ with κ²≤1/3 precludes antiscreening for positive d. The spinor transmission has a negative slope before the Grassmann reversal. Moreover the lowest vector level has energy squared p_parallel²−b, negative for p_parallel²<b (Z3). The large-s determinant diverges in this background. Only a local ultraviolet coefficient was extracted. Stability, confinement and a dynamical vacuum remain open.

**Color test.** For H=diag(1,−1,0), a fundamental trace divided by three transfers a charged-pair difference by 2/3 with neutral subtraction. Adjoint charges are 2,−2,1,−1,1,−1,0,0. The mean square is 12/8=3/2. For a finite nonlinear pair function f the adjoint difference is [2(f(2b)−f(0))+4(f(b)−f(0))]/8. Lean proves the squared charge ratio 6 for every traceless diagonal triple. At generator H/2 the indices are 1/2 and 3. Hence the SU(3) one-loop coefficient for Nf Dirac fundamentals alone plus gluons is −11+2Nf/3, or −7 for six active flavors. This inserts no new colored rows.

## A two-step order measurement

**Analytical.** Fix b=1 in tower units and zero bare mass. Let z be the transverse spatial square and σ the timelike square. Strip the straight parallel transporter U and write the interior retarded amplitude in units −1/(8π) as F. For each polarization replace the squared mass by ±κ in the [scalar recurrence](../../LAW-0221/target/README.md). The replacement multiplies the heat generator by exp(∓κs), giving the needed shifted potential by differentiation. The factorial retarded expansion still converges on compact sets for negative shifts. For the pair average,

    H(s,z)=hκ exp[−z(coth s−1/s)/4]=Σ h_j sʲ,
    F=−Σ h_(j+1)(σ/4)ʲ/j!,
    m=z/12,   h₁=−m,   h₂=cκ+m²/2,   h₃=z/180−m cκ−m³/6.

This defines the target independently of the order calculation. The score 8(F−m)/σ tends to −2cκ at coincidence. Taking σ→0 at fixed z leaves −m² contamination.

**Order construction.** Use the [same layered launch rule](../../LAW-0221/launch.md) at a typical vertex of any layer i. Let j be the first unused layer. Use receiver depth u in [.16,.20] and spatial radius ≤.08 in this lab. Volume V=4π(.08)³(.04)/3, transverse z≤.0064, .0192≤σ≤.04. Send two contributions.

1. At each timelike receiver in j send the first two regular terms M−σ M²/8 with M=m±κ, average polarizations, and subtract m there. Include inverse receiver intensity 1/λⱼ.
2. Send to the saturated future null neighbors y with direct weight wℓᵢ² U. From each y send to the same receivers timelike after y with the leading continuation −U/(24π), times 1/λⱼ. This coefficient follows from −E in the parent recurrence since Φ_M=1 and Φ_MM=0 at σ=0. Apply the reference phase, convert to F units and take the real part.

The resulting volume average sums over receivers x in the chamber,

    [−κ²−m² + 8/(3σ) Σ_(y≺x) wℓᵢ² cos(area_0yx)]/(λⱼ V).

The triangle phase is the oriented transverse area. Independent chart intensities cancel the receiver weight, and the Palm null mean gives the direct sheet L=δ₊(σ)/(2π). In the rest frame of x the relevant sheet integrates to ∫₀^(√σ/2) r dr=σ/8. Lean proves this integral and the resulting score 1/3−κ²−m² for unit triangle factor. Omitting the second transmission loses 1/3. Reversing charge leaves the real score invariant. The area magnitude is at most T²/2 for T=.20, costing at most T⁴/24. The mean applies in each source layer including interchanging 1 and 2, with Palm averaging over its launch environment.

**Certified bias.** SymPy checks the coefficients through cubic order. In the series norm at radius 1, the inverse of sinh s/s costs at most I=1/(2−sinh 1) by the geometric series. The norm of coth s−1/s is bounded by C=I(cosh 1−sinh 1) after removing the leading cancellation. Thus each |h_j|≤I cosh κ exp(zC/4)=A. The continuum deviation from −2cκ is bounded by

    m² + σ |h₃|/4 + (8/σ) A (σ/4)³/[6(1−σ/16)].

Add m²+T⁴/24 for the order versus continuum discrepancy. All terms increase in the bounds on σ,z after replacing |h₃| by the sum of absolute terms. [Arb](check.log) gives the following outward caps.

| κ | Limiting transmission | Continuum bias | Order vs continuum | Second moment cap |
|---:|---:|---:|---:|---:|
| 0 | +1/3 | .000043 | .000110 | 2.030×10⁷ |
| 1 | −2/3 | .000065 | .000132 | 2.041×10⁷ |
| 2 | −11/3 | .000163 | .000230 | 2.214×10⁷ |

**Analytical noise with Arb constants.** For N receivers, E N²≤λⱼ V K with K=1+2π c_raw(.04)². Indeed two receivers have absolute interval square <1/2 so only null pairs occur in one hard chart. Integrate the raw sheet for both signs of a time difference ≤.04. For a launch, distinct null rays at depth ≤T would have endpoints separated by absolute interval square ≤4T²<1/2. On one ray saturated heights are spaced by at least the root height ≥1 in a band of width 1, allowing only one almost surely. Hence total direct weight W has Eᵢ W²=wℓᵢ² T²/2. In the Palm mixture this averages to w T² ζ(3/2)/(2ζ(3)). These use the [hard chart pair laws](../../LAW-0217/chart.md). Bound the absolute score by N times the single receiver bound. Independence conditional on i and λⱼ≥λ₁/8 give second moment at most

    2K [(κ²+m_max²)² + (8/(3σ_min))² E W²] / (λ₁ V/8).

The table uses the mixture. Substitute Eᵢ W² to budget one fixed source layer. For the mixture, 10¹⁵ independent launches suffice by Chebyshev and a three-score union bound for simultaneous ≥95% confidence within 1/600 of the means. For sources restricted to layer 1 or 2 the same sample size suffices separately, with certified thresholds below 2.415×10¹⁴ and 7.628×10¹³ respectively. Including bias meets 1% even on the smallest signal. This is an impractical sufficient budget. No trials were drawn and a single realization has no such independence guarantee.

## A second test beyond a Cartan magnet

**Analytical reduction and Lean inequality.** Use the [same external apparatus comparison](../../LAW-0221/color/README.md). The noncommuting connection N=(aX,aY) and Cartan C=(−a²x₂Z,a²x₁Z) have F₁₂=2a²Z in a Pauli block and different supporting currents. For a spin eigenstate the transverse square in N becomes

    p²+2a²−2a(p₁X+p₂Y) ± 2a²Z.

Anticommutation yields energies squared (√(p²+a²)±a)². Keep both the spin and color matrices here. Replacing the connection by its local curvature misses this effect. Normalize to the free heat trace per charged degree. Integrating the mean of the two exponentials against 2s p dp, substitute v=√(p²+a²), then v±a in each branch. With y=4a²s this gives

    H_N=(1+exp(−y))/2 + (y/2)∫₀¹ exp(−y t²)dt,
    H_C=(y/2)coth(y/2).

Both start at 1+y²/12. The difference H_N−H_C starts at −y³/30. [Spin.dirac](Spin.lean) proves H_N<H_C for every y>0 by strict exponential chord integration and 3 sinh y≤y(cosh y+2), using three derivative comparisons. The sign is opposite to the parent scalar heat comparison. Arb checks four scales including H_C−H_N>.02462 at y=1. A fundamental normalized trace transfers this difference by 2/3. These are continuum closed traces under an additional prescription.

**Removal verdict.** A finite causal history action still has triangular response determinant one. Replicating a determinant or changing statistics leaves the individual open responses intact. The order cannot select a vacuum loop multiplicity by this test. Removing the metric also removes the chord subtraction, receiver cone depth, field area and calibration. Both durations and distances in this experiment require background inputs and a metric rival remains possible. Neither a new QCD coupling nor a physical clock or ruler follows.
