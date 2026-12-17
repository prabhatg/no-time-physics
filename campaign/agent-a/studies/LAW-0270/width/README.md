# The radial seed mostly feeds the angular field

**For the hybrid spectrum, the two-body vacuum branching fractions are 88.59% angular, 9.54% vectorlike leptons, .60% scalar partners, 1.22% gluons and .055% electroweak vectors.** The [B estimate](https://github.com/prabhatg/no-time-physics/pull/579) survives. A thermal population can close the visible poles. The dominant angular branch must itself transfer energy, or be bypassed, to achieve visible reheating.

[Design](design.md) · [Extension](feedback.md) · [Arb calculation](channels.py) · [Results](channels.log) · [Thermal relic check](relic.log). Run bash replay.sh. Arb encloses arithmetic at the printed inputs, conditional on the amplitudes and closures below. It does not certify their accuracy in a real plasma. The freeze-out example is numerical.

## Couplings and open channels

Use the [parent assignment](../../LAW-0267/gauge/README.md), canonical radial field σ, angular field a, masses linear in r=f+σ, m=mσ=9059.320649 GeV, f²=.938272 M GeV, G=1555848.307 GeV and M=2.435×10¹⁸ GeV. Widths refer to a small-amplitude radial quantum at rest. The tree interactions are σ(∂a)²/f, −(Mᵢ/f)σ ψ̄ᵢψᵢ and −Mᵢ² σ χᵢ²/f for each real partner. Take mₐ=0. With x=Mᵢ/m and β=√(1−4x²), the partial widths in units Γ₀=m³/(32π f²) are

* 1 to two identical angular quanta.
* 4x²β³ per open Dirac component, including its antifermion.
* 4x⁴β per open real scalar, including the symmetry factor.

Only L at 1100 GeV opens. There are two Dirac and eight real scalar components. The 30 TeV Q and 100 TeV D,U channels, including partners, are closed to direct two-body decay. The all-sterile assignment retains equal masses and multiplicities but the χ quanta do not carry visible charges. These tree checks reproduce [LAW-0267](../../LAW-0267/charged/README.md). The [inherited](../../LAW-0266/cold/README.md) small ζ portal alone gives a symmetric-phase Higgs trilinear of magnitude ζ m_h²/f per real component. Ignoring the final masses bounds its four-component rate at 2.33×10⁻¹⁷ Γ₀. This is omitted, along with tiny gravitational mixings, off-shell processes, higher loops and any independent mixing or decay operators.

For σ→VV use the transverse vacuum approximation in the unbroken gauge basis, neglecting electroweak breaking compared with m. Following the spin-zero and spin-half loop functions in [Djouadi, Sec. 2](https://arxiv.org/abs/hep-ph/0503173), set t=m²/(4Mᵢ²) and

    F(t) = asin²√t                            for t ≤ 1
         = −[2 acosh√t − iπ]²/4                for t > 1
    A_F = 2[t+(t−1)F]/t²,      A_S = (F−t)/t²
    Bⱼ = Σᵢ Tⱼ(i)[A_F(tᵢ)+2hᵢ A_S(tᵢ)]
    Γⱼ/Γ₀ = dⱼ |αⱼ Bⱼ/(2π)|²/2.

Here hᵢ selects the charged conjugate scalar pair, and d=(1,3,8) counts adjoints in Y,W,g order. In ordinary hypercharge normalization the indices including spectator dimensions are D=(1/3,0,1/2), U=(4/3,0,1/2), Q=(1/6,3/2,1), L=(1/2,1/2,0). Coherently sum all species, including L above its cut. At low external momentum A_F→4/3 and A_S→1/3, giving color B=14/3 with sterile partners and 5 with charged D,L. Opposite phase windings do not change the radial sign. Run the [one-loop inputs](../../LAW-0269/heavy/README.md) to m, using inverse couplings (59×5/3,29.57,8.47) at 91.19 GeV, SM coefficients (41/6,−19/6,−7) and Δb_Y=Δb_W=2/3 above L, increased by one half for the charged scalar pair. The color scale stress m/2 to 2m stays below Q and moves hybrid gluon branching from 1.372% to 1.096%. This is not a higher-order uncertainty estimate.

| Assignment | Γ/H₀ | e when H=Γ | BR aa | BR L | BR χ | BR YY | BR WW | BR gg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+L hybrid | .00636668 | 4.05346×10⁻⁵ | .885873 | .095380 | .005977 | .0000272 | .000522 | .012220 |
| Sterile | .00635674 | 4.04081×10⁻⁵ | .887258 | .095529 | .005987 | .0000253 | .000536 | .010665 |

The hybrid total is 3.65416×10⁻⁹ GeV. Here H₀=G²/(√3 M), H/H₀=√e and e=ρ/G⁴. H=Γ marks a rate crossing, not a sudden switch. Decays begin earlier. Dust persisting from e=.5 to 4.05×10⁻⁵ would delay the pivot by ln(.5/.0000405)/12≈.785 e-fold relative to radiation. The actual mixture need not be dust.

## What can a self-produced bath block?

A test of feedback, conditional on a common temperature for charged products. Use asymptotic mass shifts M*²=Mᵢ²+cᵢT² in phase space. Freeze couplings at m. For L and its charged partners adopt c_L=(3g₂²+gY²)/16. For vectors use c_g=g₃² with six light quarks, c_W=7g₂²/6 and c_Y=7gY²/6. The latter two take 11/12 from the standard spectrum, 1/12 from the Dirac doublet and 2/12 from its scalar pair. This sharp extrapolation treats L as relativistic in screening even at low T. Above 30 TeV adding colored charges only increases the adopted vector screening masses. The choice tests hard pole kinematics. [Thermal gauge spectral functions](https://arxiv.org/abs/1310.6982) show why on-shell substitution cannot capture spacelike cuts or widths.

Use β*=√max(0,1−4M*²/m²). Keep vacuum vertices. For L fermions multiply by (β*/β)³ tanh(m/4T), a massive-Dirac phase-space proxy. For partner scalars multiply by (β*/β) coth(m/4T). For transverse vectors multiply by β*[(1+β*²)/2]² coth(m/4T), from the field-strength vertex evaluated on transverse massive poles. The net tanh and coth factors subtract the inverse equilibrium fluctuation from emission for a coherent parent. Treat freely streaming angular daughters with unit vacuum rate. This omits nonthermal Pauli filling, polarization changes of the thermal fermions, gauge-vertex corrections, angular recapture and collisional energy loss. It is not a resummed in-medium width.

The pole cuts close at T=4.711 TeV for gluons, 6.645 for W, 11.408 for Y and 15.241 for L and partners. At 5 TeV the surviving nonangular share is .05129. At 537 TeV none of these visible two-body cuts is open. Within this closure a bath starting cold cannot cross the last threshold via these channels alone. Taking gρ≤207.25 yields e_vis≤6.279×10⁻⁷ or at most 1.55% of the total at the vacuum H=Γ crossing. Off-shell reactions or a nonequilibrium population can evade this result.

A stronger comparison avoids a temperature history. Over each interval of width 5 GeV below 30 TeV use the lower endpoint for the decreasing phase and tanh factors, and the upper for increasing coth. Above 30 TeV all retained visible poles are closed. Arb verifies every cell also for multipliers .5 and 2 on all thermal mass shifts. Γ_nonangular/Γ₀<.12883, hence the instantaneous nonangular branch is below .11413.

Suppose only direct decays from cold radial parents, no initial visible radiation, all nonangular products immediately radiative and visible, freely streaming angular daughters and no reverse energy exchange. If q≥0 is the total net parent loss and a_s the scale factor, the added comoving visible radiation is bounded by .11413 ∫a_s⁴ q dt. The integral is exactly the total comoving radiation added. A pre-existing angular share or remaining matter only lowers the visible fraction. Thus this channel cannot reach 90% for any expansion history in the stated radiative closure. In a subsequent purely radiation era with gρ=gₛ≤207.25 at release and standard entropy evolution the relativistic equivalent would be at least 17.78 extra neutrino species until the population becomes massive. This comparison does not apply to later axion absorption, substantial visible matter storage, extra heating, nonzero traces during conversion or a cascade. It is a failure of the simplest irreversible mechanism.

## Is L the dark matter?

The vectorlike (1,2,−1/2) is a charged and neutral Dirac pair. At diagonal couplings the fermion has a conserved vector number and the lightest component is stable. A neutral lightest state is assumed here. No protection against additional mixings was derived. This is not the split neutral pair of the [older singlet model](../../LAW-0264/proton/README.md). The neutral Dirac state has elastic Z exchange. With reduced neutron mass μ, the zero-momentum neutron cross section G_F²μ²/(2π) is about 7.42×10⁻³⁹ cm². An unsplit standard-halo Dirac doublet faces [direct detection exclusion as the full dark sector](https://arxiv.org/abs/1711.05274). Splitting, suppressing the abundance, or allowing decay would require additional physics.

**Cold injection fails before relic accounting.** If all daughter fermions are collisionless and the parents at rest, their physical momenta after injection are bounded by p*=4394 GeV. Expansion only redshifts previously injected momenta. Even filling all eight fermion states to Pauli saturation gives n≤8p*³/(6π²)=1.14614×10¹⁰ GeV³, hence ρ_L≤mn/2. The fraction is bounded by 2.186×10⁻⁷ at the nominal H=Γ crossing, and .000887 at e=10⁻⁸. A sudden-decay stable L injection equal to .09538 of the density at the crossing would overfill the available states by over 400,000. Moving parents, rescattering that raises the daughter momenta, annihilation or rapid decay invalidate that simple bound.

For clarity [the log](channels.log) also tests a deliberately inconsistent dilute extrapolation. Assign fraction P at the crossing to sudden decays, let all other energy and all L scalar and gauge products heat instantly to g=207.25, and neglect all fermion depletion. With visible fraction F one obtains Y_L=3T P BR_L/(2mF). At P=.4 this would give Ω_Lh²≈1.20×10¹¹. This number is rejected by both blocking and thermal feedback. It is not a predicted relic.

Conversely if a hot, populated sector equilibrates L, early injection can be erased. The independent [numerical check](relic.py) copies the [earlier freeze-out proxy](../../LAW-0264/proton/freezeout.py), using g=86.25 and effective annihilation rate K/M_L² with K=g₂⁴(21+3t²+11t⁴)/(512π), t=.36/.65, g₂=.65. At x=M_L/T=5, n_eq⟨σv⟩/H≈1.97×10¹⁰. The nominal relic is Ωh²=.11247 at x_F≈27.04, ranging .09437–.1394 when varying the rate by ±20%. This diagnostic excludes scalar coannihilation, splitting, nonthermal populations and changed entropy. The actual bath-free relic is unidentified. Neither estimate removes the Z constraint or solves the partner relic problem.

Time uses proper decay rates and the supplied H. Length uses masses and the state-counting volume. A metric realizing the same records remains possible.
