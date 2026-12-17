# Can the pressure trace erase the curvature wave?

**Under the rapid-release assumptions it cannot.** For the original 5 meV pole the asymptotic yield exceeds 1.21×10¹⁰ times target for duration ≤.1/m and 1.77×10⁹ for ≤.75/m. This independent attack extends [LAW-0252](../../LAW-0252/exit.md) through the thermal trace including QCD. A slow pressure history can evade it.

[Design](plan.md) · [Extension](extension.md) · [Lean](Trace.lean) · [Pressure](pressure.log) · [Constants](check.log)

## Inputs and intervals

Use the parent Jordan equations with x=mt, h=H/m, N=ln(a/a_release), Y=R/(3m²), v=Y′, C=3M²m², M=2.435×10¹⁸ GeV, m=5 meV. Set u²=(1500 GeV)⁴/C and Y₀=4u². Start Y=Y₀,v=0. Allow arbitrary expanding release with |v′+3hv+Y|≤Y₀ lasting ≤d in x. Require final bath b=ρ/C between the 5 MeV knot and u². Then only this adiabatic bath and f(R) gravity remain. In particular

    (1+Y)h²+hv=b+Y²/4,    h′=Y/2−2h²,
    v′=F−Y−3hv,    db/dN=F−4b,

where F=(ρ−3P)/C. Below the 5 MeV knot set F=0 to define an asymptotic control. No later injection, particle loss from the wave or return of another component.

[pressure.py](pressure.py) uses [the inherited EOS](../eos/flow.py) central, ± and doubled central matching width. Take generated binary64 density knots, trace values and first derivatives as exact data defining the continuous Hermite interpolant. Their hashes are logged. This certifies the interpolant given numerical inputs, not the generation of the tables or physical EOS errors. In each cell of width w the cubic controls are f₀,f₀+w g₀/3,f₁−w g₁/3,f₁ given endpoint values f and slopes g. Bound derivatives by the derivative controls. Arb checks all 182468 cells per precision through the first knot above the energy ceiling. Thus −.002≤F/b≤.30 and −.01≤F_b≤.32. Sound speed squared is (1−F_b)/3. The controls also yield, by upper rectangles,

    J=∫ |F| db/b² <3,    δ=∫ √(u²/b) |F_b| db <.0001.

Use increasing limits from the lowest knot to u². Since −d ln b/dN≥3.7, exp(1.5N)≤√(u²/b). Thus total weighted variation ∫exp(1.5N)|F_N|dN≤δ. As F vanishes at the low endpoint, |F|≤δ exp(−1.5N) even for the sign-changing stress.

## Differential comparison

During release the norm of (Y,v) grows at rate ≤Y₀. Also Y≥Y₀(2 cos x−1). Indeed v cos x+(Y+Y₀)sin x has nonnegative derivative when v≤0 and is positive for v>0 while Y+Y₀>0. Hence (Y+Y₀)/cos x increases, closing the positivity argument for x≤.75.

After release put X=Y−F, r²=X²+v². Initially L=Y₀(2 cos d−1)−δ≤r≤U=Y₀(1+d)+δ. As r dr/dN=−3v²−XF_N, r≤U+δ<.08, using a regularized norm at zero. The constraint gives h<.19 and h≤1.05√b+1.4(r+|F|). Use the signed energy

    Z=r²+3hXv−X³/2−3FX²/4,
    Z_N+3Z=−6hXv−1.5X³−2.25FX²−F_N(2X+3hv−.75X²−1.5FX).

Lean checks this identity after multiplying by h. We have .67r²≤Z≤1.33r². For a=√Z and D=(3h+1.5r+2.25|F|)/1.34≤.55,

    |a_N+1.5a| ≤ D a +1.62 |F_N|.

This holds almost everywhere by continuity and local Lipschitz regularity. The upper inequality gives a≤(√1.33 U+1.62δ) exp(−.95N). Thus

    ∫r dN ≤ I=(√1.33 U+1.62δ)/(.95√.67),
    ∫D dN ≤ K=[3(1.05×2u/3.7+1.4I+1.4δ/1.5)+1.5I+2.25δ/1.5]/1.34.

Integrating the lower inequality yields a exp(1.5N)≥√.67 L exp(−K)−1.62δ=:B>0. The same inequalities give a finite limit since both weighted forcing and D are integrable. No radiation domination assumption is needed.

At the lowest knot b₅, integration of bath continuity gives 3N₅≤.75 ln(u²/b₅)+.75J/3.7. Hence Z₅/(4b₅)≥B²(b₅/u²)^.75 exp(−.75J/3.7)/(4b₅), exceeding 1411 and 207 respectively. This bound also applies to asymptotic cold energy redshifted back to that knot. Multiply by 3T₅/(4×.4374643 eV) to normalize by entropy and target. These are lower bounds for the specified continuation, not BBN yields.

## Rival and limits

On x=5s with 0≤s≤1 prescribe Y=Y₀(1−s)²(1+2s). Start h=u. Reconstruct F=v′+3hv+Y and b from the constraint. Lean verifies bath continuity. [check.py](check.py) bounds h from below by successive constant-Y Riccati solutions on 4000 cells using the falling right endpoint Y. The exact comparison flow for h′=2(p²−h²) is (h+p²t)/(1+ht) with t=tanh(2pΔx)/p and its continuous limit. Since h≤u the interval tests give b>0 and 0<F<min(Y₀,4b), so b decreases and the dominant energy condition holds. At x=5 switch to traceless radiation. Both Y and v already vanish exactly. This is a prescribed inverse solution with a pressure jump, not a causal microscopic model. It refutes duration-independent extrapolation. A constant large trace would also lie outside the variation bound.

Run bash replay.sh or bash replay.sh --skip-lean in the parent environment. Eight Lean lemmas, four Z3 exclusions and two witnesses support the analytical argument. Arb checks both precisions. A first Z3 linear comparison using weaker directional information and coefficient 1.1 failed. The checked version allows 1.4. Time and length units remain metric inputs. Equal record statistics allow a fundamental metric.
