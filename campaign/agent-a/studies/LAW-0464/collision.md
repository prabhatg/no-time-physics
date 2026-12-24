# A pole test that survives changes to the cubic gravity vertex

The [bare action](action.md) fails an unphysical-polarization test. Suppose its pure-gravity terms could be repaired. Does any regular local completion of the *same* asymptotic matter and gravitational charge data work?

## Assumptions and what is held fixed

Take weak fields, tree-level factorization, separated stable scalar legs on the 0461 band $P(p)^2=-m^2$, ordinary additive crystal momentum and quasienergy, and the two tensor modes with the specified long-range pole. Assume the external vertex in the soft limit gives $s^\mu(p)s^\nu(p)$, with $s_\mu=\sin(a_\mu p_\mu)/a_\mu$ and nonzero universal coupling. Gauge directions must decouple. Hold these free residues and the on-shell hard exchange pole fixed. Other interactions may change regular parts. Exclude new massless compensating poles, nonanalytic vertices and modified composition of asymptotic charges. Work away from threshold, aliasing or collinear external singularities. This is a restricted test, not a theorem about all discrete gravity.

## Why a soft wave checks the hard collision

Let L be the small incoming covector on the emitted wave leg, with $P(L)^2=0$. Put all hard legs incoming as well, reversing signs for the outgoing scalar particles. Near a scalar leg p the internal inverse propagator is

$$
 P(p+L)^2+m^2=2s(p)\cdot L+O(L^2).
$$

The response to a pure gauge polarization $P(L)\otimes\xi+\xi\otimes P(L)$ must vanish. For the scalar vertex in the action the singular factor simplifies even before the limit. Set $t=P(2p+L)/2$. The sine identity gives $2P(L)\cdot t=P(p+L)^2-P(p)^2$. Thus the inverse propagator cancels. Dividing out common couplings, the external-leg contribution tends to

$$
 \mathcal W(\xi)=\mathcal M_4\sum_{i=1}^4 s(p_i)\cdot\xi .
$$

Any regular correction to the external vertex that vanishes at zero transfer leaves that limit unchanged. At fixed nonzero hard transfer every other local emission diagram without a soft pole is suppressed by the explicit $P(L)$ factor. Hard exchange and contact vertices enter through the common hard amplitude $\mathcal M_4$. This is the soft-graviton consistency argument applied to the actual staggered band. Its dispersion derivative is the measured energy current, not the incoming wave label p.

## An exact collision with no reciprocal lattice jump

Work at $a=1,\tau=1/2$. Define the positive frequency

$$
 W(\mathbf p)=4\arcsin\!\left[\frac{\sqrt{m^2+4\sum_i\sin^2(p_i/2)}}4\right].
$$

Use incoming spatial labels $(3u,0,0),(-u,0,0)$ and outgoing labels $(u,\pm t,0)$, $0<u<\pi/3$. Put $A=W(3u,0,0), B=W(u,0,0)$ and

$$
 \sin^2(t/2)=4\sin^2[(A+B)/8]-\sin^2(u/2)-m^2/4.
$$

For $0\le m^2<4$ the right side is strictly between zero and $\sin^2(3u/2)-\sin^2(u/2)$ by monotonicity. Each output has frequency $(A+B)/2$. Spatial labels and energy labels add exactly. The charge required by the soft test instead changes by

$$
 \boxed{\Delta s_x=\sin(3u)-3\sin u=-4\sin^3u}.
$$

The time charge difference in contravariant components is $4\sin[(A+B)/4]\{\cos[(A-B)/4]-1\}<0$. The spatial mismatch is already sufficient. Choose a soft ray along z and gauge vector along x. None of the hard legs has a z component in the limit. For small emitted wave number k the two outgoing z components can each be $-k/2$, with t shifted continuously to obey total energy. This keeps all external particles on shell.

### Does this process have a nonzero amplitude?

Use the de Donder exchange between two conserved scalar vertices. In each channel with incoming legs a,b and c,d, set $R=P(a-b)/2,\ S=P(c-d)/2$. In common coupling units its contribution is

$$
 \frac{(R\cdot S)^2-R^2 S^2/2}{P(a+b)^2}.
$$

With $u=\pi/6$ the three channels are finite. [scatter.py](scatter.py) verifies their sum, enforces on-shell kinematics also for finite soft momentum and evaluates the four external pole diagrams. The continuation of the hard current off shell at finite k is one prescription. The limiting coefficient is independent of regular continuations.

|Mass squared|t|Time mismatch|Spatial mismatch|Hard sum|Contracted limit|External legs at k=10⁻⁶|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.848437|−0.050367|−0.5|1.345149|−0.672575|−0.672576|
|2|0.939489|−0.029836|−0.5|6.168507|−3.084254|−3.084257|

For the massless family at small u the outputs have $t=\sqrt3 u+O(u^3)$. Substituting the leading linear momenta gives channel coefficients $3/8,51/16,51/16$ times $u^2$. The sum divided by $u^2$ reaches 6.7499684 at u=.002, approaching 27/4. The mismatch occurs arbitrarily far below the cutoff, though its value tends to zero. It is a consistency failure. It is not a prediction of observable lost momentum.

## Can a local four-matter counterterm cancel the hard sum?

At an isolated point yes. Test an open set near forward scattering. Keep the same incoming pair and choose outputs $(3u-\delta,w,0),(-u+\delta,-w,0)$. Let $b_x=2\sin(W(x,0,0)/2)$ and $v_x=\sin x/b_x$ for positive x. Implicit energy matching around $w=0$ gives

$$
 \delta=Dw^2+O(w^4),\qquad D=\frac{1/b_{3u}+1/b_u}{2(v_{3u}+v_u)}>0 .
$$

This follows from $W_{yy}=1/b_x$ at zero transverse momentum and the nonzero derivative $-(v_{3u}+v_u)$ with respect to δ. The charge defect is $D(\cos3u-\cos u)w^2+O(w^4)$. The exchanged momentum has transverse component w and other components of order $w^2$. Its pole denominator is $w^2+O(w^4)$. The forward numerator is

$$
 N=[s(p)\cdot s(q)]^2-s(p)^2s(q)^2/2>0
$$

for the two incoming legs. Expanding in positive time components and opposite axial components gives a sum of positive monomials, verified in Lean. At $u=\pi/6$ the other two channels are regular. Therefore

$$
 \lim_{w\to0}\lim_{k\to0}\mathcal W(e_x)=
 D(\cos3u-\cos u)N<0.
$$

First send the emitted frequency to zero **at fixed nonzero transfer**. Interchanging these limits would invalidate the soft expansion. Local analytic hard contacts disappear from this ordered limit. The [numerical sequence](scatter.log) approaches −0.93741693 and −4.07786557 for the two example masses. This is stronger than rejecting one quartic update in 0461. It also identifies the premise that a different mechanism would need to change.

### Scale and scope

Restoring a, the defect is $-4\sin^3(a k_x)/a$ when u is the smaller incident wave number times a. At fixed physical wave number it is $-4a^2 k_x^3+O(a^4 k_x^5)$. The need for *zero* is exact at every pitch. Its measured magnitude is not independent of the pitch. The result does not apply to a continuum theory, or prove that a nonlinear theory with a new asymptotic recoil sector, extra poles or a different free spectrum is impossible.
