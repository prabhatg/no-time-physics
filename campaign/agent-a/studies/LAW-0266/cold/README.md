# The cold eigenstate tests both vacuum slopes

**A very small mixing angle can still destabilize the vacuum.** With a radial counterterm chosen to hold the cold minimum, the inherited 45/300/45 TeV assignment is a saddle in the minimal two-field truncation. At 100/100/30 TeV the local pole survives. Its central range is 52.92 μm and the radial matrix element changes its scalar charge by only about one part in ten million. A further angular tadpole test exposes a separate dependence on the vacuum subtraction.

[Protocol](design.md) · [Tadpole extension](stress.md) · [Calculation](cold.py) · [Output](cold.log). Run `bash replay.sh`. The derivations are analytical. Arb checks the displayed reduced model, SymPy differentiates the local scalar Hessian, and Z3 checks two exclusions and two alternative stiffness assignments.

## Positive Hessian first

Let σ=r−f and a=fθ be the cold canonical fluctuations, z=r²/f², A=exp(βY/M), B=4β/M, Y=r sin θ and β=1/√6. Use

    V=U(z)+A⁴ W(z)+χ(r)(1−cos θ).

Set W(1)=0, U′(1)+W′(1)=0 and match the total radial stiffness to mσ=9059.32 GeV. This includes a separate Einstein-frame radial tadpole if needed. It is a paid choice. With P=W′(1), the off-diagonal mass squared is c=2BP/f. The phase diagonal is m₀²=χ/f². In units mσ σ and m₀ a the dimensionless quadratic form has diagonals one and off-diagonal −R, R=−c/(mσ m₀). For |R|>1 a negative direction survives adding extra states if this principal block is held fixed. Kinetic terms are canonical and positive, and this local effective potential neglects self-energy momentum dependence. We call the eigenvalues poles within that approximation.

Use the specific quadratic matching of the linear fermion masses with

    C=[3(D⁴+2U⁴+4Q⁴)+2L⁴]/(16π²),
    W(z)=w₀+p₀z−(w₀+p₀)z²−C z² ln z,
    P=−C−p₀−2w₀,    W″(1)=−3C−2(p₀+w₀).

Here D,U,Q,L inside C denote cold masses in GeV. Bound |w₀|≤3020 GeV⁴ and |p₀|≤.052662 H² f²/2. An enlarged local action, a different chiral response, or a separate large origin subtraction can change this relation. The positive-pole examples do not prove global stability.

| D/U/Q in TeV | C in GeV⁴ | c in GeV² | R at χ^(1/4)=75.5 MeV | Light eigenvalue in GeV² |
|---|---:|---:|---:|---:|
| 45/300/45 | 3.082×10²⁰ | −2.734×10⁻⁷ | 8.0037 | −8.968×10⁻²² |
| 100/100/30 | 5.761×10¹⁸ | −5.112×10⁻⁹ | .14963 | +1.390×10⁻²³ |

Use the determinant divided by the larger eigenvalue to avoid cancellation. Restoring positivity at the first point by changing only mσ requires mσ>72.51 TeV centrally. Changing only the phase diagonal needs m₀>30.18 meV. Either repair changes the model. At the second point the light mass is 3.72875 meV and the range is 52.9204 μm. Across the [inherited susceptibility interval and Lee interpolation](../../LAW-0262/force/README.md) with χ^(1/4) from 75 to 76 MeV the endpoint ranges are 53.645 and 52.211 μm. The positive pole and the contour comparison were also checked using a single Arb interval. These use the prior tabulation and interpolation assumptions, not an independent reanalysis of the torsion data.

For strength exactly 1/3 the central 54.03390 μm absolute and 56.97633 μm positive contour crossings permit R up to .24953 and .39575. This uses the small m₀/mσ limit, with relative error below 10⁻²⁸ here. Along D=U, Q=30 TeV these imply upper masses 113.76 and 127.74 TeV before the gauge test. At χ^(1/4)=75 MeV these fall to 106.19 and 124.84 TeV. The contours use the same data.

## What an atom sees

The normalized light vector in the (σ,a) basis is (t,1)/√(1+t²), t=−c/(mσ²−m_light²)=6.229×10⁻¹⁷ at the second point. Keep the universal trace response β. At a fixed high gauge coupling the seven heavy colored thresholds contribute 7×2/27 to ∂ ln Λ₃/∂ ln r in one-loop matching. Include a light quark mass fraction s=.09 as an illustration, with three heavy SM quarks varying through the [Higgs minimum](../../LAW-0265/higgs/README.md). The leading [heavy-quark expansion](https://arxiv.org/abs/1804.07180) then gives

    ∂ ln m_N / ∂ ln r ≈ 14(1−s)/27 − ζ [s+6(1−s)/27] = .47185,
    ∂ ln m_e / ∂ ln r ≈ −ζ,      ζ=1.26607×10⁻⁵.

These are dimensionless slopes in the matter frame. The force charge of a body with radial slope k and angular slope h is [β+(M/f)(tk+h)]/√(1+t²) to leading order near θ=0. The pair strength in units of Newtonian gravity is twice the product of the charges. For h=0 the nucleon enhancement is 1.16×10⁻⁷ relative to β. An electron mass fraction .0003 reduces the charge by a further 3.48×10⁻¹¹. Nuclear binding, electromagnetic thresholds and isospin can exceed this last change. No precision composition prediction follows.

The relaxed angular stiffness is χ(1−R²). A residual matter constant J induces θ≈−BfJ/[χ(1−R²)] at first order. For |θ|<10⁻¹⁰ the central |J|^(1/4) must stay below 42.074 MeV. Include an illustrative CP response from the leading two-flavor pion mass factor √[1−4x sin²(θ/2)/(1+x)²], x=m_u/m_d=.48, with pion sigma term 50 MeV. Its logarithmic nucleon slope is h≈−.01168 θ. This isolated [CP-induced scalar coupling](https://arxiv.org/abs/2108.09071) assumes no other sources of CP violation. Varying θ over the indicated interval gives strengths .33025–.33642 for identical isoscalar bodies, below the interpolated absolute limit even at the longest range in the box. These are conditional input stresses.

The photon coupling to the CP-odd tensor remains α(8/3−1.92)/(2πf√(1+t²)), about 5.737×10⁻¹³ GeV⁻¹. The scalar admixture allows a distinct CP-even photon operator. The CP-odd coupling per pole mass rises by 1.139% compared with the unmixed prediction. This is smaller than the 5.36% relative change from varying the [QCD subtraction](https://arxiv.org/abs/1511.02867) by .04. A calibrated force range and photon amplitude could test this relation with improved hadronic inputs. They require supplied separations and exposure clocks.

## A later-order stress from the scalar loop

For the stable 100/100/30 assignment, how delicate is a fixed J? As an exploratory check retain the matched local potential and canonical kinetic terms and compute the explicit scalar one-loop logarithmic derivative −tr(H²)/(64π²) per ln μ² at fixed coefficients, with H the two-component Cartesian Hessian. This is an isolated EFT test. Use the [standard scalar determinant](https://arxiv.org/abs/hep-ph/0111209). Retune only an Einstein radial tadpole to enforce radial stationarity. In an orthonormal polar frame at f, θ=0, write Q=W″(1), d=∂ ln χ/∂ ln r. The angular derivative of H in that rotating basis has entries

    H′σσ=B(6P+4Q)/f²,    H′aa=2BP/f²,
    H′σa=2B²P/f+(d−1)χ/f³.

The trace derivative is basis independent. The equivalent shift in J per ln μ² is −tr(H H′)/(32π² B). The radial piece alone gives −mσ²(6P+4Q)/(32π² f²) ≈ +1.17944×10⁷ GeV⁴. With |d|≤10, the remaining terms contribute below 1.66×10⁻¹⁹ GeV⁴ in magnitude at central χ. This is about **3.76×10¹² times** the central J tolerance. The first attempted numerical margin on those remaining terms, 10⁻²⁰ GeV⁴, failed and was relaxed after direct enclosure.

The charge contribution to this scalar log is formally of higher loop order. The calculation tests a truncation where the charged thresholds have already been integrated out. It omits nonlocal, higher derivative and further matching terms. A running matter constant, other operators or a cancellation can absorb the shift. This is a sensitivity of the chosen matching, not a prediction for a running physical CP angle.
