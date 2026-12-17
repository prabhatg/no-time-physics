# Returning the proposed multiplets to the thermal equations

**Two common colored masses pass at nominal response. A rate variation removes one.** These are numerical tests of an equilibrium closure. They do not settle the [initial state](../return/ensemble.md).

[Plan](plan.md) · [Mass scan](extension.md) · [Singlet extension](singlet.md) · [Results](heat.log) · [Solver](heat.py) · [Momentum integral](kernel.cpp) · [Opacity](opacity.py)

Use the [LAW-0261 current](../../LAW-0261/current.md) with one D, no flavor rotation and common temperature for the radial and angular gases. Denote temperatures divided by radial mass m=9059.32 GeV by t (visible) and a (scalar). Keep the initial pressureless reservoir at G⁴, both baths initially empty, with G²=mf/√32. No abundance used. Use an equilibrium Fermi integral for each active D,U,Q,L with 12,12,24,8 degrees of freedom per copy and the mass thresholds in the [joint scan](../gauge.md). DDQLN additionally includes two singlet states of mass G. Annihilations are represented by equilibrium pressure, with exact trace work in the fluid equations. The older control uses only 106.75 SM degrees. Keep the scalar phase opacity due to the winding triplet and gluons of the parent. The normalization multiplier is varied separately.

Add the open L channel to the gluon decay kernel in units of Γ₀=m³/(32π f²). For x=m_L/m, p_L=d ln m_L/d ln r, b²=max(0,1−4(x²+c_L²t²)), E²=1+p²,

    K_L=8 p_L² x² b³ [1−2⟨n_F((E+p b cos θ)/(2t))⟩].

This uses a massive phase-space proxy and the angular average in the moving frame. Apply the same kernel at p=0 to the reservoir and under the integral over p² dp/(2π²) against the difference of Bose distributions for inverse exchange. It vanishes at equal temperatures in the exchange term. The 8 includes two components. c_L=.25 is a trial thermal dispersion. The cubic stress has p_L=3. A bare L has p_L=0. Gluon dispersion is .5, α_s=.08 in the decay and .06 in the inherited opacity. These are independent effective inputs.

With N=ln expansion, D=ρ_m exp(3N)/G⁴ and V,U the visible and scalar comoving energies in units of G⁴, track D exp N+V+U−1 against the integrated work of the reservoir and both traces. At the endpoint set S=(4V−trace_V)G/(3 T exp N), V₀=(.75S)^(4/3)/(π²g/30)^(1/3) with g=106.75. Report the high-temperature entropy equivalent shift −ln V₀/4 and radiation proxy 2.85792356 U/V₀. Require |shift+.08|<.05 and Δ<.1. These are design screens. The .05 tolerance is the inherited pivot comparison, unrelated to the interval integration error.

| Case | Visible peak TeV | Shift | Δ proxy | Pass |
|---|---:|---:|---:|---|
| D 60 |401|−.1140|.05223|yes|
| D 60 + L 1.1 |394|−.1217|.02525|yes|
| DDQL 60 |379|−.13425|.02525|no|
| DDUQQL 60 |367|−.14504|.02525|no|
| DDQLN 30 |369|−.11503|.02525|yes|
| DDQLN 45 |379|−.12638|.02525|yes|
| DDQLN 60 |379|−.13439|.02525|no|
| DDQLN 45, opacity ×10 |353|−.16815|.02526|no|

At DDQL 60 doubling quadrature resolution and tightening time tolerances changes the shift by <10⁻⁷. The visible equilibrium trace from numerically negligible tails below 10⁻¹⁰⁰ of the energy is set to zero before interpolation to avoid overflow in spline slopes. Residuals test consistency of these equations. At 45 including the singlet changes the shift by −.000147. The .02677 reference floor for decoupling at g=106.75 does not apply with extra entropy degrees or incomplete equilibration.

The solver omits the singlet's collision kernel, weak phase scattering, strong scattering off spectators, frequency-dependent damping, hard absorption continuum and nonthermal occupations. The pressureless initial condition is unsupported, the SM gas uses constant g through the weak epoch and the end precedes QCD cooling. The separate trace and late relic calculations assume specific subsequent histories. There is no seamless reheating or perturbation likelihood. A common expansion clock and physical momentum scale are inputs in all rows. A metric twin is possible.
