# What the trace can tell us about the cold component

[Internal challenge](design.md) to [B #564](https://github.com/prabhatg/no-time-physics/pull/564) using the [LAW-0262 trace inputs](../../LAW-0262/trace/README.md). [Calculation](challenge.py) and [results](challenge.log). Run `bash replay.sh` in this folder. Arb checks inequalities at 160 bits and printed values are rounded. Analytical reductions, paper inputs and numerical ODE comparisons are separate from those checks.

## Is there a positive floor from the first two orders?

Take massless SU(3) with n Dirac flavors, A=1+5n/12, B=1+n/6, b=11−2n/3. From [Kajantie et al., §VI and Appendix A](https://arxiv.org/pdf/hep-ph/0211321), the first pressure corrections in units of T⁴ are −A g²/6 + 2 B^(3/2) g³/(3π). At fixed μ/T and one-loop running, d(g)/d ln T=−bg³/(16π²). Therefore

    c₄ = d(P₂/T⁴)/d ln T = A b α_s²/3,
    c₅/c₄ = −6 g B^(3/2)/(π A).

At μ=2πT, α_s(91.19 GeV)=.118 and a top step at μ=173 GeV, c₄ is .15309 at 5 GeV, .05239 at 500 GeV and .01782 at 1.5 PeV. This reproduces B's leading estimate. **The plasmon correction exceeds that term across the full test.** Over 5 GeV ≤ T ≤ 1.5 PeV, π ≤ μ/T ≤ 4π, bound α at both endpoints by monotonicity, then allow each possible n independently. The ratio magnitude exceeds 1.15 even in this enlarged domain. The code checks a looser 1.13 margin. The sum is negative in this truncation. No physical negative trace or positive lower bound follows.

As a stress, activate three extra triplets at μ=45 TeV (D and the two members of Q). The 37.123 PeV spectator stays above the entire μ interval. At μ=2πT, T=1.5 PeV the leading estimate becomes .02039 and the two-term sum −.00549. The steps compare asymptotic coefficients on open intervals. They omit massive pressure, the spurious step derivative, finite matching, Higgs dynamics and the change of masses with the rolling field. A proper continuous pressure must replace these steps near thresholds.

We cross-check **total** equilibrium SM trace inputs separately. The nearest inherited [electroweak crossover rows](../../LAW-0262/trace/plasma.csv) to 140,160,170 GeV give c in .5735–.7103 including their printed error at those points. The [crossover calculation](https://arxiv.org/pdf/1508.07161) includes Higgs condensate and vacuum terms, so adding the QCD stress above would double count. The [high-temperature rows](../../LAW-0262/trace/sm.csv) near 500,2500,10000 GeV, based on [SM thermodynamics](https://arxiv.org/abs/1803.01038), give intervals straddling zero if w and g_ρ vary independently within their printed errors in c=π²g_ρ(1−3w)/30. The log quotes the outer product endpoints since 1−3w changes sign. These boxes are stresses without likelihood weights. A correlated pressure, interaction and threshold error estimate is still needed. The [earlier ideal-carrier bound](../../LAW-0262/trace/tracking.md) assumes the rest of the trace is nonnegative.

## Which preparations does the proposed ceiling cover?

Use the parent f, ε=f/(√6 M) and m₀=.0755²/f. Suppose the radius is settled, positive tilt dominates, m=√(εc) T²/f, X=θ+π/2 and k²=sin²(X/2)+(Ẋ/2m)²<1. With D the increase of comoving entropy after preparation, the adiabatic action estimate is

    F = m₀ f √(εc) J(k²) / [(s/T³) T (.44 eV) D],
    J(q) = 8 [E(q)−(1−q)K(q)]/π ≤ 8/π.

The elliptic parameter is q. J increases since J′=4K/π>0. The limiting value at the separatrix bounds the initial librating action, where adiabatic transport itself can fail. At 2500 GeV the [central EOS](../../LAW-0262/trace/eos.py) gives c=.01131290469, s/T³=45.99004508. With D=1 one gets .00020580 for q=.5 (B's sudden preparation), **.00041148 for q=.9**, and a supremum .00048583. The smaller number cannot bound arbitrary initial displacement even using that same extrapolation. Under the alternative leading-only SM trace with s/T³≥45, D≥1, π≤μ/T≤4π, maximizing c at πT gives the logged conditional upper function, below .000988 at 2500 GeV. This alternative is illustrative given the failed perturbative hierarchy. The earlier nonlinear dispersion and unknown damping prevent interpreting either as a measured or guaranteed final yield.

Two additional challenges have an explicit energy price.

* At 2500 GeV deposit homogeneous momentum f²Ẋ/s=.44 eV/m₀. Kinetic energy is 1.142×10⁻⁶ of radiation and |Ẋ|/(2m)≈2621. The field rotates and the libration bound does not apply. This tests the premise with a [kinetic misalignment](https://arxiv.org/abs/1910.14152) initial condition. The trace breaks shift symmetry. Neither charge survival through trapping nor the source of this momentum is established.
* At 4 GeV an ideal short torque at the minimum with integral ∫τ dt=2f²m√q imparts work 2q εcT⁴ per volume. A source losing this same energy, below 6.65×10⁻¹² of the bath for q≤.5, can bracket F=1 between q=.3 and .5. Even at 5 GeV q=.9 gives formal F=1.92. Thus the 4.87 GeV point was specific to one action. These budgets use rounded parent c, s/T³, ρ/T⁴ in the script, neglect the small χ term in the hot tilt and assume prompt transfer. A phase-coherent source with suitable lifetime and couplings is extra physics and has not been shown in the candidate.

## A controlled switch with the same final bath

Model a traceless reservoir transferring to visible radiation. In the spectator approximation, ignore trace corrections to expansion, pressure and entropy but retain the torque enhanced by M/f. Neglect fluctuations, drag and the field's fractional work. For N=ln(a/a_f)≤0 let ξ=ρ_visible/ρ_total=exp(2pN), H=H_f exp(−2N), with energy transfer +2pHρ_visible and exactly the opposite reservoir sink. Then T/T_f=exp[(p/2−1)N], visible comoving entropy relative to the endpoint is ξ^(3/4) for constant degrees of freedom, and m/H=R√ξ with R=800. The reservoir need not be a thermal bath. Stop transfer at N=0. The toy schedule and constant trace are inputs, unrelated to any fit to the return ensemble.

For a small displacement divided by its early value, solve x″+x′+R² exp(2pN)x=0. The regular solution as N→−∞ is x=Γ(1+ν)(2/y)^ν J_ν(y), with ν=1/(2p), y=R exp(pN)/p. The early limit defines a mathematical boundary condition. A finite interval from −12/p suffices to cross-check by direct DOP853 integration from the analytic initial data. The instantaneous harmonic action at the endpoint divided by sudden preparation at the same T_f and displacement equals x²+(x′/R)². This already includes the effect of visible entropy growth. Applying a second entropy factor during this ramp would double count.

All ramps have the same visible entropy fraction .00022964 at m/H=3, yet the action ratios are .00000156, .00009240, .08295 and .99840 for p=1,2,100,10000. The initial diagnostic guess below .00001 for p=2 failed. The result passes the weaker .00010 check and the independently specified ODE tolerance. Fast switching requires comparison with the oscillation rate as well as H. The entropy is for the visible fluid alone. There is no total microscopic entropy or source derivation here.

## Thermometry and records

With c, s/T³, D and the hot relic yield held fixed, the small-angle cold to hot ratio measures X_i²/T_i for vanishing initial velocity. The pairs (.01 rad,2500 GeV) and (.02 rad,10000 GeV) are indistinguishable at this order. A measured cold fraction, thermal spectrum and calibrated expansion history would still need an independently constrained initial action and entropy transfer. Preparation temperature remains an input. Oscillation counts per expansion factor are record ratios, while absolute durations use the calibrated H and wavelengths use the background metric. A metric with identical records remains possible.
