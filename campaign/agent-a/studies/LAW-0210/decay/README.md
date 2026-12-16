# What does the induced photon change in positronium decay?

[Plan](plan.md) · [Extension](tower-plan.md) · [Lean](Particle.lean) · [Spin and Ward checks](traces.py) · [Kernel](loop.py) · [Filtered spectrum](tower.py) · [Replay](replay.sh)

**Independent result.** Projecting the one-loop singlet amplitude from Dirac matrices and integrating the induced transverse line recovers the coefficient π²/4−5 at order α. Inserting the entire projected tower in the same virtual line changes the width by **+2.41427 parts per million** relative to tree, almost entirely conventional electron polarization. That contribution starts at order α². Removing just the local term changes this projection by about 4.32×10⁻⁴⁶. The singlet result assumes minimally coupled point electrons and on-shell matching. The triplet has an independent four-current amplitude at order α. The quadratic propagator alone cannot fix both coefficients.

## Singlet exchange directly

Use electron units and Feynman gauge. The vertex convention is −ieγ, external electron at p=(1,0,0,0), intermediate momentum h=(0,0,0,−1), and final polarizations 1,2 perpendicular to the photon axis 3. Both photon orderings give the same ratio. Write S=−(1+slash h)/2. Normalize each numerator by the trace of γ²Sγ¹ against the singlet projector (1+slash p)γ⁵. The trace is −2i. The overall spin-state convention therefore cancels.

In [traces.py](traces.py), L,M,N are the internal Dirac numerators at p−l,h−l,−p−l. Set U=l⁰, Z=l³, R=−l², A=−R−2U, B=−R+2U, C=−R−2−2Z. Insert one internal photon at every ordered pair of positions on the annihilation line. There are a self-energy insertion M on S, the two vertices ML and NM, and ladder NML. Subtract the on-shell mass projection of the electron self-energy. The external leg product contributes its on-shell energy derivative, using ∂S/∂p⁰=−Sγ⁰S. Photon charge and residue use Thomson normalization. [Exact matrices](traces.log) give the combined amplitude after transverse azimuthal averaging:

    −4/C + 2(U+1)/A + 2(R+2U²+2U−2)/A²
    + 2(U²−2U−Z²)/(AC) + 2(U²+2U−Z²)/(BC)
    + 4(RZ+R+2U²+2)/(ABC).

The code also replaces both contracted vertices by slash l. The even part in U then vanishes identically before angle integration. This checks the longitudinal cancellation required for a transverse spectral insertion. The azimuthal second-moment substitution applies to the metric contraction only. Applying it blindly to the longitudinal fourth moments failed an assertion. The final cancellation uses the full transverse polynomial.

Use a temporary photon mass λ, Wick rotate U=iu with the Feynman prescription, then R=k² for Euclidean radius k. At the resting threshold the two on-shell fermion poles touch only at the origin. Take the threshold limit from below with λ fixed. A common radial UV regulator on the exchanged photon is understood before combining the terms. After symmetrizing in U and dropping an odd Z term the integrand becomes

    (R²−4) ∂u[u/(R²+4u²)] − [R−2+4(R+2)/(R²+4u²)]/(R+2+2Z).

Average over the unit three-sphere of directions. The first term integrates by parts with the marginal 2√(R−u²)/(πR). The last mixed denominator can be reduced by averaging 1/(R±2iu) and dividing by R. Feynman combination with R+2+2Z gives an angular integral of 2/[d(d+R+2x)], where d²=(R−2x)²+4R, 0≤x≤1. Put y=d+2x−R. The remaining elementary integral is ∫dy/[y(y+2R)]. Accounting for the extra 1/R yields [2 asinh(k/2)−asinh(R/2)]/(2R²). The angular measure, 2 Re interference and loop factor leave, in units of α/π, the integral ∫ K(k) dk/(k²+λ²) with

    K(k) = −k(R²−4)(1−k/√(R+4))/2
           + 2k³(R−2)/(R+2+√(R²+4))
           + 2(R+2)[2 asinh(k/2)−asinh(R/2)]/k.

K(0)=4. Its constant part contributes 2π/λ, the potential iteration removed in threshold matching. The remainder tends to ∫(K−4)dk/k². [Acb evaluation](loop.log) differs from π²/4−5 by at most 1.43×10⁻¹¹. The reference coefficient and subtraction appear in [Adkins et al., Eqs. 48–53](https://arxiv.org/pdf/hep-ph/0305251). This derivation integrates the projected loop independently of the published coefficient. The comparison establishes a numerical enclosure, not an exact identity of transcendental constants.

## Projected vacuum polarization

Use D(k²)=1/{k²[1−aP(k)]}, a=α/π, with the zero-momentum polarization subtracted. Replacing the exchanged photon line changes the width in units a² by

    I=∫ K(k) P(k) dk / [k²(1−aP(k))].

Dropping the final denominator gives one insertion. For a unit Dirac field of mass m and v=k/√(k²+4m²),

    P_D=∫₀¹ (z²−z⁴/3) v²/(1−z²v²) dz
       = [(3v²−1) atanh(v)/v³+1/v²−8/3]/3.

For a charged full group with two complex partners remove −z⁴/3. This gives atanh(v)/v−1. Both follow by z=√(1−4m²/t) in the prior current integral. Use the [LAW-0209 log-adjusted base](../../LAW-0209/towers.py) with its old tower, three leptons, six effective color triplets with neutral partners and five extra unit groups at 53.936179716 GeV or 127.590264664 GeV, for bare fractions 0 or .01. The low differences below depend on those supplied thresholds.

| Input | First insertion I | Resummed line I |
|---|---:|---:|
| Electron, infinite top | .44734402655 | outside this test |
| Full induction | .447359402035 | .447461218788 |
| 99% induction | .447359401781 | .447461218534 |

The [resummed projected coefficient](tower.log) A_p+aI is −2.5315595281 in both cases. These are **partial higher orders**, with no independent hard radiative diagrams included beyond this line. Charge conjugation forbids a single additional real photon in the singlet decay. Real matter cuts close below the supplied electron threshold. The previous light-species counterexample remains.

The electron-only first insertion passes the 1% check against [Burichenko and Ivanov](https://arxiv.org/pdf/hep-ph/9411322), Eqs. 1–3 and Table 1. It is 1.71 quoted numerical errors above .4473430(6) in [Adkins et al., Eq. 65](https://arxiv.org/pdf/hep-ph/0305251). That small discrepancy needs independent examination. The initial [rough quadrature](rough.log) also suffered endpoint cancellation. Only the Acb calculation supplies the intervals quoted here.

For a source coupling giving D_phys=D_A−C, subtract a C m_e² ∫K from the fractional width, where C=43.59818447443 in tower units from the [prior moments](../../LAW-0209/static.log). The radial integral is 8.268135533878 within 2×10⁻¹³. This finite projection uses the same radial subtraction as the full spectral propagator and does not forbid independent local annihilation operators. A source giving exactly 1/k² has zero projected polarization shift. If a source model also changes the off-shell electron vertices or adds seagulls, inserting just the new propagator does not compute those terms.

## Interval audit

[Series checks](high.log) give K=4+5k²/6−2k³+… and y³K(1/y)=24y⁶−272y⁸/3+O(y¹⁰). On |k|=.25 the displayed expression has modulus below 50 by the convergent asinh series. For the reciprocal expansion use h=√(1+4y²), j=√(1+4y⁴), with |h−1|≤.25 and |j−1|≤1/64 on |y|=.25. The expression in [high.py](high.py) including the log of (1+h)²/[2(1+j)] is bounded by 50 there. Cauchy gives |K−4|≤1000k² below 2⁻⁴⁶ and |K|≤25/k³ beyond 100. On 10≤k≤100 the same bound with 10000 replacing 25 suffices. Direct triangle inequality below 10 gives ∫|K|<10⁷ over the full half-line.

Acb integrates dyadic panels between 2⁻⁴⁶ and 2²⁵, checking branch analyticity. The exact high tail of −4/k² is included separately. The polarization ratios P/k² and P/[k²(1−aP)] are below .07 for the physical tower by the soft slope and weighted harmonic mean bound in [LAW-0208](../../LAW-0208/photon.md). Thus both tails in I cost at most 2⁻⁴⁶+2/2⁵⁰. The finite-cut difference from extending the light rows to infinity, and from dropping the old high rows, costs <10⁻⁴⁰ k² in P, since each light top exceeds .04 in tower units, m_e²<6×10⁻⁴⁶ and old thresholds are ≥2. The code checks aP<.5 at the last point of the monotone proxy. It does not extrapolate the proxy above that point. Rounding the extra mass by 10⁻⁹ GeV costs <1.6×10⁻²¹ k² in P by the bound 5k²/(12m²) and relative mass derivative ≤2. Allow fourfold propagation through the denominator and the absolute kernel area for a further error below 10⁻¹³. Directly integrating uncertain masses previously produced an unusable interval and a nonfinite result. Use midpoint masses plus those explicit errors and the convergent geometric expansion at small v. No numerical uncertainty of the external calibration itself is modeled.

## Triplet and an equal-stress adversary

At timelike invariant s=4b in electron units below threshold the real inverse factor is 1+aP_t. Set x²=b/(m²−b) and u=1−atan(x)/x. Then the full group gives u, the Dirac field (1+1/(3x²))u−1/9. At threshold the electron gives **8/9** exactly. The matched complete table gives .888896328 to shown precision. At the Coulomb pole b=(1−α²/8)² it gives .883182697, a virtuality diagnostic excluding bound-state iterations in the loop. At exact threshold the one-photon-annihilation term therefore acquires **+.723613(1) a²** from one insertion, using the external one-loop coefficient −.8140573(3) from [Adkins et al., Table I](https://arxiv.org/pdf/hep-ph/0003028). This reproduces the factor −8/9 multiplying the electron-only one-photon term in [Burichenko and Ivanov](https://arxiv.org/pdf/hep-ph/9411322). It does not include the other triplet diagrams.

For point electrons and no other boxes the earlier [published hard coefficient test](../../LAW-0209/radiation/README.md) still gives A_o=−10.2866148…. The inverse line enters a radiative exchange loop only at the next perturbative order when its soft-subtracted polarization is O(α). That argument cannot fix a four-current box. Consider two equal-mass Dirac spectators of charges (1,1) versus (1/5,7/5), with identical cuts, scalar partners unchanged. Their squared sums, free stress and all quadratic calibration readings coincide, while their fourth sums differ by 1152/625. The spectra are vectorlike, so odd photon loops cancel in both. At equal electron mass the box component differs by about .349% of the tree width, using the same imported threshold amplitude. This illustrates an on-shell scattering coefficient. Adding degenerate flavors requires additional bound-state mixing and changes the baseline matter spectrum in both rivals. Alternatively scale both charge pairs by 1/3 and use the equal-mass d,s proxy rows to keep the actual quadratic fit unchanged. A low-energy light-by-light measurement distinguishes their fourth moments in a free-field completion. This makes no assertion of that free-field mapping through confinement.

**Scope.** [Particle.lean](Particle.lean) imports only Std and uses no earlier declarations. It proves cleared integer moment identities and inequality transfer. Z3 checks a box witness implication, a resolvent remainder, angular and gap inequalities. Symbolic matrices, Acb and the analytical reduction carry the singlet result. This is not a Lean proof of field-theory matching. Spacetime, particle momenta and Coulomb units are background inputs. A fundamental metric with the same records is allowed. Run bash replay.sh under the pinned LAW-0209 environment.
