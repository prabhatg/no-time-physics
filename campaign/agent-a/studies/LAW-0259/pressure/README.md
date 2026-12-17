# How much hidden heat changes the answer?

**The local instability survives this equilibrium audit. Fourteen global minima do not survive the input uncertainty.** Even at fixed cold pole, a hidden bath carrying about one billionth of the visible energy can change the count. This is a conditional prediction of a sharp bifurcation in a separable circular model. A tiny explicit splitting could remove the degeneracy altogether.

[Protocol](plan.md) · [Pion extension](pion.md) · [Calculations](test.py) · [Results](test.log) · [Lean](Pressure.lean)

## Use the same pressure for energy and angular force

Independent derivation using the shared [EOS](../eos/eos.py), LAW-0258 K=1−(cos 7ϕ+cos 8ϕ)/2 and D=s d K with d=.005. All temperatures quoted below are Jordan-frame inputs, in GeV unless stated. For a sector at temperature t let

    P=P₀(t)−a(t)F(w),    F(w)=4[1−√(1−u sin²(w/2))]/u,
    F′(w)=sin w/√(1−u sin²(w/2)),    u=4z/(1+z)².

This is the [leading two-flavor shape](https://arxiv.org/pdf/1511.02867) obtained by maximizing mᵤ cos α + m_d cos(w−α) over α, with z=mᵤ/m_d and normalization F″(0)=1. Use z=.472 and u=0 as the cosine limit in separate runs. The high-temperature shape is a stress model. Use a=χ g(t), g=1/[1+(t/.155)⁸], for visible angle θ+D. Use b=χ g(t′) for hidden angle θ. This interpolation is inherited, without a lattice fit. [Lattice thermodynamics](https://arxiv.org/abs/1606.07494) constrains the real problem. Take χ^(1/4)=75.5 MeV centrally. Keep χ common to both sectors in every trial.

The entropy correction is −a′F, energy correction (a−ta′)F and trace correction (4a−ta′)F. Differentiate the Einstein free energy −A⁴P(T/A,w) at fixed Einstein temperature T, then evaluate at t=T/A. With ln A=ε sin θ and Y=ε times the sum of zero-angle traces, the gradients divided by A⁴ are

    ϕ    aF′(θ+D)D′
    θ    aF′(θ+D)+bF′(θ)+cos θ [Y+ε Σ (4aᵢ−tᵢaᵢ′)F(wᵢ)].

The sum uses both sectors. Counting their angular energy a second time in the bath would be erroneous. Holding each bath entropy density fixed at fixed volume gives the same first derivative by the Legendre transform. The curvature of energy at fixed entropy differs from the isothermal free energy curvature by Σ P_ϕT²/P_TT for independent baths with positive heat capacities, using Einstein pressures. This nonnegative correction can reverse an instability in general. Here P_ϕT=0 at ϕ=0 because D′=0. The same zero kills mixed θ,ϕ curvature. Thus thermal relaxation and eliminating a stable θ do not change this local sign at that orientation. This says nothing about delays, dissipative coefficients or gradients of the fluid.

## Global solution at leading trace order

Use the parent approximation W=aF(θ+D)+bF(θ)+Y sin θ. Put x=−θ in [−π,π]. At Y>0 a small positive x at D=0 beats zero, while x≤0 gives nonnegative cost. For s=+ choose D as close to x as allowed, giving D=min(x,d Kmax). The hidden cost bF(x)−Y sin x has a unique minimum x₀ in (0,π/2) given by

    L(x₀)=Y/b,    L(x)=tan x/√(1−u sin²(x/2)).

L increases strictly there. For x≤d Kmax the visible cost can vanish, and above d Kmax it increases. Consequently the minimizing D is min(x₀,d Kmax) even when the minimizing x shifts. For s=− the best D is zero up to x=π−.01 by monotonicity. Above that x, reflecting x to π−x and taking D=0 reduces both F terms while preserving sin x. This proves uniqueness of the preferred negative-sign orientation. At ϕ=0 solve the same equation with b replaced by a+b for x_c. Then

    v² m²_ϕ = −s d 56.5 a F′(x_c).

At 6 GeV and t′=0 the magnitude of m is 8.06214×10⁻¹⁷ GeV. At t′=.3 the same quantity becomes 9.72×10⁻¹⁶ GeV, and the instantaneous conformal charge drops to .734 of the cold value. Very warm copies can suppress it much further. This number is a local coupling, without a static force propagation calculation in the medium.

## The critical point missed by a coarse temperature grid

K(π)=1, K″(π)=7.5. As x₀/d crosses one, a pair of new global minima appears at the seam of the half-circle used for root counting. At the crossing itself π contributes one orientation with quartic cost after θ relaxation, because the reduced D stiffness is positive and D changes quadratically. In the regular interior the determinant of the angular Hessian is a D′² times the hidden cost curvature. Thus curvature of the new mode vanishes at the transition. The orientation at π is distinct from 0.

At t=6 and t′=0, x₀/d=.99495364 for cosine and .99495096 for the chiral shape. **Only a 0.5075% increase in Y or a decrease of 0.0955 MeV in χ^(1/4) creates the extra pair.** With a box of ±2×10⁻¹² around Y/(.0755 GeV)⁴=.004974809236, Arb at 160 and 256 bits places the critical scale between 75.404 and 75.405 MeV for 0≤u≤1. The box encloses numerical interpolation rounding only. Checks bracket seven disjoint sign changes of the degree-seven derivative of 1−(T₇+T₈)/2 in cos ϕ, with Tₙ Chebyshev polynomials. These exhaust the extrema. Comparing L(dK) at those boxes and both endpoints certifies 16 orientations at 75 and 75.10 MeV, 14 at 75.44, 75.5 and 76 MeV. The [NNLO plus QED estimate](https://arxiv.org/pdf/1812.01008) of 75.44±.34 MeV straddles this boundary. Resolving its central value from the switch requires roughly tenfold finer uncertainty even with Y fixed. This is a sensitivity comparison with a theoretical determination.

| Hidden temperature at crossing, MeV | Count immediately above | Hidden / visible energy |
|---:|---:|---:|
|80.077|16|6.09×10⁻⁹|
|119.716|12|3.76×10⁻⁸|
|142.520|8|9.16×10⁻⁸|
|151.184|4|1.26×10⁻⁷|
|154.773|2|1.43×10⁻⁷|

Numerical, central χ and fixed visible temperature. Each internal maximum loses two roots per half-circle. At the largest maximum, clipping preserves the two maximizing orientations. Energy ratios use the zero-angle EOS. The angular conformal correction at the first crossing follows from replacing L(d) by L(d)−ε[4+8(1−g)]F(d) in the hidden equation. It shifts the power-law switch by about −5.1×10⁻¹² GeV at fixed Jordan temperatures.

As a separate low-temperature check multiply the vacuum hidden derivative at d by 1−3t′²J₁/(2fπ²), using the [one-loop thermal pion pressure, Eqs. 55–57](https://arxiv.org/pdf/1511.02867). Here J₁ is the integral of q²/[E(exp E−1)] divided by 2π², E²=q²+(mπ/t′)²√(1−u sin²(d/2)), mπ=.135 and fπ=.09221. The first switch becomes **54.252 MeV** with energy ratio **1.015×10⁻⁹**. Cutoffs 50 and 100 agree at printed precision. This comparison holds the zero-angle background fixed and changes only the angle-dependent pion pressure. The temperature of the switch depends strongly on the thermal matching.

The eleven Lean identities and seven Z3 checks address algebraic steps and rival inequalities. Interval sign brackets certify conditional counts. The thermodynamic derivation is analytical. Bath values and switch temperatures are numerical. No network populations, reheating histories, posterior probabilities or metric emergence follow. Replay with `bash pressure/replay.sh` or add `--skip-lean`.
