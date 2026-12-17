# Radiation is possible. Matter and expansion alone leave the scalar free.

[Design](plan.md) · [Follow-up](rival.md) · [Equations and runs](run.py) · [Log](run.log) · [Lean](Sky.lean)

The replacement admits an exact flat radiation solution through H=m. It also supplies an independent homogeneous scalar. Even the same initial density, pressure, scale factor and H can lead to a 60–72% change in the late coherent energy per entropy in the finite example below. This is a model sensitivity test. There is no measured relic prediction here.

## Coupled expansion

Take the parent dynamical action literally in four dimensions with signature (−+++), Φ>0 and zero net vacuum density. The four-form enforces the γ volume locally and the multiplier is constant. Variation of Φ gives R(γ)=3m²(Φ−1). Eliminating Φ gives metric f(R)=R+R²/(6m²). Matter couples to γ. For a conserved perfect fluid set Y=Φ−1, x=m times γ proper time, V=dY/dx, h=H/m, r=ρ/(3M²m²) and τ=(ρ−3P)/ρ. In flat expanding FLRW the trace, conservation, 00 equation and curvature identity give

    Y′=V,   V′=−3hV−Y+τr,   r′=−(4−τ)hr,
    B=(1+Y)h²+hV−r−Y²/4=0,   h′=Y/2−2h².

Differentiation gives B′=−4hB. At r>0 the quadratic has one positive simple root. The code uses that root, so the scalar changes expansion throughout. The Einstein-frame velocity is taken with respect to √Φ times the proper time increment. With σ=√(3/2)M ln Φ and potential 3M²m²Y²/(4Φ²), the scalar to fluid energy ratio is (V²/Φ+Y²)/(4r). For τ=0 and Y=V=0 the exact solution has h=√r at every positive density. This removes the [previous two-link radiation obstruction](../../LAW-0238/early/README.md) in this particular background. The Einstein scalar has a positive kinetic term and metric principal cone, and the ideal radiation sound speed squared is 1/3. The arbitrary-density statement concerns classical equations, with the usual big-bang singularity still present.

## A regular mode remains

Write C=π²g/30, U=(ρ/C)^(1/4), U★=(3M²m²/C)^(1/4). U is the temperature for the specified ideal radiation and otherwise a density label. U★ marks H=m on the exact radiation solution. At first order around that solution h=1/(2x) in the scalar equation with big bang x=0. Its regular mode with initial displacement A is

    Y=A 2^(1/4) Γ(5/4) J_(1/4)(x) x^(−1/4).

The other mode diverges at x=0. The late oscillation amplitude is A D x^(−3/4) with D=2^(1/4) Γ(5/4)√(2/π). Regularity therefore leaves A free even after discarding the singular mode. With no later production, decay or dilution beyond entropy conservation the inferred cold density is approximately

    ρ0=(3/4)M²m² A² D² 2^(3/2) (T0/U★)³ g_s0/g.

Use ℏ=c=k_B=1 and the [specified inputs](plan.md). The parent cold target is a normalization for the fit. The coupled numerical check starts from the Bessel solution at U=10U★ and gives 0.99941 times target for all three fitted amplitudes at the later evaluation. The sign of A remains free at this order.

| m in meV | U★ in TeV | K^(1/4) in TeV | fitted abs(A) | finite trace / target | matched H rival / baseline |
|---:|---:|---:|---:|---:|---:|
| 6.3 | 2.11745 | 3.06498 | 7.2573×10⁻⁷ | 508960 | 1.59980 |
| 13.4 | 3.08813 | 4.47002 | 6.0094×10⁻⁷ | 650660 | 1.68067 |
| 20 | 3.77275 | 5.46100 | 5.4369×10⁻⁷ | 737060 | 1.71724 |

## Finite trace intervention

The scalaron mechanism and its thermal history have precedents in [Shtanov 2021](https://arxiv.org/abs/2105.02662) and [Shtanov 2024, §§5–6](https://arxiv.org/abs/2409.05027). Use the latter's Eq. (5.1) as an order-of-magnitude high-temperature anomaly input only. Choose a conserved barotrope with

    τ=w(U)/[C ln²(U/0.19 GeV)],
    z=clamp(ln(U/0.5 TeV)/ln 2,0,1),    w=z²(3−2z).

The imposed window isolates early driving. It omits later QCD and electroweak physics. Neither the coefficient nor the transition is an accurate Standard Model equation of state. The constant g approximation extends through the electroweak era in this test. There is no claim of nonadiabatic excitation by the late QCD crossover. Initial data at H≫m differ from preparation already tracking equilibrium at H≪m. At the upper window boundary τ is small, but setting Y=V=0 in the high-density past still gives V′=τr.

Integrate in n=ln(U★/U), with dx/dn=4/[(4−τ)h]. The table starts at 10U★ with zero displacement and velocity and evaluates at L=1/√r=800. Once the source has been shut off and h≪1, the adiabatic cold estimate uses the Einstein scalar energy times (a_E/a_E0)³ for present Φ≈1,

    ρ0 ≈ (3/4) M²m² (V²/Φ+Y²)/√Φ (T0/U)³ g_s0/g.

The √Φ factor in the denominator accounts for the converted volume together with the Einstein energy. These ratios diagnose excessive energy per entropy **if the oscillations persist**. No extrapolation of radiation domination to today was used. Across nine smooth zero-start histories at 3, 10 and 30 times U★, sampled abs(Y) stays below .00056, the scalar fraction below 8×10⁻⁶ and abs(H/H_GR−1) below .0028 through evaluation. Despite this small early backreaction the ratios range from 1.62×10⁵ to 1.40×10⁶. Sudden shutoff at 1 TeV instead gives 582606, 610884 and 754389 for the three 10U★ runs. The smooth results vary by less than 1% between L=400 and 800 and by less than 10⁻⁶ relative on tightening DOP853 relative tolerance from 2×10⁻¹⁰ to 10⁻¹¹. These are numerical checks at sampled points, with no bound on thermal modeling error or later entropy production.

## Two rivals and a discriminator

* Holding the barotrope and density endpoints fixed, integrate backward from Y=V=0 at U=0.5 TeV. Exact backward evolution leads to zero oscillation thereafter by uniqueness. The log reports rounded initial data. Forward replay leaves an energy proxy below 10⁻⁸ target at the switch. This construction uses two free scalar data and does not match initial H.
* In the [exploratory extension](rival.md) fix even h=100 and r=10000 initially. Every Y>−1 with V=(Y²/4−h²Y)/h satisfies B=0. Choosing Y=.004 gives V=−.39999996 and the last column. The difference exceeds the 1% design threshold for all three masses. The pressure, density and expansion match at the calibration event, while h′ shifts by .002. A measurement of expansion drift sensitive to this tiny change, or an independent curvature reading, could distinguish the preparations. Such a reading requires an additional calibrated gravitational probe. No observational precision is assumed. The calibration matches only a snapshot.

## Limits and verification

The scalar is treated as a propagating degree of freedom. A low-frequency truncation of a curvature expansion alone cannot justify following a pole at m or evolution at H≫m. K^(1/4) is a susceptibility scale without an established interpretation as a cutoff. All initial U exceed it. Treating one expected count per thermal four-volume as necessary would fail there since K/U⁴=(C/8)(U★/U)⁴. No such necessity follows from the classical field equations. The γ metric supplies proper duration and spatial scale independently. Density labels order the evolution but supply neither interval. A fundamental metric with the same records remains possible.

Run `bash replay.sh` with the parent dependencies, Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to initialized Mathlib 4.19.0. The flag `--skip-lean` runs the numerical and solver checks only. [Five kernel checks](Sky.log) cover propagation, simplicity, matched calibration, acceleration split and departure from zero trace response for positive source. Four real polynomial Z3 negations test propagation, simplicity, the Einstein constraint and the radiation solution. The field equations, regular-mode analysis, integration and abundance interpretation remain outside those checks. This independent physical challenge uses the parent action and targets. Numerical refinements are self-checks. A viable early-state selection rule and a realistic plasma evolution with uncertainty and a justified ultraviolet domain remain open.
