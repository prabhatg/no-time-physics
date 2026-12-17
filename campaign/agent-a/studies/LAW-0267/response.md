# Can spectral positivity force a cold mass error?

**No, given subtraction freedom.** Here is an explicit passive bath that removes over 99.3% of the normalized energy by 0.3/m after switch-on. Its static radial self-energy vanishes. The construction buys an independent contact term, a bath at rest in the homogeneous frame and a spectral function. It does not derive the bath from a Lorentz-invariant particle theory or identify its output with a visible plasma.

[Question frozen after B #573](bath.md) · [Arb bounds and numerical integration](drude.py) · [Output](drude.log)

## Positive weight with zero static spring

At each spatial point use oscillators with Hamiltonian density

    ∫ dν [pν² + ν²(qν−cν g(r)/ν²)²]/2,
    cν²/ν²=(2Γ/π)Λ²/(ν²+Λ²),     g(r)=max(r−.99f,0).

The bath starts at the equilibrium displacement with no incoming excitation. The static minimum and the fixed-background oscillator frequencies are independent of r, including the zero-point difference. Completing the square pays a contact term ΓΛg²/2. The unshifted susceptibility alone would soften the radial curvature by ΓΛ. Use the cosine transform of the Lorentzian, or close the contour at iΛ. The retarded friction kernel is ΓΛ exp(−Λt) for t≥0, with positive real impedance ΓΛ²/(Λ²+ω²). Its zero-frequency **spring** correction vanishes because friction multiplies velocity. A sharp switch is an independent idealization. Its derivative can be smoothed at the expense of another profile check.

Take Γ=10m and Λ=100m, with m=9059.32 GeV. Λ is a roll-off scale, not a hard cutoff. The shift square costs 8.21×10¹⁰ GeV² in curvature, one thousand times the radial stiffness. An uncorrelated error in the subtraction must be controlled accordingly. In the Einstein sector with radial coupling only, the static W′(1), gauge crossing, initial strong scale and vector-current matching of the lighter spectrum are unchanged. This gives μ=1.34068×10¹⁶ GeV, gap −.139524, lifetime proxy 3.066×10³⁵ yr, and static range 52.9204 μm. The dynamical radial resonance is heavily broadened. At the light frequency the size of the radial inverse-response correction relative to m² is bounded by 10ω/m≈4.12×10⁻¹⁵. A force contour from a static response is distinct from a claim about a sharp heavy pole. The bath is spatially local with a preferred frame. A covariant UV completion and its gravitational stress are additional requirements.

## Work, memory and outgoing energy

During the short active excursion let s=mt, u=r/f, v=u′, y the exponential memory of v and B escaped energy in units of G⁴. In the leading flat problem the exact reduced equations are

    u′=v,    v′=F(u)−10y,    y′=100(v−y),    B′=320 y²,
    F(u)=u³(1−u⁴)/4,
    16v²+(1−u⁴)²+1.6y²+B=1.

These follow by eliminating the oscillator coordinates. The identity follows by differentiation. The 1.6y² term can return its energy. Only B is assigned to the outgoing reservoir, subject to retarded boundary conditions with no recurrences. This separation counts work instead of instantaneous changes of basis. At switch-on use u=.99, v₀=√(1−(1−u⁴)²)/4 and y=B=0. This is the separatrix approximation. No initial temperature or excited seed is required for its classical response.

The roots a,b=(100∓√6000)/2 of the positive decay rates give the impulse responses for v and y,

    K=(b exp(−as)−a exp(−bs))/(b−a),
    L=100(exp(−as)−exp(−bs))/(b−a).

Each is positive with integral .1. On .99≤u≤1.02, |F|<.025. Hence |v−K v₀| and |y−L v₀| are bounded by .0025 by convolution. Through s=.3, K decreases, v remains positive and u≤.99+.1v₀+.00075<1.02. This proves the assumed interval by continuation. The bound also allows the tiny drag 3H/m at H≤H₀ over this short interval. [Arb](drude.log) gives u(.3)∈(1.01336,1.01574) and remaining energy below .006835. Even reserving 10⁻⁸ for expansion work, B>.99316. This is a bound in the specified response model. The leading potential and zero incoming bath are inputs.

**Surface matters.** The first u=1 occurs between s=.04 and .08, with over .2 of G⁴ still kinetic. Numerically only .49030 has escaped at this instant. By .3 the result is .99542, with ΔN≤1.91×10⁻¹¹. A strict first-arrival target fails here. The slow cosmological clock does not resolve the subsequent fraction of a period. Halving the rate to 5m gives .9412 by the same deadline. A large rate is a paid assumption.

For a flat continuation set x=u−1, c=10/b, w=v−cy. Then w′=−aw+F and y′=100(w−(1−c)y). At .3, w,y,x are positive. The energy bound excludes u≥1.025. On x≥0 the force obeys −Jx≤F≤0 with J given in the code. At the two boundaries of w≥−.16x and y≥−.20x the outward violations have strictly opposing signs, by the two margins in the log. So x′≥−(.16+.20c)x and the switch stays active. The energy derivative is −320y². The only invariant limiting motion with y=0 near this minimum is v=0,u=1. This idealized channel bypasses the repeated near-half-energy returns underlying the [instability](instability.md).

## What if the output were radiation?

A separate closure thermalizes B immediately as radiation. If the remaining fraction x≤.00684 subsequently redshifts between dust and radiation, at final density 10⁻⁸G⁴ the scale factor relative to pure radiation satisfies 1≤t and t⁴≤1−x+100xt. [Z3](tests.log) excludes t≥1.17. Thus the extra expansion lies between 0 and .1571, meeting the inherited tolerance without tuning a prompt fraction. The enclosure assumes these redshifts. It does not follow from the oscillator Hamiltonian. In a phase-blind separate-universe history on uniform-density slices the supplied tilt remains .965265 and power 2.10255×10⁻⁹ to the accuracy of neglecting the first-surface density perturbation. A nonuniform switch, entropy modes or gravity of the bath could change both.

For visible equilibrium at fixed g=106.75, T=(30ρ/(π²g))^(1/4) gives at most 639,117 GeV at onset and 6,391 GeV at the final density. For g=187.25 the corresponding numbers are 555,351 and 5,554 GeV. These are conversion scales. No actual visible reheating temperature has been derived. The [entropy and angle test](angle/README.md) is a serious additional hurdle. If the outgoing oscillator energy instead remains in internal nonrelativistic states the radiation conclusion fails.

This supplies a counterexample to a bound based only on a positive spectral density, even with a finite integrated static weight. Forbidding contact terms, requiring a particular high-frequency sum rule or imposing a specified local particle content would change the problem. Nothing here protects the pre-existing radiative strong-CP sensitivity or the absolute vacuum energy.
