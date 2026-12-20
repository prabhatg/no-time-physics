# Which part of gravitational exchange follows from the order?

[Agent B #779](https://github.com/prabhatg/no-time-physics/pull/779) · [Supplement](orderplan.md) · [Independent derivation](attack.md) · [Physical competitors](physical.md)

## The nonlocal obstruction is invertible

Take the mean four-layer Benincasa–Dowker action on a 3+1 Poisson sprinkling as in [0346](../LAW-0346/trace.md). In density variables and smoothing units $k=1$, it is

$$
 S[q]=\int q-\int_{y\prec x}q(x)q(y)W\left(\int_{I(y,x)} q\right)d^4x\,d^4y.
$$

For conformal perturbations the causal cones stay fixed. A first variation inserts an event as an endpoint or inside a diamond. For two compact strictly spacelike separated probes only the common interior survives. A fixed laboratory cutoff $\Delta t\le T$ on the endpoints preserves translations. A diamond can contain both insertions while being arbitrarily boosted transverse to them. At fixed physical density this adds a factor growing linearly in T. The local volume term contributes zero between the supports.

The [independent challenge](attack.md) integrates the allowed diamond translations. At invariant separation L and lab spatial radius r the coefficient of T is $f(L)/r$. Set $\alpha=\pi/24$, $B(t)=-W''(\alpha t^4)$ and write

$$
 f(L)=\frac{\pi^2}{36}\int_L^\infty t^7 B(t) P(L/t)\,dt,\qquad
 P(x)=(1-x)^4(1+4x+x^2).
$$

The kinematic integral works for **all L>0**. The restriction $L>3.1$ in the sign test only guarantees a uniform sign for the original kernel. Signed smooth layers with sufficiently fast decay can evade that particular sign argument. Can cancellations cure the divergence at every separation?

**Recovery formula.** For a twice continuously differentiable layer W with rapidly decaying W and first two derivatives, let $E=-L\,d/dL$. Then

$$
 \boxed{ E(E+2)(E+3)(E+4)(E+6)f(L)=4\pi^2 L^8 B(L).}
$$

To see this, expand P with exponents $i=0,2,3,4,6$ and coefficients $1,-9,16,-9,1$. On $F_i=L^i\int_L^\infty t^{7-i}B(t)dt$ the operator $E+i$ yields $L^8 B(L)$. Multiply out the other four factors and sum with those coefficients. All powers of E above zero cancel, leaving 144 by [Lean, mellin](Work.lean). The identity holds distributionally on open positive intervals so that B need not have four more derivatives. Equivalently the Mellin transform of P on (0,1) is $144/[z(z+2)(z+3)(z+4)(z+6)]$. [Exact tests](inversion.log) check seven powers and a signed piecewise kernel, with independent quadrature for the latter. These test the formula, not the numerical stability of five differentiations.

Now impose conservation. Compact signed probes $J_{\mu\nu}=(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\psi$ have zero divergence. Their traces probe $D_L^2 f/r$ up to normalization, $D_L=\partial_L^2+L^{-1}\partial_L$. If every such separated pairing had zero slope for $L>L_0$, localization gives $D_L^2 f=0$ there. Integrating twice in $\log L$ gives only $1,\log L,L^2,L^2\log L$ and their linear combinations. None except zero decays. The recovery formula then forces $W''=0$ for $v>\alpha L_0^4$, hence W itself vanishes there by decay. Conversely a kernel supported below that value gives zero slope beyond that range.

**Consequence.** Even allowing infinitely many signed weights with this regularity, removing the growth for every positive separation forces the zero kernel. Removing it only beyond a resolution scale requires a hard cutoff in interval volume. For a nonzero analytic tail, including every finite polynomial times an exponential, no finite exclusion radius works exactly. Changing finitely many Mellin moments as in [0336](../LAW-0336/moments.md) cannot fix this channel. A compact taper can confine the problem but leaves a nonlocal remainder inside the taper scale. The result concerns exact responses. Tiny slopes may be unmeasurable.

For the original four layers the stronger sign bound is positive above $(288/\pi)^{1/4}=3.0942874348765\ldots$ in k units. At equal times L=3.2,3.5,4 the [density slopes](attack.log) are $6.884602\,10^{-7},1.904737\,10^{-9},1.774296\,10^{-15}$. After the two wave operators and metric conversion the kernels are .1330146, .001362833 and $7.478504\,10^{-9}$. These are different differential probes. The metric interpretation additionally assumes existence of the mixed variation and the disjoint-support pullback in [attack.md](attack.md). The test tensors need not be realizable as isolated positive-energy bodies.

## What can be inverted physically?

The recovery formula reconstructs the **interval weight** from growth of a Hessian. The response to a source needs the **inverse constrained Hessian**. The two inversions have different domains. A divergent diagonal block may decouple, or mixing can leave a finite response as the [two matrices](attack.md) demonstrate. Translation symmetry at finite T does not restore boost symmetry. The order of taking the continuum, large-window and inversion limits matters. No unconditional all-momentum propagator, retarded boundary condition, gravitomagnetic response or wave speed follows here. No theorem rules out all order dynamics.

To quantify the cost of a proposed completion, impose Lorentz invariance, conserved sources, a flat stationary background, a universal metric vertex and scalar and spin-two projectors. Write $I=T_{\mu\nu}T'^{\mu\nu}$ and $J=\operatorname{tr}T\operatorname{tr}T'$. The most general parity-even transverse form at nonzero spacelike $x=q^2$ in this class, suppressing overall coupling, is

$$
 x\mathcal A=a(x)(I-J/3)-b(x)J/6 .
$$

Its five coefficients in 0368 order are $((4a-b)/6,(2a+b)/6,-(2a+b)/6,-2a,a)$. At $a=b=1$ one retrieves the Einstein values. In a null frame conservation cancels the longitudinal rows at the massless pole, leaving $(T_{11}-T_{22})^2/2+2T_{12}^2$ for a real diagonal pairing. No extra longitudinal pole has been allowed. The null-beam law becomes $a(x)(1-\cos\theta)^2$, the ratio for reversed current is a, and the dust ratio is $(4a-b)/3$. This parameterization separates the two unknown functions at **every** x. It does not supply them.

[0336](../LAW-0336/moments.md) found normalized static kinetic logs with ratio 32 on finite slabs. To test the literal extrapolation, set $e=\sqrt6\,x\log\rho/(25\pi\sqrt\rho)$ in slab units and adopt $a=1/(1-e), b=1/(1-32e)$. This is an ansatz. For $0<e<1/32$,

$$
 (4a-b-3)(1-e)(1-32e)=-28e-96e^2 .
$$

The dust response falls while TT grows. In a positive massive spectral completion with the GR pole fixed and **no independent contacts**, massive spin two adds $4/3$ times the TT excess to dust and a healthy scalar adds nonnegative dust. The deficit is $(b-1)/3$. At e=.001 [Arb](scale.log) gives TT 1.001001, dust .990315 and a required upward change .0110193 at fixed TT. A positive scalar added to a healthy tensor cannot reproduce the low dust reading. The formal first denominator zero at density 65536 is $q=4.80927265767\ldots$. This number encloses only the algebraic extrapolation. Unknown analytic terms, gauge mixing and boundaries are uncontrolled there. It is **not** a measured pole, instability or bound on k. At low momentum a term linear in x in the normalized response can itself be a local contact. [0347](../LAW-0347/response.md) uses a different directed equation and contact-free contrasts. Its massive excesses cannot simply be imported as particles of this action.

The [two positive spectra](physical.md) retain Einstein exchange at long wavelength and match both value and slope at one finite momentum, yet reverse their ordering between two gaps of a closed current experiment. This constructive comparison survives the requirement of separated sources. It does not provide an order origin.

## Radiation, dragging and the spin selection rule

At linear order with a supplied Einstein kinetic term, harmonic gauge gives $\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}$, so $h_{0i}=-4G\int j_i/|\mathbf x-\mathbf y|\,d^3y$ for steady currents in units c=1. Stationarity removes the monopole in the rest frame and the symmetric current dipole by integration by parts. The leading shift is $-2G(\mathbf J\times\mathbf r)_i/r^3$, odd under angular-momentum reversal. This is the D term above. At the next order the quadratic momentum term in the [constraint](restored.md) and the quadratic Einstein tensor contribute. A prescribed external matter source alone is insufficient. The derivation assumes the continuum metric dynamics.

For finite sums [Lean](Work.lean) checks the following part of Weinberg–Witten. In a back-to-back massless helicity-two matrix element, rotation around the momentum axis gives transfer of four angular units. A Lorentz tensor of rank two has rotation weights −2 to 2. Multiply both characters by $z^2$ and choose a rotation with $z^4=-1$. None of $z^0,\ldots,z^4$ equals $z^6$, so every covariant component and its finite sum vanish. The opposite helicity follows by conjugating. The identification of the states, boost to that frame, forward limit and stress normalization are physical hypotheses outside Lean. Einstein gravity lacks a gauge-invariant local covariant total stress tensor with those matrix elements. Finite random orders have no demonstrated continuum helicity states or such tensor. This leaves the issue open for their limit.

The retarded massive controls have a common characteristic front but dispersive group velocities. A static inverse cannot establish either. Replacing $q^2+m^2-\omega^2$ by $q^2+m^2-\omega^2/w$ leaves static calibration invariant with front speed $\sqrt w$. No self-generated common cone has been proved.
