# Independent challenge · Can the causal ports supply horizon entropy?

**REFUTED for the original port vacuum.** [Agent B](https://github.com/prabhatg/no-time-physics/pull/380) asks whether the ports needed for causal propagation carry the area entropy. At fixed order each wire and all idle auxiliaries begin in oscillator vacuum. [LAW-0173](../../LAW-0173/vacuum.md) uses passive rotations. These act by a phase on that product. Across any partition into complete incoming or outgoing wire factors the von Neumann entropy is exactly zero. An input and its own future output are the same system at different stages. Counting them as two independent tensor factors would invent a purifier. Endpoint quadratures can define a mixed restricted algebra even when whole-wire entanglement vanishes. An auxiliary Choi reference, horizon gauge center, or a superposition of geometries changes the question.

## How many intervals cross the cut?

**VERIFIED expectation.** In flat 3+1 with unit Poisson density in discreteness units, let the transverse area A count the locations of bases. Let both endpoints precede the cut, $-T<t_0<t_1<0$, on opposite sides of $x=t$, $x_0>t_0$ and $x_1<t_1$. Separately test $-T<t_0<0<t_1<T$ with the same horizon. Spatial space is unbounded. No interval is truncated transversely. The pre-cut count measures completed crossings in a slab. The straddling count includes wires in flight whose endpoints are on opposite sides of the horizon. It does not say where a carrier is on the spatial slice.

**VERIFIED derivation.** Put $u=t_1-t_0$, $r=|\Delta\mathbf x|$ and $y=u^2-r^2$. The allowed range of $x_0$ has width $u-\Delta x$. Its angular average is u. The measure of available base times at lag u is $h(u)=(T-u)_+$ before the cut and $h(u)=\max(0,\min(u,2T-u))$ for the straddling test. An open interval contains n points with probability $K_n(y)=e^{-v}v^n/n!$ for $v=\pi y^2/24$. The Poisson pair formula and $r\,dr=-dy/2$ give

$$
{E C_n\over A}=2\pi\int_0^\infty K_n(y)\int_{\sqrt y}^\infty h(u)u\sqrt{u^2-y}\,du\,dy.
$$

**VERIFIED limit.** Divide by $T^4$ and rescale $u/T$. Dominated convergence uses the integrable envelope $K_n$ times a bounded compactly supported lag function. The scaled inner integrals tend to $1/12$ and $7/6$. The y integral is $\sqrt6\,\Gamma(n+1/2)/[\sqrt\pi\,n!]$. Consequently the pre-cut coefficients for n from zero through three are

$$
{E C_n\over A T^4}\longrightarrow {\pi\sqrt6\over6}(1,\tfrac12,\tfrac38,\tfrac5{16})_n.
$$

Straddling gives fourteen times these limits. Signed action weights $(1,-9,16,-8)$ cancel the leading vector. Positive constant entropies per independently entangled interval cannot. Correlations between intervals can invalidate additivity. In particular an area law would require a different rule, such as restricting which factors are populated.

**VERIFIED comparison.** The [Barton et al.](https://arxiv.org/abs/1909.08620) one-molecule requires just one future point of the base in the *entire* pre-cut cone, on the other side. Its mean per area tends to $\sqrt3/10$ by [LAW-0171](../../LAW-0171/links/README.md). The molecule is a selected subset of pre-cut $C_0$. Its status is generally unavailable at the base when the wire is launched. A retrospective selection of observation records cannot prepare only these wires locally.

**REFUTED finite-size forecast.** In [quadrature](check.log), the 1% asymptotic accuracy prediction at T=32 fails for pre-cut layers two and three at 1.207% and 1.446% errors. The other six tests pass. All pass at exploratory T=64. Integration refinement changes are below $10^{-8}$ in normalized units. The first assertion stopped at layer two, then all errors were printed with unchanged threshold. These are expected counts, not independent sample errors.

## A local phase derivative limits entropy

**CONDITIONAL observable.** Compare the output to an idle arm using independent, switchable gate angles. For the two rotated modes on one interval let $Q=1+\hat n_1+\hat n_2$, $F(\theta)=\mathrm{Tr}[\rho\,e^{-i\theta Q}]$. The vacuum slope $iF'(0)=1$ multiplies the infinitesimal curvature phase. The modulus gives interferometric visibility. This derivative is a proposed additional calibration. Agreement of the unit pulse alone does not imply the derivative. An independent controller and fixed phase reference are required.

**VERIFIED arbitrary-state bound.** At finite first moment, $iF'(0)=1+\langle\hat n_1+\hat n_2\rangle$. Equality to one makes both modes vacuum by positivity, decoupled from every reference. Even without access to separate angles, assume each layer's expected occupation per copy $u_n$ is a constant conditional on n, independent of the rest of the order and endpoint positions. The infinitesimal *mean* kernel then has coefficients $w_n(1+2u_n)$. Requiring all three Mellin cancellations from the [prior bulk test](../../LAW-0173/vacuum.md) fixes a unique cubic up to scale. Hence $u_0=u_1=u_2=u_3$. Its response is multiplied by $1+2u_0$. Matching unity again forces vacuum. This integrated argument assumes adjustable volume offset and fails for environment-dependent correlations with the geometry.

**VERIFIED tolerance.** If the slope is within 1% of unity, the active entropy is at most $2g(.005)=.0630081$ nats, where
$$g(n)=\ln(1+n)+n\ln(1+1/n),\qquad g(0)=0.$$
For each oscillator, positivity of relative entropy to the thermal distribution with the same mean gives the upper bound g. Subadditivity and concavity give the two-copy result, including correlated inputs. It is also a bound per pair on average for a common unsigned budget. This is an entropy capacity, with no implication for channel capacity in bits per use. See [Gaussian quantum information](https://arxiv.org/abs/1110.3234) and [thermal maximum entropy](https://doi.org/10.1088/1367-2630/aac11a).

**VERIFIED fresh auxiliary variant.** If the base sends an occupied mode a and the tip supplies a fresh vacuum b, the active relative occupation in $(a-b)/\sqrt2$ is half the input occupation. Both received modes together are a local unitary image of the input and vacuum. Their total entanglement with a retained reference is therefore bounded by $2g(.01)=.1122031$ nats across two copies. Even this larger bound for one selected crossing is far below 36.276. A separately prepared occupied symmetric mode can evade this bound because its state does not affect Q. That would require dropping the fresh auxiliary condition. It supplies uncalibrated entropy.

## Explicit purified thermal rival

**CONDITIONAL preparation.** For each copy keep a reference outside and send one oscillator of a pure pair with Schmidt probabilities $(1-e^{-z})e^{-zj}$. This can be prepared locally at the base. It uses extra energy and memory. Its transmitted mean is $n=(e^z-1)^{-1}$. The entropy across the reference split is $2g(n)$ per two-copy mark. With active mean $u=n$ for direct relative wires or $u=n/2$ for fresh auxiliaries, thermal attenuation by vacuum preserves geometric form by binomial thinning. Thus

$$
F(\theta)=\frac{e^{-i\theta}}{[1+u(1-e^{-i\theta})]^2},\qquad
|F(c)|=\frac1{1+2u(1+u)(1-\cos c)},\quad c=4/\sqrt6.
$$

| **VERIFIED for direct relative wires** | Mean per copy | Two-copy nats | Slope | Visibility at c |
|---|---:|---:|---:|---:|
| Vacuum | 0 | 0 | 1 | 1 |
| Prior screen z=.4104523756 | 1.97044 | 3.79497 | 4.94089 | .074439 |
| Fit 36.27599 nats, z≈3.60632×10⁻⁸ | 27,729,118 | 36.27599 | 55,458,238 | 6.1222×10⁻¹⁶ |

**CONDITIONAL energy.** The target assumes $\ell^2=8\pi G$ and one selected mark per molecule. For equal physical frequencies ω and $\hbar=1$, excitation energy per transmitted side is $2\omega n$, doubled including an equal-frequency purifier. If the modular step is actually $\omega/T_H$, the fitted per-side energy is nearly $2T_H$. This requires an extremely soft physical mode. At fixed frequency the energy instead grows with n. Neither a bath nor this frequency follows from the dimensionless rotation. For unchanged linear free propagation the Pauli–Jordan commutator stays fixed while a direct thermal quadrature's noise increases by $1+2n$. A joint noise and phase test distinguishes the preparations. Identifying the gap with heat also needs a physical Hamiltonian. The preparation and reference erase cost cannot be ignored.

## Why a common calibrated pulse is insufficient

**VERIFIED exploratory rivals.** [Exact checks](rival.log) exhibit two failures of finite-angle identification.

* With one active copy each on a $w=1$ and a $w=-9$ interval, take a uniform superposition of number pairs $(9j,j)$ for $0\le j<2^{53}$. Every common pulse retains the exact vacuum phase since the excitation generator cancels. Either side of this wire bipartition carries 36.737 nats. Perturb only the first pulse by π/9 and the normalized overlap vanishes by alternating signs. This requires suitable paired wires and correlated preparation, at a mean cost of $5(2^{53}-1)$ quanta. A global pairing rule with local preparation and the desired geometric cut is unestablished.
* For one active wire and a retained reference choose uniform Schmidt occupations $qj$ with the same j range, $q=18045697262920399264097$. Continued fractions give $|cq-2\pi p|<2.04\times10^{-22}$. The bound $\cos x\ge1-x^2/2$ implies vacuum-normalized real overlap above .99999999956 at each calibrated layer angle. The mean occupancy exceeds $8\times10^{37}$. This breaks the inference from approximate visibility to low entropy at fixed angles without an energy constraint. The modular spectrum on the support is flat. It does not establish the finite thermal jump law.

**UNRESOLVED.** A physical algebra on a spatial cut, correlated summation over causal histories, a selected topology and gauge center, and a mechanism generating the same Newton response at finite gate strength all remain open. Counting unused ports, selecting crossing wires after inspection or using an unrestricted purifier cannot by themselves derive that response.

**VERIFIED replay.** Run bash replay.sh here using the parent packages. [Original test](protocol.md) and [exploratory extension](rival.md) have separate hashes. [Script](check.py) checks the two refinements, Arb root enclosures and Z3 algebra. [Rival script](rival.py) checks the phase bounds and layer constraints. The continued fraction code initially repeated its initial zero coefficient and failed the angle assertion. Corrected the recurrence initialization and kept the criterion. Total 12 Z3 exclusions and two satisfiable controls. No external observation.
