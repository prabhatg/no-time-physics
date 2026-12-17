# From a split fermion to the curvature of the inflating field

[Protocol](plan.md) · [Lean](Response.lean) · [Arb](match.py) · [Bounds](match.log) · [Charge and matching tests](constraints.py) · [Results](constraints.log)

Use the [parent action](../LAW-0262/card.py) with the cold matter counterterm fixed at the physical vacuum. The kinetic terms for X,Y in Φ=X+iY have coefficient 1/2. Use the Einstein-frame canonical fields and local flat-space matching at Y=0. Gravitational and trace-suppressed vertices, nonperturbative infrared physics and higher orders lie outside the hard diagrams below. In units of GeV the origin curvature is −bG⁴/M²=−3bH², H²=3.29421×10⁻¹³ GeV² and 3b=.052662. This is the fitted tree value against which to test individual corrections. There is no inference that H is a UV cutoff.

## 1. Singlet threshold

Keep real y N L H_SM, Dirac mass aΦ L Lᶜ and Majorana mass N (also denoting the field). Here a=m/f, m=1100, f²=M mₚ. Put x=N², d=a²X², B=16π², Lx=ln(x/μ²), J(x)=x(Lx−1). Use the MS-bar Landau-gauge effective potential in [Martin, equations 2.31, 4.4–5 and 4.14–15](https://arxiv.org/pdf/hep-ph/0111209). Take the symmetric massless Higgs limit first. Two weak channels each give y² times the fermion-fermion-scalar function. The 1/2 cancels the Weyl permutations and the two real components each carry y²/2. There is no LL mass for a double chirality flip.

    V₂ = 2 y² [J(d)J(x)+(x+d)I(d,x,0)] / B²
    x [I(d,x,0)−I₀]/d = −x−I₀+3J(x)−J(x) ln(d/μ²)+o(1)
    [d] B² V₂/(2y²) = 2J(x)−x
    Δm_X² = 4 a² y² x (2Lx−3)/B².

The light logarithm cancels. This is the zero-momentum hard curvature at leading order in light masses, with the lower massless tadpoles scaleless. The MS-bar finite term at μ=N is **−191,771,088 H²** for N=G, y=.32. It is twelve times the previous dimensional estimate in magnitude. Retaining the tree scale alone against this term would require a relative residual of about 2.75×10⁻¹⁰. This is a sensitivity ratio, with no prior probability attached.

Check the portal independently. For u²=y² H_SM†H_SM the heavy squared mass shifts at first order by 2u²x/(x−d), and the light squared masses shift in sum by −2u²d/(x−d). The Majorana determinant gives −2u²[xJ(x)−dJ(d)]/[(x−d)B]. In V ⊃ κ|Φ|²H_SM†H_SM one obtains

    Δκ=−2y²a²(Lx−1)/B,    Δm_X² + (4x/B) Δκ = −4a² y² x/B².

Hence no single μ erases both displayed terms at fixed couplings. The induced Higgs mass parameter at μ=N is +2y²x/B. The portal contributes +126.18 H² if the Higgs has v=246 at the origin of Φ. The background Higgs value during inflation remains a choice. As an infrared check, with positive small Higgs mass squared z the soft term in the FFS d coefficient is −2(Lx−1)J(z), exactly the EFT tadpole 2Δκ X²J(z)/B after restoring prefactors. Hard O(z) terms are omitted. Do not use this expansion as a precise broken-phase prediction at N close to the weak scale.

The y-independent vector exchange also matters for a broken phase. For a conserved Dirac current use Martin 4.19–20, f_FFV(d,d,z)−d f_barFFV(d,d,z). The d coefficient is z[14−12 ln(z/μ²)] after the same cancellation. Thus Δm_X²=2a² Σ w_V z_V[14−12 ln(z_V/μ²)]/B². With z_V=m_V² and weights g₂² for both charged currents together and (g₂²+g_Y²)[1/4+(sin²θ_W−1/2)²] for Z, this gives +8.66 H² at μ=m_Z, v=246. It vanishes at v=0. Values at different scales are diagnostics and must not be added without matching and running.

## 2. The shared gauge current survives removal of N

Here is a second response independent of y. Let s be a **bare spectator's squared mass parameter** in the renormalized Lagrangian, independent of Φ. Hold all other renormalized inputs fixed at a common μ. For each common unbroken gauge factor define w=dim(adj) g⁴ T_light T_heavy, including spectator multiplicities in each Dirac index. For hypercharge use physical g_Y and Tr Y². The doublet L and D₂ give g_Y⁴/6. L and Q give 9g₂⁴/4+g_Y⁴/12. Use a→ℓ for the light colored D₁, whose weight with D₂ is 2g₃⁴+g_Y⁴/9.

Take one transverse vacuum polarization of each species in the gauge determinant. The cross term is −3 dim(adj) ∫Π_light Π_heavy/2. For Euclidean momentum squared z and u=t(1−t), each subtracted bubble has the same sign convention and logarithmic part 8g²T ∫₀¹ u ln[μ²/(m²+uz)]dt/B. Compare the [Dirac polarization integral, §6.7](https://itp.uni-frankfurt.de/~hees/publ/lect.pdf). After ∂²_X at X=0 the light integral gives −2a²/z. After two derivatives with respect to s the heavy integral gives ∫u/(s+uz)²dt. Use d⁴k/(2π)⁴=z dz/B. For s>0 the integrand after multiplication is nonnegative and integrates to 1/s for every interior t. The endpoints have measure zero. These derivatives remove the affine subtractions and both integrals converge. Consequently the mixed diagram contributes

    C(s) = ∂²_X V|₀,      C″(s) = K/s,       K = 192 a² Σw/B³,
    C(s) = A + D s + K s ln(s/μ²).

This is an analytical perturbative response. Lean checks the prefactor and finite algebra, not the diagram or the continuum limit. As a cross-check, in 4−2ε dimensions the unrenormalized curvature divided by Ks(μ²/s)^(3ε) is

    exp(3γ_E ε)(1−2ε/3) Γ(1+ε) Beta(1−ε,1−ε) Γ(1−2ε)
        × Γ(3ε−1) Beta(1+2ε,1+2ε) / Γ(2−ε)
      = −1/(3ε)−4/9+O(ε).

The heavy bubble pole leaves a scaleless integral, while the light pole drops out on differentiation. With the local pole removed, the isolated MS-bar result is Ks[ln(s/μ²)−4/9]. Mixed fermion vacuum energy is known physics, see [Baikov and Chetyrkin](https://inspirehep.net/files/f5c950f89c89e227ffe62acdb4ba70c3). Our test uses its variation across a specified spectrum. The finite difference also avoids reliance on the constant −4/9.

## 3. A sharp obstruction across a family

Given the curvature at three equally spaced values of s, allow any shared finite A+D s. The smallest attainable maximum absolute residual is **|C₁−2C₂+C₃|/4**. The triangle inequality gives the lower bound. A line through the adjusted endpoints achieves alternating residuals (e,−e,e). This includes a common adjustment of the tree curvature. For s,2s,3s the factor multiplying Ks/4 is 3 ln 3−4 ln 2. At (1−r)s,s,(1+r)s it is (1−r)ln(1−r)+(1+r)ln(1+r). Here r=.01 is a change in mass squared.

| Pair | Ks/H² | MS-bar at μ=√s in H² | Best wide residual/H² | Best narrow residual/H² |
|---|---:|---:|---:|---:|
| L and D₂ at 37.123 PeV | 3.0241×10⁸ | −1.3440×10⁸ | 3.9559×10⁷ | 7560.32 |
| L and Q at 45 TeV | 63976 | −28434 | 8368.88 | 1.5994 |
| D₁ and D₂ at 37.123 PeV | 1.645 | −.7311 | .2152 | .0000411 |
| D₁ and D₂ at 10 PeV | .1194 | −.0530 | .0156 | .0000030 |

Fixed g_Y=.36, g₂=.65, g₃=1. At the first D₂ threshold the parent running gives g₃≈.777 instead. The colored wide residual falls to .0786 and is sensitive to running ℓ. The L–D₂ result is much less marginal. Even reducing g_Y to .32 leaves a wide residual above 24 million H². Linear coupling at the origin must be below 3.65×10⁻⁵ of m/f for that pair alone to meet the .052662 H² wide tolerance at the central coupling.

The fixed-affine premise matters. A term proportional to s² divided by a UV scale squared, a new canceling field, a mass-dependent finite matching function, or independently fitting the curvature in each world can defeat this test. Other contributions of the same order with additional couplings need a full action. The three points are theories, not data taken by changing a particle mass. In particular there is no scheme-independent lower bound on the total curvature at the actual D₂ mass.

## 4. Accounting for the subtractions

Use δV=δm²|Φ|²/2+δκ|Φ|²H_SM†H_SM+δλ|Φ|⁴+… plus a separate Higgs mass counterterm. A fitted b can absorb δm². A renormalized portal needs an independent condition. The matter term J√−g̃ controls the cold angular derivative 4βfJ/M and the Einstein constant Λ_E fixes the remaining vacuum density. At X=0 along Y=0 the two constants alone cannot absorb the radial derivative. A color-triplet Dirac vacuum term 18s²/(4B) at its own threshold would exceed the J budget by 1.69×10³⁴ at 37.123 PeV if left entirely in the matter frame. This is a subtraction diagnostic. The physical J is already renormalized. Keep the [parent](../LAW-0262/trace/README.md) strong-CP restriction |J|<3.21×10⁻⁶ GeV⁴ and the independent slope Sℓ with S=.001 GeV³. Changing colored thresholds while holding the measured low-energy coupling fixed does not derive S at the inflationary background.
