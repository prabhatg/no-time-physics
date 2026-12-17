# Can a pole distinguish the portal from a fitted vacuum energy?

**Yes for a restricted pair of actions, with very poor sensitivity.** A vacuum function can copy the entire static Higgs energy without a Higgs pole in the radial response. The fitted portal gives a radial residue of only 1.54×10⁻³¹ at that pole. An independent Higgs operator can then copy the pole as well. In the split doublet controls a different mixed threshold is much larger than the portal.

[Design](design.md) · [Threshold extension](extension.md) · [Mixed vacuum test](followup.md) · [Code](test.py) · [Outputs](test.log). Run `bash replay.sh`. Units are GeV. Arb at 320 bits encloses the displayed formulas. Z3 checks three exclusions and two rivals in their reduced algebra. The field theory reductions and matching choices are analytical.

## A cold spectral discriminator

Use the [LAW-0265 Higgs deformation](../../LAW-0265/higgs/README.md) and its positive target κ₀=4.32932537×10⁻²⁰. Write Φ=(f+σ) exp(ia/f), z=|Φ|²/f², m=9059.32 for the radial mass, h=125 for the Higgs mass and v=246. Start with the portal in the matter frame, κ₀f²(z−1)|H_SM|². For a rival remove that portal and instead put precisely its minimized energy D[1−(1+ζ(1−z))²] in the matter vacuum function on the broken branch. Retain the same conformal coupling, Yukawas, charges, radial kinetic term and matched static potential. Work first at tree level at Y=0. Neglect gravity inside hard amplitudes and tiny explicit angular breaking. The two controls then have the same adiabatic energy at constant fields, including the change between the vacuum and the origin. The portal changes the Higgs mass parameter and gives a mixed mass entry δ=2κ₀fv=3.21958×10⁻⁸ GeV². The vacuum function alone cannot do that.

Couple a source to the canonical radial field. Integrating the Higgs fluctuation gives a Euclidean inverse response correction −δ²/(h²+Q²). After removing the constant, the difference is δ²Q²/[h²(h²+Q²)]. After matching the kinetic slope as well, the remainder is −δ²Q⁴/[h⁴(h²+Q²)]. At Q=h its magnitude is 3.317×10⁻²⁰ GeV². A residual local term proportional to Q² cannot copy the first difference at two distinct positive Q². With more derivatives one can match more samples. A finite polynomial does not generate the pole. This conclusion requires the same source normalization. An arbitrary source mixing or an additional physical Higgs coupling changes it.

For diagonal entries m²,h², put Δ=m²−h² and d=√(Δ²+4δ²). The light radial residue is sin²α=2δ²/[d(d+Δ)] and |sin α|=3.924×10⁻¹⁶. The minute matching shift of the heavy diagonal needed for a common static mass is higher order in this residue. The poles have ranges 1.58×10⁻¹⁸ and 2.18×10⁻²⁰ m, far shorter than 52.32 μm. At the aligned vacuum Y is orthogonal to σ. The inherited gravitational force strength 1/3 and the anomaly stay unchanged to this accuracy.

Two physical diagnostics check the normalization.

* The kinetic interaction σ(∂a)²/f yields Γ(Higgs→aa)=sin²α h³/(32πf²)=1.31×10⁻⁴⁵. With an illustrative [4.07 MeV SM width](https://arxiv.org/pdf/1203.3456#page=3), the branching ratio is 3.22×10⁻⁴³. Conditional on N independently tagged Higgs decays, no background and unit acceptance, P(≥1 pair)=1−(1−BR)ᴺ. The ideal 95% threshold is 9.31×10⁴² decays. These are sensitivity scales, not an experimental limit. One would need missing four-momentum and a veto on competing invisible modes. Counts from incomplete tags cannot be treated as nulls. A rate alone loses the sign.
* The two-Higgs cut begins at 250 at tree level with zero Higgs width. For a radial insertion with invariant s the leading amplitude into two Higgs bosons, omitting the common phase, is 2κ₀f[1+3h²/(s−h²)]. The two terms come from the contact vertex and mixing followed by the cubic Higgs vertex. The positive cut magnitude is the amplitude squared times √(1−4h²/s)/(32π), vanishing below threshold. At the heavy pole divide by m to obtain Γ(σ→hh)=1.88×10⁻²⁶, or 5.81×10⁻¹⁸ of Γ(σ→aa). Finite daughter widths smear the turn-on. Other channels and interference require a complete amplitude.

Compare the [doublet widths](../../LAW-0264/thermal/README.md). At the same heavy pole Γ_L/Γ_aa is 0, .10767 and .43067 for bare, S₂ and quadratic masses of 1100. Unit winding in the seven-flavor example gives the same direct width as p_L=1 with no singlet splitting. New colored pairs at 45 TeV or above are kinematically closed. The portal numbers above are isolated tree contributions. Charged loops, Higgs operators, other cuts and nonminimal kinetic terms could easily dominate. A time-independent vacuum function cannot manufacture an absorptive cut by itself, but dynamical intermediate states can. None of these rates is a forecast of a detected event. Exposure needs an external clock and reconstruction needs energy and length calibration. A fundamental metric reproducing the same statistics survives.

## The Higgs derivative and the energy difference need separate tests

Use the [LAW-0263 singlet determinant](../../LAW-0263/matching.md) with one neutral Majorana partner N=10000, y=.02549897756 and one Yukawa orientation. Denote d=|m_L(Φ)|², s=y²|H_SM|² and B=16π². The signed neutral eigenvalues obey

    P(x)=(x²−d)(x−N)−xs=0,
    V(d,s)=−∑ x⁴[ln(x²/N²)−3/2]/(2B).

Use MS-bar with μ=N throughout this comparison. The charged component is independent of s. The zero-momentum tadpole coefficient C=∂V/∂|H_SM|² at fixed s=y²v²/2 follows from x_s=x/P′, x_d=(x−N)/P′. The script brackets all three roots separately when d takes its cold value d₁=1100². For d=0 the massless eigenvalue contributes zero to C. The other two have a quadratic equation. The finite difference is C(d₁)−C(0)=9.42541 GeV² versus κ₀ f²=.0989118 GeV². The derivative at z=1 also depends on the radial exponent p through d′(1)=p d₁. To leading order in s, writing t=d₁/N² and L=2 y²d₁/B, one finds

    secant = L [1+t ln(t)/(1−t)],
    tangent = p L [1/(1−t)+t(2−t) ln(t)/(1−t)²].

Exact broken-background values in units κ₀ f² follow. Both definitions use fixed v. This probes the Higgs tadpole, distinct from a physical pole derivative.

| Control | Secant | Tangent | Total tangent after matching total secant to 1 |
|---|---:|---:|---:|
| Bare constant L | 0 | 0 | 1 |
| S₂, p=1 | 95.29113 | 91.01130 | −3.27982 |
| Quadratic, p=2 | 95.29113 | 182.02261 | 87.73148 |
| Seven flavors without N | 0 | 0 | 1 |

Any added constant and affine coefficient in z shift the two responses equally or leave them fixed. Their difference removes both. At fixed couplings the explicit derivative of V with respect to ln μ² is tr M⁴/(2B), with tr M⁴=2d²+N⁴+4s(d+N²)+2s². The difference therefore runs explicitly as (p−1)L for profiles with d(0)=0. It is scale independent in this order for S₂. For the quadratic profile the isolated mismatch vanishes near μ=6502 GeV. Running of the independent z² Higgs operator must be tracked. Even for S₂ a free j z²|H_SM|² changes the mismatch by j. A nonrenormalizable Yukawa profile itself requires more operators. The reduced Z3 witnesses illustrate the lost constraints. Conversely a source coefficient multiplying (z−1)²|H_SM|² leaves the cold linear mixing unchanged and can change the force. A pole detection alone would not measure the inflationary vacuum difference.

## Fixed-amplitude energy check

Remove both pure backgrounds by the contrast

    V(d₁,s)−V(d₁,0)−V(0,s)+V(0,0) = +285194.04 GeV⁴.

This applies to the two split profiles vanishing at zero. It exceeds the pure fixed-v tree contrast κ₀f²v²/2=2992.87 GeV⁴ by a factor 95.2911. The minimized parent target 2992.89 differs at O(ζ²). With only an affine portal readjusted and the pure terms removed as specified, the input κ would be −4.08217×10⁻¹⁸. Both profiles obey d′(0)=0, so this isolated mixed loop does not compensate the resulting direct curvature κv²/H²=−.74991 at the origin. Matching the original effective b in this linear fixed-v exercise would require bare b≈−.23242. This is a conditional sensitivity. It leaves out the full moving Higgs minimum, pure radial potential, gauge corrections, additional mixed subtractions and portal renormalization. The contrast is scale dependent. It does not apply to the seven-flavor example without N or to a constant L mass.
