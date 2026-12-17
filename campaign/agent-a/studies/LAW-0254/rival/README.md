# A rival kinetic action moves the instability

[Protocol](plan.md) · [Extension](extension.md) · [Scan](scan.log) · [Intervals](check.log) · [Algebra](Rival.lean)

**Matching the pivot and vacuum pole does not fix the half-energy instability.** A local action can eliminate that scalar band. It retains a nearby gauge instability, excites a scalar band higher up the well, and barely changes the first-pulse contrast relative to homogeneous loss.

## The competing action

Keep the [parent potential and gauge vertex](../../LAW-0253/dynamics.md). In the Jordan action replace −(∂φ)²/2 by −f(y)²(∂φ)²/2, where y=φ/v₀. Take

    u=clip(10(y−.5),0,1),   s=u³(10−15u+6u²),   f=1−s+s y³.

This is a deliberately designed C² kinetic metric, positive everywhere, with two chosen join positions and a supplied shape. The near-pivot Lagrangian is unchanged and f(1)=1 preserves the pole and axial slope at the minimum. The late number of e-folds and transfer can change, so a joint CMB fit has not been established. This replacement changes the potential and axial coupling as functions of canonical field distance.

Put dX=f dy, X(1)=0, z=mI t_J, p=dX/dz. At y≥.6, X=(y⁴−1)/4 exactly. For 0<e=16p²+(1−y⁴)²≤.75759616 in the positive well the entire orbit is harmonic, with X''=−X. The scalar perturbation obeys D''+(1+κ²)D=0 for any κ. The vacuum helicities obey U''+[κ²±κ√e cos(z)/4]U=0 from the positive crossing y=1.

At e=.5 and κ=.4, [Arb](check.py) encloses the scalar trace at 1.77027 and both gauge traces near −1.68212. At κ=.5 both gauge traces near −2.07704 give growth >.044 mI. This is a vacuum test with supplied time and physical momentum. For the gauge columns the first-order coefficient has norm ≤1 so each column has norm <600 over 2π. Taylor order 23 with interval remainder uses this bound as the value and derivative enclosure and ±1/j! for every local cosine coefficient. The derivative remainder uses the coefficient of order 25 times 25. Repeat with 64 and 128 steps at 128 and 192 bits. Unit determinant follows by constant Wronskian.

## A pressure criterion for long waves

Write y⁴=1−√e cos θ and p=√e sin θ/4. Then dz=W dθ with W=f/y³. Integrate over a full period beginning at θ=π/2. Define P=∫W dθ and J=∫W sin²θ dθ. The average pressure in plateau units is e(2J/P−1). Direct differentiation of the action ∮p dX=eJ/16 at fixed potential gives P/32 since p vanishes at each turning point. Thus (eJ)'=P/2 where the prime here means d/de.

Let F have columns (a,a') and (b,b') for the zero-momentum canonical perturbation, initialized to identity, with derivatives in z. The time shift gives a=p/p₀=sin θ. Differentiating the orbit at fixed z with respect to p₀=√e/4 gives

    b=−W cos θ−2e sin θ ∫ W_e dθ,

with the partial integral starting at π/2. At the return F(P) has diagonal 1, lower left 0 and upper right −D₀=−2eP_e. Adding κ² to the restoring coefficient evolves the interaction-picture matrix by left multiplication by κ² times

    B = [[ab, b²], [−a², −ab]].

This follows by conjugating the lower-left perturbation by F, whose determinant is one. Expanding in κ² and multiplying by F(P) gives the exact derivative of the trace Δ at zero,

    ∂Δ/∂κ² = D₀ J = −P² d⟨pressure⟩/de.

Here W_e=[3(1−s)+y(1−y³)s_y] cos θ/(8√e y⁷). It vanishes above the join and is positive below .6 on a set of nonzero phase measure whenever .75759616<e<1. Thus every such orbit has an unstable interval at sufficiently small positive κ. More generally, any differentiable family of single-well periodic orbits attached to this separatrix with f=1 near zero and finite period inside the well has P unbounded as e approaches 1. For 1−e=δ, the path from 2δ^(1/4) to 3δ^(1/4) alone takes at least a constant times δ^(−1/4), since p≤√2 y²/4 there. The mean value theorem forces P_e>0 somewhere arbitrarily close to that edge. Eliminating every scalar band by changing only the interior metric therefore fails in this class. This does not prove passage through a periodic regime.

## A finite interval certificate

For e∈[.8999,.9001], [Arb rectangle sums](check.py) using 4096 and 8192 cells give P<11, 45<P_e<55, J>3. We have W<10 and |b|≤10+D₀<110 because W_e≥0. Rescale the columns by √110 and its reciprocal, a constant similarity in the transfer matrix. The transformed B has Euclidean norm ≤110a²+b²/110≤220. The transformed F(P) has norm ≤1+D₀/110≤2. For κ∈[.0001,.0002], x=κ²×220×11 bounds the interaction integral. Ordered integrals of degree j have norm ≤x^j/j!. The trace error after first order is bounded by 2x² exp(x), including the two-dimensional trace and endpoint factor. Throughout the rectangle Δ>2.000002 and acosh(Δ/2)/P>.00012. These are conditional rigorous bounds on the linear periodic system. The calculus and norm comparisons are analytical. Lean checks algebraic steps only.

## First pulse and other failures

In a [post-scan check](impulse.md), use the parent's translation impulse coefficient with p now canonical. At e=1 take p=y²√(2−y⁴)/4 and integrate out and back. I=2∫fp dy controls both the first phase-gradient impulse and expansion damping. A local width proportional to the squared canonical axial derivative uses J_loss=2∫p y⁶/f dy. The leading loss is L=32(3H I+γ J_loss) with H and γ in mI units as in the parent. Substitute y=2^(1/4) sin t to regularize endpoint quadrature. Arb gives I≈.232 versus .285 originally, L≈3.66×10⁻¹² versus 3.89×10⁻¹². The relative change in I/L is a factor .86±.006 using 16384 cells. The candidate fails to suppress this first-pulse diagnostic by tenfold. This calculation grants the derivative-width approximation and the long-wave impulse law. It omits nonlinear feedback.

[scan.py](scan.py) samples the full frozen scalar and gauge matrices across the interpolation by DOP853. At e=.8, κ=.4 the rival scalar growth exponent is .35708 mI. The step caps .08 and .04 change traces by <4×10⁻¹⁰ at printed precision. The finer sample has maximum determinant residual <5×10⁻¹⁰ and zero-mode shear error <5×10⁻⁸. Tiny apparent near-boundary growth can be numerical. No lattice, dissipation or expanding-universe instability spectrum follows from this scan. Counts of periods still require the metric oscillator and lengths are set by physical κ. Identical-record fundamental metrics remain allowed.

Run bash replay.sh or bash replay.sh --skip-lean in the enclosing environment. Twelve Lean identities, five Z3 exclusions and three witnesses check only their stated constraints. The final pressure witness in Z3 tests unconstrained kinetic fractions, not the existence of a particular physical orbit.
