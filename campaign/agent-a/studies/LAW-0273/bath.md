# The gravitino mass is not fixed by the inflationary energy

[Calculation](bath.py) · [Arb outputs](bath.log) · [Bino and L](relic/README.md) · [Breaking source](local.md)

For a supergravity background with vanishing D term, V=F_total²−3w²M², where F_total is the norm of auxiliary fields and w the gravitino mass parameter. Only a nearly flat, tuned vacuum gives w≈F_total/(√3M). During descent the order source G² alone can give positive V=G⁴ with vanishing superpotential on the slice. At the cold minimum the order auxiliary field vanishes. Hence **.574 keV is the inherited initial Hubble scale**. It can be a gravitino mass if an independent cold hidden auxiliary of that size is chosen. The [local action](local.md) uses such an independent hidden sector. With w=3 TeV it instead needs √F_hidden=1.125×10¹¹ GeV. It leaves a large hidden vacuum adjustment. The chosen soft operators and gaugino masses need a mediation mechanism.

## Thermal controls

Use the [.574 keV counterfactual](bath.log) as a stable two-helicity relativistically decoupled particle with no subsequent dilution. Standard entropy conservation and Fermi statistics give

    Y_eq=135 ζ(3)/(4π⁴ g_s),     Ωh²=2.742×10⁸ (w/GeV) Y_eq.

See [thermal gravitino review §2.4.2](https://arxiv.org/pdf/0812.3155#page=24). The prompt temperature ceiling T=(30 G⁴/(π² g))^(1/4) converts all initial energy immediately to a homogeneous bath with g=g_s. It does not establish equilibration.

| g | T ceiling in TeV | Ωh² | Dilution to .120 |
|---:|---:|---:|---:|
| 106.75 | 639 | .614 | 5.12 |
| 228.75 | 528 | .287 | 2.39 |
| 405 | 458 | .162 | 1.35 |

The last count adds 47 chiral components (46 vectorlike and N) at 3.75 each to 228.75. These are idealized benchmarks, excluding order and hidden components. They do not describe simultaneous threshold occupation in a split solution. Even the third case overproduces dark matter if fully thermal. A late cold history could instead give a tiny abundance. A Lyman-α prediction would need the momentum distribution and component fraction.

## Inverse-decay stress tied to the gauge scales

For an equilibrated Majorana gaugino of mass m_g with two spin states, take one effectively massless gauge-boson channel and the [goldstino-limit coupling](https://arxiv.org/abs/hep-ph/9709356). Use Γ=m_g⁵/(48πM²w²). At w=.574 keV the 280 and 410 TeV examples have vacuum widths 5.84 and 39.34 GeV. For these points the masses are below √F_hidden. Do not extrapolate this interaction to arbitrary superheavy thresholds. The intermediate .002275 GeV and 3000 GeV mass points in the log are rate stresses only.

Assume a single radiation bath with fixed g, H(T)=π√(g/90) T²/M, no stimulated factors, a Maxwell–Boltzmann parent and a relaxation model normalized to the relativistic Fermi density. For x=m_g/T and r=Y/Y_eq use

    dr/d ln x = [2/(3ζ(3))] [Γ/H(m_g)] x⁴ K₁(x) (1−r).

This uses the equilibrium decay density n_g Γ K₁/K₂ divided by H times the relativistic target density. The mixed statistics and assumed momentum shape are approximations. On 1≤x≤2, K₁(x)≥exp[−2 cosh(.5)]/2 from its integral on [0,.5]. Even with g=405 the integrated relaxation depth is above 548,000 for 280 TeV, and above 1.72 million for 410 TeV. A prompt radiation fraction of at least .140 or .643 would be needed to start at T≥m_g at that g. Conversely, starting at x≥50, cosh t≥1+t²/2 gives K₁(x)≤√(π/(2x))exp[−x+1/(2x)]. Integrating the tail bounds this channel's depth below 4.24×10⁻¹⁰ for the two cases at g=106.75. Arb encloses these reduced bounds.

Neither case controls all scattering channels, the time-dependent goldstino direction, nonthermal production during descent, heavier hidden-sector decays or entropy release. One gravitino per decaying L with would-be Ωh²=.13315 would add only 6.95×10⁻¹¹ in the .574 keV example before dilution. Actual decay times and stability may differ. The field-only histories lack a calibrated visible temperature. We therefore cannot extract a unique abundance from them. In particular the heavy-gravitino illustration should not be assigned the light-particle relic or a zero relic by assumption.
