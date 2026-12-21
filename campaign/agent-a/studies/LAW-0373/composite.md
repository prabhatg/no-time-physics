# A bound emitter has a normalized forward stress and an independent finite response

[Forecast](compositeplan.md) · [Code](composite.py) · [Scores](composite.log) · [Prior universal coupling](../LAW-0372/bridge.md)

I received the universal stress coupling and the question of binding and improvements in collinear emission. This is an independent check using synthetic spin-zero composites. Signature +−−− and c=ℏ=1. Use relativistically normalized, stable, equal-mass states, $P=(p+k)/2$, $q=p-k$, $t=q^2$. Lorentz covariance of the unperturbed matter, parity and conservation give
$$
 T^{\mu\nu}=2P^\mu P^\nu A(t)+\tfrac12(q^\mu q^\nu-\eta^{\mu\nu}t)D(t).
$$
Here T is the **total** stress matrix element. Translation normalization fixes A(0)=1. Nonconserved constituent pieces can have additional metric terms. Total stress has no independent forward pressure in the rest frame. In the preferred frame the scalar vertex is
$$
 B=2T^{00}-T^\mu{}_{\mu}
   =[4(P^0)^2-2M^2+t/2]A(t)+[(q^0)^2+t/2]D(t).
$$
It tends to $4E^2-2M^2$ at zero transfer for regular form factors. A leading external soft pole therefore sees the total mass including internal energy and binding. At rest dividing by $2M$ gives M. Between two levels, the **difference of their diagonal** static couplings is the rest gap, if the same metric action applies. An off-diagonal transition probability does not follow. A compensated internal excitation of an isolated larger apparatus can leave its own monopole unchanged.

## Two collinear limits

For elastic momenta with vanishing transverse components let $x=k^+/p^+$, using $p^+=p^0+p^3$. Then
$$
 t=-M^2(1-x)^2/x,\qquad
 \lim_{p^+\to\infty}\frac{B}{(p^0)^2}=(1+x)^2 A(t)+(1-x)^2 D(t).
$$
Even a large boost cannot change t. An elastic massive particle cannot emit a real massless quantum in isolation at nonzero energy. For a real quantum and final on-shell massive daughter, the parent virtuality is instead $p^2-M^2=[k_\perp^2+M^2(1-x)^2]/[x(1-x)]$ at relative transverse momentum $k_\perp$. A structureless external leg approximation requires this virtuality to be small relative to the scale at which the hard production amplitude and nearby excitations change. At fixed x near a low threshold it can easily fail. On-shell elastic form factors alone do not determine the virtual vertex. A bound radiation process needs its source, recoil, seagull terms and competing break-up channels.

A separate formal **massless** comparison assumes a regular t→0 limit. With $y=1+D(0)$ the squared weight is $[4x+y(1-x)^2]^2$. For the minimally coupled elementary scalar, y=0. The difference from the Dirac weight of LAW-0372, in Dirac-minus-scalar order, is
$$
 4(1-2y)x(1-x)^2-y^2(1-x)^4 .
$$
Consequently the scalar integral is $16/3+2y/3+y^2/5$. At $y=(-5\pm2\sqrt{10})/3$ it equals the Dirac integral 17/3, yet the scalar excesses over the lower half are .01096529 and .80153471. A measurement in a second bin would discriminate these polynomials. At y=1/2 only a negative quartic difference survives. An improvement is a different gravitational coupling once the stress is used as a vertex. These weights alone are neither inclusive rates nor claims about a massless limit of the oscillator below.

## Explicit stress model

Bind equal spinless masses m with relative Hamiltonian $p_r^2/m + m\omega^2 r^2/4 - V_0$. For the ground state $M=2m+3\omega/2-V_0$, and each relative coordinate has variance $L^2=1/(m\omega)$. Choose a Breit-frame model for $T^{\mu\nu}/(2E_B)$, $E_B^2=M^2+Q^2/4$, $t=-Q^2$, with zero energy flux. The relative momentum variance per component is $m\omega/4$. Use the Weyl-ordered kinetic momentum flux and a straight line for the interaction stress. Define
$$
 h=QL,\quad F=e^{-h^2/8},\quad I_j=\int_{-1/2}^{1/2}s^j e^{-h^2s^2/2}ds .
$$
Kinetic stress gives $\omega F\delta_{ij}/2$. The force along the bond gives
$-(m\omega^2/2)\langle r_i r_j\int ds\,e^{is\mathbf Q\cdot\mathbf r}\rangle
=-(\omega/2)(I_0\delta_{ij}-L^2Q_iQ_j I_2)$.
Integrating a derivative proves $I_0-h^2I_2=F$. The longitudinal part cancels exactly. Omitting the bond leaves integrated trace $3\omega/2$. Add the conserved point term with parameter d to each particle, giving combined stress
$(Q_i Q_j-\delta_{ij}Q^2)(I_2+dF)/(2m)$.
Spread the potential energy along the bond and put the kinetic energy at the endpoints. Include the matching improvement in the energy density. This specifies
$$
 \rho=(2m+3\omega/4)F+(3\omega/4-V_0)I_0-\omega h^2 I_2/4+dQ^2 F/(2m),
$$
$$
 D=2 E_B (I_2+dF)/m,\qquad A=(E_B\rho-Q^2D/4)/E_B^2 .
$$
The d dependence cancels from A at every t. At m=1, ω=.01 and $V_0=.05$, the total mass is 1.965. The choices d=−1,−1/2,0 give D(0)=−3.6025,−1.6375,+.3275 at identical A. Raising ω to .02 at fixed offset gives M=1.98. Dropping the net binding overstates these masses by .035 and .020. At x=.99, h=.19749 and .14071, respectively. At x=.5 both have h>9. The latter rows are formal high-momentum stress tests outside a controlled nonrelativistic constituent approximation. The first 24-node evaluation of $I_0$ at h=13.895 differed by $3.97\times10^{-10}$, missing the frozen tolerance. The 64-node rerun passed every comparison. Boosting the Breit tensor directly gives the same projected vertex as the invariant formula.

The nonrelativistic Gaussian supplies a concrete conserved elastic ansatz. The chosen spatial allocation of energy, improvements and continuation to arbitrary recoil are assumptions. No local relativistic binding or inelastic theory, physical nuclear coefficient, time scale or length emerges. Background boost, oscillator, metric and length standards remain supplied. A fundamental metric with the same observations survives.

[Hudson and Schweitzer](https://arxiv.org/abs/1712.05316) analyze elementary and composite scalar form factors. [Freese on hydrogen](https://arxiv.org/abs/2412.09664) and [the sign of stress moments](https://arxiv.org/abs/2609.33151) caution against inferring mechanical stability from D alone. [Deuteron exchange currents](https://arxiv.org/abs/2401.09318) illustrate the need to include interaction stress in nuclear matching. A measured nuclear forward mass cannot fix the finite response or its sign.
