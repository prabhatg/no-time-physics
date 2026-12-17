# Which sources see the relation?

**Equal gauge-current cuts survive in the supersymmetric control. Ordinary electroweak sources can test the orientation of the scalar sector. They remain blind to the parent's purely radial twist in the fixed-order-field determinant.**

[Physical design](design.md) · [Gauge extension after B #585](multiplet.md) · [Lean](Gauge.lean) · [Axioms](Gauge.log) · [Arb](gauge.py) · [Cut results](gauge.log) · [Source tests](tests.py) · [Results](tests.log). Use bash replay.sh, or bash replay.sh --skip-lean for arithmetic and numerical checks only, under the parent environment. Independent derivation with shared [LAW-0272](../../LAW-0272/matrix.md) inputs. No detector simulation or actual event sample.

## A gauge multiplet and a converse in a restricted family

The equality of unbroken supersymmetric current correlators is established theory. See [Meade, Seiberg and Shih, Eq. 2.7 and Appendix A](https://arxiv.org/pdf/0801.3278) and [Martin, gauge interactions](https://arxiv.org/abs/hep-ph/9709356). We test the discontinuities of the three form factors at first matter loop. This is an extension to another source of the check in [LAW-0272](../../LAW-0272/cuts.md). The scalar-source and gauge-current numerators are different.

Consider a vectorlike pair of chiral fields with unbroken gauge charge ±1, a Dirac mass m and two complex scalars of common mass μ. Include a possible common diagonal soft mass μ²−m². No holomorphic scalar bilinear, current improvement, other threshold or symmetry breaking of the gauge generator. Divide absorptive coefficients by g²/(8π), stripping the transverse tensor for the gauge vector and the external momentum contracted with the Pauli matrices for the gaugino kinetic term. For a degenerate representation and conjugate, replace charge squared by the index of one representation. Put r=m²/s, t=μ²/s. Use b=√(1−4r), c=√(1−4t), and d=√[1−2(r+t)+(r−t)²]. Set each factor to zero below its physical threshold.

    A = [2(1+2r)b + (1−4t)c]/3
    λ = u d (1+r−t)
    D = c

Here u is the squared gaugino coupling relative to its supersymmetric value. A Dirac spin trace averaged over the three transverse rest-frame directions gives 4s(1+2r)/3. For each scalar current the corresponding factor is s(1−4t)/3. Multiply by the optical phase factor b/(16π) or c/(16π) and strip s. Each of two gaugino vertices has strength √2 g at u=1. In its cut the angle-averaged fermion momentum is the source momentum times (1+r−t)/2. The two species contribute equally. D couples by ±g to the two scalar densities. Contact polynomials have zero discontinuity. D is an auxiliary source, not an external beam.

For r=t and u=1 all three reduce to b. For open cuts and r>0, equality A=D already forces r=t even if u is free. Write F(x)=(1+2x)√(1−4x). Then 3(A−D)=2(F(r)−F(t)) and

    F(r)²−F(t)²=(t−r)[12(t+r)+16(t²+tr+r²)].

The bracket is strictly positive. Equality to the gaugino cut then fixes u=1, leaving a phase undetermined. Lean checks these algebraic statements and a separated fermion window. The spin sums, phase measure, interpretation and group factors above are analytic inputs. Multiple thresholds, independent D normalizations, gauge self-interactions and real radiation require new tests. This equality does not prove a unique microscopic symmetry.

For m=1100 GeV, μ²=m²+(100 GeV)², at 2201 GeV only the fermion cut opens and A=.03013. At 3 TeV A−D=.00176931, falling to 1.20325×10⁻⁷ at 30 TeV. A fit confined to the high-energy limit loses the discrimination. Both the 100 and 1000 GeV soft terms are illustrative. The source test alone does not determine the breaking mechanism.

## An isospectral rival with a different weak current

Work at the scalar and lepton vertices of the parent hybrid EFT. Supersymmetrizing the light spectrum or enabling other decay modes can invalidate these branching ratios. Let H=(H⁺,H⁰) and define the four-vector

    pθ=(cosθ H⁰*, −cosθ H⁺*, sinθ H⁺, sinθ H⁰).

It transforms as a pair of doublets with opposite hypercharge and has squared norm H†H. Replace the scalar doublet block by m²z I+y² pθ pθ† and the upper singlet transition by y(m+n)φ* pθ. Keep the singlet diagonal n²z+y²H†H. At θ=π/4 this is the matched matrix. Every constant background has the same eigenvalues for all θ since the rank-one update and the transition use the same vector. This polynomial rival changes a coupling in the canonical gauge basis. It need not be an exact chiral completion. The 100 numerical controls include the separate radial phase twist as well.

Use neutral light states L₁ and B with masses l=m−δ and m, heavy state H₁ with mass M=n+δ. Here δ=.002471779 GeV. L₁ has doublet norm squared C=1−δ/(n−m+2δ) along (cosθ,sinθ), B is orthogonal, and S=1−C. The neutral generator in units g_Z/2 starts as diag(1,−1,0). In the light block its diagonal entries are C cos2θ, −cos2θ and its off-diagonal magnitude is √C |sin2θ|. With t=cos²2θ and βᵢⱼ the two-body velocity factor, set

    a=C² β₁₁³+β_BB³,    b=2C β₁B³.

For unpolarized massless lepton annihilation through one Z the scalar pair cross section is

    g_Z⁴ [(s_W²−1/2)²+s_W⁴] s [a t+b(1−t)] / [384π(s−m_Z²)²].

The integrated derivative vertex contributes β³. Use parent tree inputs g_Z=2m_Z/v, m_Z=91.19 GeV, v=246 GeV, s_W²=29.57/(29.57+59×5/3). Ignore widths away from the Z pole, beam smearing, tiny lepton Yukawa exchange, running and radiative corrections. The aligned answer at 3 TeV is .85761 fb. Changing to t=1 moves the inclusive prediction by a fraction 2.09×10⁻¹³. This small difference is a property of the idealized formula, far below neglected physics.

## A flavor measurement and its ambiguity

Use the two equal exclusive couplings of [the parent decay model](../../LAW-0272/dark/README.md), with λ_decay=10⁻⁷, negligible lepton masses and no competitors. The probability to tag an eμ decay from L₁ is q=cos²θ and from B it is 1−q. The other tag is τμ. Particle and antiparticle tags are conjugates. A mixed pair has same-sign muons. For a B width 2.188×10⁻¹³ GeV, cτ=.902 mm and δ/Γ exceeds 10¹⁰. Distinct narrow resonances can be summed incoherently even when the detector cannot resolve their masses. A single exponentially weighted interference amplitude has relative overlap Γ/√(Γ²+δ²) for equal widths. For related oscillation issues see [Arkani-Hamed et al.](https://arxiv.org/abs/hep-ph/9603431). Near degeneracy relative to widths this approximation would fail.

Conditioned on two ideal tags, the probability of one tag of each type is

    P₁=[at(1−t)+b(1−t)(1+t)] / [2(at+b(1−t))].

Alignment gives 1/2 and a pure orientation gives zero. However P₁=1/2 also at t=b/(a+b), near θ=π/8 at 3 TeV. Z3 checks this degeneracy and how a second ratio breaks it. At 2199.999 GeV the second solution fixed at 3 TeV gives .40659 but the aligned rate there is just 7.87×10⁻⁹ fb. A threshold scan with such precision is impractical. Losing τ tags at half the efficiency of e tags changes the aligned conditional result to 4/9. The denominator, backgrounds and vertex efficiency require independent measurements.

Two additional controls are exploratory.

* In heavy decay H₁→h L₁ the eμ tag probability is q, separating .5 from .85355. The partial width is .07258 GeV, similar to H₁→Z B in alignment. The Z partial width follows from the longitudinal polarization contraction, S M³ β³/(16πv²), with the extra C factor if the final state is L₁ in the pure rival. Z production of H₁ and B at 30 TeV gives only 6.3×10⁻⁵ events per 10 ab⁻¹ before cuts. Other production channels are untested.
* Project two Z currents onto linear polarizations perpendicular to the scattering plane. The derivative vertices on t and u lines vanish by transversality. The contact generator is the square of the full generator before projection, giving light entries C and 1, with no cross term. In the assumed Higgs sector the h exchange is also diagonal, shifting C by v g_h11/(s−m_h²) with g_h11=−4l(yv/√2)²/[v(n−m+2δ)]. Thus the ideal mixed probability is P₂=(1−t)/2 regardless of the relative diagonal rates, giving **.50 versus .25**. Extracting these polarization components from a gauge-invariant process such as lepton scattering with two tagged recoil leptons needs a full amplitude analysis. This is a projected subamplitude, not a claim of a realizable Z beam or a forecast for an inclusive collider sample.

## Limits on transfer to the graded model

An MSSM-like D potential adds a neutral-doublet diagonal difference m_Z² cos2β in the usual two-Higgs convention. Its magnitude reaches the entire light scalar mass-squared gap of 5.438 GeV² at |cos2β|=.000654. Additional soft masses, holomorphic mixings and decay channels can overwhelm the inherited orientation. This comparison is a sensitivity scale. The gauge multiplet cut proved above uses an unbroken generator and cannot be substituted for an electroweak broken-phase prediction.

Finally, for the [parent radial rival](../../LAW-0272/cuts.md), U=exp[i(z−1)Q] is identity at z=1 for **every** gauge and Higgs source. The fixed-Φ scalar determinant, including its one-loop derivatives in only those sources, is identical. Even the two projected tag tests do not access the 2.558 ppm radial–angular comparison directly. Propagating order fluctuations, changing the background or calibrating a direct order-field source would be additional inputs. Both duration and length still use a background mass, boost and detector geometry. A metric rival remains possible.
