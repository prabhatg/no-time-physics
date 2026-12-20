# Can retained records themselves be gravitating matter?

[After review #771](supplement.md) · [Numerical checks](mass.py) · [Output](mass.log) · [Separate metric completion](stress.md)

**Exploratory physical challenge.** I received the selection law, calibration cases and the supplementary gravity question. I had no primary gravity scores. I treat the count as an optional energy rule for a compressible material. This differs from simply varying a volume functional. Neither temperature, rest energy nor an identification of marked events with conserved carriers follows from thinning.

## One rule, three stress responses

Take a conserved number current $N^\mu=nu^\mu$ of neutral, massive carriers in the physical metric g. In an instantaneous isentropic approximation give the material action $-\int\sqrt{-g}\,\epsilon(n)$, varying the volume at fixed comoving particle numbers. Postulate a rest energy μ times mean retention per carrier. Each pilot has $K\sim{\rm Pois}(\lambda)$ with independent marks conditional on K. Fix m during a perturbation. Put
$$
 q=E\min(1,m/(1+K)),\qquad
 f=\lambda q=E\min(K,m),\qquad
 \epsilon=\mu n q .
$$
The identity follows by shifting the Poisson index. Differentiating the finite deficit sum gives
$$
 f'=\Pr(K<m),\quad f''=-\Pr(K=m-1),\quad
 R=\lambda f'/f,\quad
 D R=R(1-R+\lambda f''/f'),\qquad D=\lambda\partial_\lambda .
$$
The same R that measures intensity response in [the main design](protocol.md) enters stress **if** the pilot varies with local compression. Supply $\lambda=\lambda_0(n/n_0)^s$ and no other dependence. Varying $\epsilon V$ at fixed nV gives
$$
 P=n\epsilon_n-\epsilon,\quad
 w=P/\epsilon=s(R-1),\quad
 c_s^2=\frac{dP}{d\epsilon}=w+\frac{s^2 D R}{1+w} .
$$
The complete stress is $(\epsilon+P)u^\mu u^\nu+Pg^{\mu\nu}$. Total stress conservation in this ideal material requires that all internal work is included in ε. Real reset, energy supply and noise could invalidate that closure. Work done on an element in a quasistatic volume change is $-P\,dV$. A negative P requires an energy sink on compression.

* **s=1.** Sample the carriers in a fixed proper volume. Then $\epsilon+P=\epsilon R>0$, yet $c_s^2=\lambda f''/f'<0$ at **every** positive λ and finite m≥1. This instability is already present without gravity. More generally a stable barotrope with $\epsilon_n>0$ and $\epsilon(0)=0$ requires $\epsilon_{nn}\ge0$ and hence $n\epsilon_n\ge\epsilon$ by convexity. A strictly decreasing specific energy from a saturating selector cannot meet these conditions throughout the range.
* **s=−4/3.** A conserved comoving population dilutes as $a^{-3}$ while short, equal conformal diamonds at fixed physical sprinkling intensity give $\lambda\propto a^4$ in a homogeneous patch. Extending this background relation to local compression is an extra, testable closure. Here $w=4(1-R)/3$. The dominant energy condition requires $R\ge1/4$. At saturation $w,c_s^2\to4/3$, incompatible with a causal relativistic barotropic fluid. At finite intensity w and sound speed need separate tests.
* **s=0.** Freeze the labels into the carriers after the initial draw. Alternatively let the selector read an external pilot independent of compression and keep its distribution stationary. Mean rest energy is constant per particle, $w=c_s^2=0$. Independent, permanently marked dust can gravitate and cluster if G and μ are supplied, even when only a fraction of carrier records is observable. A live readout can also be a pure tag on a conserved mass. In that case choose the constant mass per particle to match the calibrated mean. This freedom in μ must be charged if it is fitted.

All three can share the entire initial pilot and tag distribution at fixed n. Even the live readout can continue unchanged when a separate conserved mass bears all inertia. Measuring only the selected record covariance cannot choose a stress law. For an active pilot an extra implication of $\lambda\,{\rm Var}(p(K))/q^2\ge(1-R)^2$ is $w^2\le s^2\lambda\,{\rm Var}(p(K))/q^2$. This follows from $\operatorname{Cov}(p(K),K)=q(R-1)$ and Cauchy. It is an upper bound on pressure given that particular material identification.

## Static field and boundary test

Assume the Einstein weak-field equation with independently supplied positive G, $c=1$, zero cosmological background and asymptotic flatness. In the time-independent linearized regime $\nabla^2\Phi=4\pi G(T_{00}+\sum_i T_{ii})$. For a uniform ball away from its support the active density is $\epsilon(1+3w)$ and $g_r=-(4\pi G/3)(\epsilon+3P)r$. This is a leading-order local diagnostic. A static isolated sample of negative compressibility is not dynamically sustainable.

At the calibration point λ=8 and m=4 the numerical reductions give

|s|w|Active density / ε|$c_s^2$|Energy density ratio on doubling n|
|---|---:|---:|---:|---:|
|1|−.91396|−1.74188|−5.40369|1.01507|
|−4/3|1.21861|4.65584|.90907|3.56871|
|0|0|1|0|2|

The first row has positive null energy and outward local gravitational acceleration. The second row already violates dominant energy even though its formal adiabatic speed remains subluminal at this point. At λ=12 with m=4 it gives $c_s^2=1.28062$. These are outputs of alternative equations of state, with no implied ability to prepare the unstable ones in equilibrium.

**An exterior detector can miss this distinction.** A spherical support of radius L carrying surface pressure $p_s=-PL/2$ supplies the leading-order balancing stress. Its integrated spatial trace $2p_s\,4\pi L^2$ exactly cancels the interior $3P(4\pi L^3/3)$. The exterior mass is the sum of the positive bulk and support energies at this order. A shell obeying dominant energy needs surface energy at least $|p_s|$, giving support mass at least $3|P|V/2$. It can dominate the budget. At matched total mass the exterior monopole alone cannot decide between rows. Probe internal acceleration and independently monitor the wall and the compression work. A negative pressure support may require reinforcement against buckling. This is a stress identity and gives no assurance of a realizable stable wall. Compare [Ehlers et al.](https://arxiv.org/abs/gr-qc/0510041).

## Clustering and an experimental discriminator

Linearized local energy and momentum conservation on scales short compared to background curvature give $\partial_t^2\delta\epsilon-c_s^2\nabla^2\delta\epsilon=0$ to principal order. The first row produces growth rate $2.325|k|$ in inverse proper length units near that calibration. This is a gradient instability, distinct from gravitational clustering. The second row has acoustic support there. At λ=4, m=4 it too has $c_s^2<0$. The dust control in a slowly evolving weak background instead gives the pressureless gravitational equation $\ddot\delta+2H_{\rm exp}\dot\delta-4\pi G\bar\epsilon\delta=0$ for subhorizon density contrast, with the usual growing matter-dominated mode proportional to a when that component dominates. These statements require a range of wavelengths long compared to pilot cells and relaxation time converted to length. They cannot be extrapolated through a microscopic cutoff. Additional response delays, anisotropic stress or other interacting species require new equations. For prior examples of this type of instability see [Bean, Flanagan and Trodden](https://arxiv.org/abs/0709.1128).

The two measured quantities to add are the shift in mean pilot occupancy under calibrated compression and the longitudinal response versus spatial wavenumber. The stored probabilities, phase clock and radar cannot determine these measurements. The action and tests here take background proper time, length, mass and G as inputs. This gives no dark abundance, derived gravitational coupling or exclusion of an equal-record metric.
