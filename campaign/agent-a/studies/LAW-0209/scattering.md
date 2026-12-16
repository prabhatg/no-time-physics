# From scattering to a complex pole without a binding fit

[Plan](plan.md) · [Real and complex certificates](boundary.log) · [Third-reading extension](third-plan.md) · [Radius checks](third.log) · [Stress](stress/README.md)

**Decision.** Two exact scattering readings constrain binding in a self-adjoint effective model. They can force a pass or miss for a whole class of positive internal spectra. At a third calibration they can leave the 1% gate ambiguous even after adding another exact reading. The data here are synthetic. The charge and stress cuts in [the static test](cutoff.md) do not fix these scattering data.

## Boundary action and current conservation

Measure energy z relative to the free pair in B₀=mα²/4 and length x in 2/(mα). Use the exterior S-wave radial Hamiltonian −∂²−2/x on x≥R. Add internal neutral levels h_j of energies t_j≥9 and a loss lead v on y≥0 with Hamiltonian −∂²−16. The single-excitation action is the usual i times the inner product with the time derivative minus the form

    ∫_R^∞(|u′|²−2|u|²/x)dx + (b₀−2 log R)|u(R)|²
    + Σ[t_j|h_j|²+2g_j Re(h_j* u(R))]
    + ∫₀^∞(|v′|²−16|v|²)dy,     v(0)=√(c/4) u(R).

Use the neutral pair amplitude with a straight gauge transporter between charges. The relative Coulomb Hamiltonian is its static reduction. The boundary and lead transform as neutral objects. The path and omitted dynamical photon couplings are assumptions. Integrating by parts gives u′(R)+√(c/4)v′(0)=(b₀−2 log R)u(R)+Σg_j h_j. The shared boundary cancels outgoing flux against the exterior and the stored levels. For outgoing v∝exp(i√(16+z)y), elimination yields

    u′(R)/u(R)+2 log R=F(z)=b₀+Σg_j²/(z−t_j)−ic√(1+z/16).

At c=0 discard the decoupled lead when referring to a ground state. For c>0 we specify a resonance embedded in an open continuum. The lead is a unitary loss model. Its coupling does not predict the QED annihilation amplitude.

## Analytic transfer

Write k=√(−z) with positive real part below zero, and k=−i√z on the upper lip. The decaying or outgoing solution normalized at zero is Γ(a) exp(−kx) (2kx) U(a,2,2kx) with a=1−1/k. From the [Kummer expansion, DLMF 13.2.9](https://dlmf.nist.gov/13.2#E9), its regularized derivative at zero is

    m(z)=−k−2[log(2k)+ψ(1−1/k)+2γ],
    m′(z)=1/(2k)+1/k²+ψ′(1−1/k)/k³.

The elastic S relative to the regular Coulomb solution is (conj m−F)/(m−F). Its modulus is one for c=0 and at most one for c≥0, since Im m>0 on shell. At any specified c, fixing the two real parts F(1)=b, F(4)=b−30, with the known loss term understood, fixes the same two complex scatterings. Set w_j=g_j²/[10(t_j−1)(t_j−4)]. They are nonnegative and sum to one. This gives

    F(z)=b+10Σw_j(t_j−4)(z−1)/(z−t_j)−ic√(1+z/16).

At c=0 the real pole equation at z=−s, s>1 is

    m(−s)=b+10(1+s) E_w[(t−4)/(t+s)].

The left decreases from infinity to minus infinity while the right increases. This is the unique state below −1, since the decaying solution has no zero there and the internal poles lie above. At finite R the regular exterior Dirichlet ground energy is ≥−1 by domain restriction. The Wronskian gives a positive derivative of its exterior logarithmic derivative with respect to z below −1, again excluding any deeper root.

At s=1.01 the left side is 399.4255807975. The ratio under the mean ranges from 5/(9+s) to 1 as a supremum. Therefore b=500 forces a pass and 300 a miss. At b=385, the range on the right is [395.03996,405.1). The infinite-level row represents a limiting linear term.

| Level t | Binding/B₀ | Decision | Closed-level fraction |
|---:|---:|---|---:|
| 9 | 1.0101108352 | Miss | .00010200 |
| 16 | 1.0100061445 | Miss | .00015568 |
| 64 | 1.0098979483 | Pass | .00021899 |
| 10000 | 1.0098604138 | Pass | .00024282 |

These cases fall deliberately near the decision boundary. The small differences demand much better than 1% instrumental precision if a measured binding is used to discriminate them.

## A third reading and a physical finite-radius calibration

At E=2 the real part fixes the mean of y=(t−4)/(t−2). At the target the ratio is 2y/[2+(s+2)(1−y)], strictly convex in y. Jensen gives the sharp lower value at the mean. The chord through 5/7 and 1 gives the supremum. Thus mean y below .83884133 forces a miss and above .86428244 a pass. Inside the interval both decisions occur. At y=6/7 one level at 16 gives 1.0100061445. A mixture with weights 24/55 at 9 and 31/55 at 64 gives **1.0099897255** and the same S at 1, 2 and 4. The bound data alone do not select a unique microscopic interaction.

Keeping the same bare boundary parameters at R=10⁻⁴ changes the t=9 result to 1.00967073, flipping the decision. That operation changes the physical scattering calibration. To keep it, propagate each real scattering solution to R. For v the incoming solution normalized at zero, use Re v + [(F−Re m)/Im m] Im v with m on that same incoming branch. Refit b and the slope at 1 and 4 by the resulting regularized log derivatives. At R=10⁻⁴ the t=9 result is then 1.01010985. At 10⁻⁸ the t=9,16,64 shifts are all below 2.21×10⁻¹⁰. [Independent inward integration](third.py) from x=36 confirms the fixed-parameter roots at 10⁻⁸ numerically within 10⁻¹⁰. This comparison does not prove convergence of a relativistic contact theory.

## Residue, loss and gravity

Write D=m−F, r=1/D′(z*). At the real pole the normalized exterior norm fraction is r m′, the internal fraction −r F′, by the same Wronskian and level amplitudes. The continuation onto the outgoing lead sheet gives z* with negative imaginary part. At t=9,b=385,c=1 the [certified result](boundary.py) is −1.01011077470−.00002473257210 i, with width/binding .00004897002. All frozen c=.01 and 1 cases pass the 1% width criterion in this reduction. The code centers a complex disk by Newton iteration, then bounds |1−D′(box)/D′(center)| and the residual displacement. The resulting strict contraction certifies a unique pole in that disk. Other sheets are not excluded.

For uniform lapse N, use the full inverse B₀ D((ω/N−2m)/B₀), with proper energies of all boundary modes and the lead transformed together. At N=1 the normalized negative lapse variation is r ω D′=ω=2m+B₀ z*. Thus the real part of the pole includes the binding deficit and the imaginary part redshifts too. Omitting the internal derivative changes the real closed-state mass response by the fractions above. Minimal coupling to the lapse is imposed. [Independent matched cores](stress/README.md) show the finite-wave ambiguity that survives this identity. The elastic, radiation and metric modules are compatible tests of possible actions. They have yet to be derived from one interacting relativistic regulator.
