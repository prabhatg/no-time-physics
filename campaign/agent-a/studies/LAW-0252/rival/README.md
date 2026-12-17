# Can neutral polarization bypass premature conductivity?

[Plan](plan.md) · [Extension](extension.md) · [Lean](Gate.lean) · [Arb and Z3](check.py) · [Log](check.log)

**Conditional counterexample.** In a flat standing mode a neutral scalar with constant friction can deliver over 99.29% of the initial reference energy to a sink on the approach to an electric peak. This changes the action. It requires no light minimally charged species during growth. It does require a prepared state, an unusually flat potential, and a dissipation law whose microscopic and thermal validity remain open. No claim that the roll prepares these data.

## Action and initial state

Use the [two charge-basis profiles](../../LAW-0251/kinetic/README.md) f₁=cos(kz) eₓ and f₂=−sin(kz) eᵧ with curls exchanging them times k. Retain the mixed axial drive. Replace the Maxwell term by −Z(χ)ΣFᵢ²/4, add a canonical real scalar with potential R v(y), and remove direct charged carriers. Set x=χ/Λ, Λ=10 TeV, y=x², Z=1+y, R=1.2π²106.75(170 GeV)⁴/30, r=.99999. For matched growth the summed electric minus magnetic invariant vanishes pointwise, so the scalar at zero stays stable for v′(0)=r. The same holds instantaneously in the equal-strength incoherent control of LAW-0251. Unequal local strengths can spoil the cancellation. The neutral scalar sees a sum of invariants where a charged particle sees only its own field.

Take electric fields √(2R) e fᵢ and magnetic fields √(2R) b fⱼ with j opposite i, d=Ze. The summed source is spatially uniform. In time τ=ht, h=√(2R)/Λ=26.53 GeV, ε=k/h, |u|=|φ̇/f|/h≤2ε. Choose k=√2 (1500 GeV)²/(2×.0025×2.435×10¹⁸ GeV), ε<10⁻¹¹. Add scalar damping g=.8 in the local material frame and a radiation reservoir Q in units R. This is a supplied passive closure. With p=dx/dτ the local equations are

    d′=(ε Z+u)b,    b′=−εe,
    x′=p,    p′+gp=x(e²−b²−dv/dy),    Q′=2gp²,
    (d²/Z+Z b²+p²+v+Q)′=2ube.

The axial term on the right is signed pump work. The roll must lose the same power. The result holds for any bounded u including zero, without a scheduled change of couplings. There is no scalar reset during the tested evolution.

## Price the gate

At frozen d²=1−B, b²=B the vector plus potential energy is (1−B)/Z+BZ+v. For v=r y its excess above one, multiplied by Z, is y[(r+2B−1)+(r+B)y]. Even at B=0 the maximum fraction available for dissipation is (1−√r)²≈2.5×10⁻¹¹. The onset condition alone is misleading. Use instead v=r y/(1+1000y). At y=200 the residual energy is .00598 for B=0 and .00618 for B=10⁻⁶. At B=.0001 and .055 no small-seed instability exists and residuals are .0261 and 11.06.

## Moving-field comparison proof

Start d,b positive, d²+b²=1, d²−b²=r, x=10⁻⁵, p=Q=0. Test up to τ=2.4×10⁷ or the first y=200. The initial energy differs from one by less than 10⁻⁹. Bootstrap 0<d<1.001 and 0<b≤√.000005. Then |Δd|≤203 ε τ √.000005 and b decreases by at most 1.001 ε τ. Both bounds close strictly. Also

    Z(d²−b²)′=2db[ε(Z−1)²+(u+2ε)Z] ≥ 0.

The scalar force divided by x is bounded below by

    r[(1+y)⁻²−(1+1000y)⁻²] − b² y(2+y)/(1+y)².

Below y=.001 the bracket has numerator 999y(2+1001y) and denominator ≤4.01, giving a total ≥490y. Above .001 the ratio (1+y)/(1+1000y)≤.501 gives a total ≥10⁻⁵ through y=200. Thus x increases. For each doubling from x=a, lower-bound the force by F=490a³ or 10⁻⁵a, according to the starting range. The first expression is valid across the single straddling interval since 490(.02048)³<10⁻⁵. Integrating p′+gp≥F with initial p≥0 gives doubling time ≤ga/F+1/g. Summing 21 intervals including a truncated last one costs at most 22,488,733.

Absolute pump work is below 3×10⁻⁶ and energy gives p≤1.01. From x=7 onward force ≤1.001²/343 and transit takes at least (√200−7)/1.01. Exponential damping yields final p<.00718. Subtracting p², 1.001²/201, 201×.000005, plateau .001 and worst signed pump work from the initial budget gives Q>.99295. This is first-transit transfer. For g=0 there is no heat.

## Why this remains a rival

The onset is within about .00224 radians of an ideal electric peak. Hubble dilution before that time, a broad spectrum, or an earlier instability can break the preparation. Exactly zero scalar data remain zero. Damping itself can erase the required seed. The final field exceeds 14Λ, so an expansion truncated at χ² is unjustified unless Z and v hold over the full excursion. Near zero the quartic in V is −1000 r R χ⁴/Λ⁴. The scalar curvature changes on the scale Λ/√1000. There is no symmetry here protecting a 10⁻⁵ threshold against loops or thermal corrections. The damping width is about 21 GeV and the bath receives order R. Its noise, reverse reactions, branching fractions, gradient stability and continuing ability to dissipate have no microscopic calculation. Reinstating ordinary light charges reopens the earlier Schwinger objection. No gravitational or relic solution follows. Duration and wavelength use input metric scales. The activation event alone can be recorded. A metric twin survives.

Run `bash replay.sh` or `bash replay.sh --skip-lean`. Eight Lean identities and implications, five Z3 exclusions and two controls, Arb comparisons at 128 and 192 bits. The differential comparison is analytical. Arithmetic bounds are conditional on the stated model.
