# Can the same trace set gravity and all three gauge couplings?

**Independent physical challenge.** The Standard Model gives positive kinetic signs for all three gauge groups in this spectral boundary action. The three strengths fail a parameter-free sum rule. One vectorlike quark doublet and one vectorlike down quark can fit all three strengths plus gravity at one loop using two adjustable masses. The fit does not establish that these particles exist or that the full spectral action is stable.

[Design](design.md) · [Arb and Z3](scan.py) · [Output](scan.log) · [Lean](Trace.lean) · [Axiom audit](Trace.log)

## One normalization convention

Use the parity-even heat trace at unit heat time in cutoff units. A Weyl multiplet contributes half the full Dirac trace. Count each physical Weyl component once and absorb any universal doubling convention into κ. Prescribe the chiral representations as input. No chiral path integral or dynamical generation of that representation content is proved. Use Euclidean signs −R/(16πG) and FᵃFᵃ/(4g²) with unit connections, trace index T(fundamental)=1/2 for SU groups, Q=I₃+Y and T₁=(3/5)Y² summed over components. Neglect masses relative to the boundary Λ. Treat the vacuum subtraction separately.

Per four-component Dirac field the [heat coefficients](https://arxiv.org/abs/hep-th/0306138), including spin curvature and the spin magnetic term, give −R/3 and +(2/3) tr F² inside the common (4π)⁻². For a Weyl trace take half of each. Put u=κ/(3π), N the number of Weyl components and Tᵢ the sum of their gauge indices. Then

    M_Pl² = 1/G = u N Λ²/2
    Aᵢ(Λ) = 4π/gᵢ² = u Tᵢ.

A single SM generation Q,U,D,L,E has T₁=.1+.8+.2+.3+.6=2, T₂=1.5+.5=2 and T₃=1+.5+.5=2. Three generations with active left neutrinos and no right neutrinos give (6,6,6), N=45. This is the known [spectral action boundary relation, Eq. 3.18](https://arxiv.org/abs/hep-th/9606001). Neither gauge bosons nor the Higgs are separate spectral fermion slots. They do enter [running below the boundary](https://arxiv.org/abs/0809.0800). [LAW-0280](../../LAW-0280/content/README.md) instead set all bare kinetic terms to zero and ran signed vacuum determinants. Substituting that prescription here would count a different mechanism.

## Failed minimal boundary

Use the [specified inputs](design.md) and the MS running proxy with one Higgs. Match at μ=Λ. In the convention d gᵢ/d ln μ = bᵢ gᵢ³/(16π²), each Weyl field contributes 2Tᵢ/3, a complex scalar Tᵢ/3, a vector group −11C_adj/3. With t=ln(Λ/M_Z)/(2π) the predicted low-scale values are

    Aᵢ(M_Z) = 6u + bᵢ t,     b = (41/10, −19/6, −7).
    A(M_Z) input = (59.0100, 29.5800, 8.47458).

Fitting M_Pl and A₁ fixes u=5.81113 and Λ=1.06771×10¹⁸ GeV. The three inverse couplings extrapolated up from data are (34.8668, 48.2272, 49.6947). Running the predicted common first value downward gives A₂=16.2196 and formally A₃=−6.3534. This last extrapolation fails physically much earlier. The one-loop color coupling becomes singular around 27.33 TeV. That scale diagnoses breakdown, with no controlled inference below the singularity. Even discarding gravity, the 12, 13 and 23 crossings are 1.027×10¹³, 2.417×10¹⁴ and 9.634×10¹⁶ GeV respectively.

[Lean](Trace.lean) proves 115 A₁−333 A₂+218 A₃=0 for the minimal boundary at any u,t. It is negative throughout the data box enlarged by one inverse unit independently per group. [Z3](scan.log) excludes that enlarged box, while ±2 permits a gauge-only relaxed solution. The latter does not enforce gravity. The broad input box includes all eight corners of the parameter variations in the design. These are sensitivity tests, with no Gaussian significance or joint experimental covariance assumed.

## A fitted threshold rival

Use one mass Mⱼ per extra representation, common to its nⱼ copies. The same state count changes both the spectral action and one-loop running. Each copy adds Nⱼ components and Tᵢⱼ to the UV trace. Below Λ replace the previous prediction by

    Aᵢ(M_Z) = 6u + bᵢ t + Σⱼ nⱼ Tᵢⱼ [u + ln(Λ/Mⱼ)/(3π)].

The new Q,U,D,L,E are vectorlike Dirac versions of the usual multiplets. W and C are Y=0 real adjoint Weyl multiplets for weak and color respectively.

| Type | Nⱼ | T₁ | T₂ | T₃ |
|---|---:|---:|---:|---:|
| Q | 12 | .2 | 3 | 2 |
| U | 6 | 1.6 | 0 | 1 |
| D | 6 | .4 | 0 | 1 |
| L | 4 | .6 | 1 | 0 |
| E | 2 | 1.2 | 0 | 0 |
| W | 3 | 0 | 2 | 0 |
| C | 8 | 0 | 0 | 3 |

Solve each independent triple of columns (6,6,6), Tⱼ, Tₖ by rational inversion at fixed t. The u equation becomes u=a+d t(u,N). The residual has derivative 1+d/(4πu)>0 throughout [1,12] for this catalogue. Arb checks monotonicity and bisects sign brackets to 100 iterations. Reinsert both masses and check the original three equations within 10⁻²¹. Arb verifies inequality screens over the resulting enclosures. The sole rank-deficient pair D,L leaves 5A₁−3A₂−2A₃=44t. It allows a relaxed gauge solution but fails the gravity window 5.5≤t≤7 even with ±1 errors. No single type works there even with arbitrary nonnegative amplitudes. The initial unrestricted singular-pair test gave SAT. Adding the independently required gravity window makes the obstruction precise.

Of 320 full-rank pairs with multiplicities 1–4, four pass 1 TeV ≤ Mⱼ ≤ .01Λ at nominal inputs. The remaining 16 D,L cases are excluded as above. In particular a weak and color adjoint pair alone fails in the tested range. Masses and scales are in GeV.

| Pair | Copies | Added components | Λ | First mass | Second mass |
|---|---|---:|---:|---:|---:|
| Q,D | 1,1 | 18 | 9.581×10¹⁷ | 3.563×10¹⁵ | 6.538×10⁹ |
| D,W | 4,2 | 30 | 9.738×10¹⁷ | 1.362×10¹⁰ | 3.789×10¹¹ |
| Q,U | 3,4 | 60 | 1.539×10¹⁸ | 2.214×10⁴ | 2.004×10⁷ |
| Q,U | 4,4 | 72 | 1.420×10¹⁸ | 2.559×10⁹ | 5.348×10⁷ |

The smallest added dimension in this catalogue has Q=(3,2,1/6), D=(3,1,−1/3), u=5.15465. Its high-scale inverse strengths are (34.0207,46.3919,46.3919). The largest neglected fractional heat-weight suppression 1−exp(−M²/Λ²) is 1.38×10⁻⁵ in this fit. The numerical tolerances concern the leading equations. For the eight data corners the fitted Q mass spans 2.865–4.421×10¹⁵ GeV and D spans 2.823×10⁹–1.497×10¹⁰ GeV. Across the eight independent ±1 matching shifts only three corners remain within the required mass window. No robustness to arbitrary high-scale corrections follows. Four continuous parameters fit four inputs. Searches and abundance predictions would additionally require decay, mixing and production assumptions.

The inherited assumptions include a physical energy standard, common scale, spin manifold and backgrounds. An independent metric can carry all the same records. The four gauge and gravity numbers do not infer the full cutoff profile. This audit uses only the minimal exponential trace. Higher derivatives, large momenta, finite electroweak and gravity matching, running of G and two-loop effects are outside the comparison. The gauge fit cannot certify tensor stability.

Run `bash replay.sh` with the parent environment. Five Lean declarations, four Z3 exclusions and two SAT controls. Loop conventions and spectral geometry are analytical inputs.
