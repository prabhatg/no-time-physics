# The exchange principle and its sharp limits

## Which conserved quantity is measurable?

Let a reversible transfer take local energy q from station i and deliver $R_{ij}q$ to j. Include source recoil, the energy stored in the coupler, the work of switching it, and any escaped radiation separately. Use positive linear ratios independent of q in the test band. Assume reciprocal edges with $R_{ji}=1/R_{ij}$. A common energy account assigns positive weights N, so

$$N_i q=N_j R_{ij}q,\qquad r_{ij}=\log R_{ij}=n_i-n_j,\qquad n_i=\log N_i.$$

Every closed route must have zero sum of r. Conversely choose a root with $n_0=0$. Define $n_j$ as minus the sum from the root to j. Concatenating one route with the reverse of another proves route independence exactly when all closed sums vanish. Connectedness gives uniqueness up to one constant. This argument works over real logs. [Lean](Transfer.lean) proves it for arbitrary connected reversible graphs with integer additive labels. The assumptions exclude a driven cycle, a time-dependent weight during flight, irreversible losses or an unobserved source. With dissipation, a gain or loss can reflect missing energy rather than failure of the geometry.

For example, a triangle with weights 1, 1.1 and 1.05 can deliver apparent ratios $10/11,22/21,2121/2000$. Their product is 1.01. The final edge uses an extra 0.0105 weighted units per unit **entering that edge**, or 0.01 per unit launched at the root. Without such a supply, at least one log error is $\log(1.01)/3=0.003317$ or larger. Splitting the log mismatch equally attains this bound. The product test constrains a common scalar weight. It cannot reconstruct a full spacetime metric.

## Transfer to rates

Write $H_N=\sum_i N_i h_i$ for the independently assigned energies of cells and interactions. A proposed angular generator G obeying all-state conservation satisfies $[G,H_N]=0$. For the tested [operator classes](quantum.md), the remaining directions are a scalar identity, $H_N$ and specific charges. When those charges vanish on the states or commute with the records, the observable dynamics reduce to $G=sH_N+bI$. At an isolated station a local energy difference $\Delta E_i$ gives angular frequency $sN_i\Delta E_i$. Choosing positive orientation and calibrating the near clock fixes $s=1/\hbar$, or $1/h=s/(2\pi)$ in cycles. Neither the numerical scale nor positive orientation follows from conservation.

A useful dimensionless discriminator is
$$\mathcal C_{ij}=\frac{\omega_j/\Delta E_j}{\omega_i/\Delta E_i}\,R_{ij}-1.$$
It is zero for a common weight and 0.1 for the clocks-only rival between the endpoints. If $\omega_i/\Delta E_i=N_i s_i$, any positive local rescaling $N_i\mapsto N_i f_i,\ s_i\mapsto s_i/f_i$ preserves the phase record. Independently measured mechanical transfer can resolve $s_j/s_i$ **only** if there is a justified reason its weights depend on N alone. If the same total factor multiplies every term in the Hamiltonian, including probes and drives, identical updates imply identical histories. Calling that factor a varying action scale or a lapse cannot by itself be tested. No absolute variation of a dimensionful constant is claimed.

## Gravity, independent length and recoil

Use $c=G_N=1$, signature −+++, proper path coordinate $0\le x\le1$ fixed by an independent ideal radial rod. Normalize the central clock to one. The flat accelerated laboratory has $ds^2=-N^2dt^2+dx^2+dy^2+dz^2$ and $N=1+0.1x$. The common rate rival uses the same canonical $H=N(x)\sqrt{p^2+m^2}$ for matter, light, forces and clocks. Along this static line its predictions coincide by construction. The unweighted-work rival uses the clock gradient with free rays and mechanical energy in flat inertial coordinates. A zero gradient provides the null.

For the star let $s_*=\sqrt{1-2M/R}=11/13$, $\alpha=\arccos s_*$. The interior metric has areal radius $r=\sin(\alpha x)/\alpha$ with $R=r(1)$. Uniform density $\rho=3M/(4\pi R^3)$ and isotropic pressure with $p(R)=0$ give
$$N(x)=\frac{3s_*-\cos(\alpha x)}{3s_*-1},\quad
p(x)=\rho\,\frac{\cos(\alpha x)-s_*}{3s_*-\cos(\alpha x)}.$$
The mass parameter is 0.134652 and surface areal radius 0.948172. This is an ideal incompressible solution. It does not model causal acoustic response. [Independent integration](laboratory.py) uses $m'=4\pi r^2\rho$, $(\log N)'=(m+4\pi r^3p)/(r(r-2m))$, $p'=-(\rho+p)(\log N)'$ and radial proper length, with regular central data. It agrees with the analytic metric and quadrature within $2.5\times10^{-15}$ on the sampled [radial profile](star.csv). The two gravitational models have matched endpoint calibration. This is no independent validation of that ratio.

For a held station the signed outward support acceleration is $\partial_x\log N$. A ray gives $t_{\rm return}=2\int_0^1 dx/N(x)$, since coordinate time equals central proper time. At the surface support is 0.09091 for the accelerated chart and 0.17701 for the star. The [independent canonical ray](audit.py) integrates $\dot x=N\,\mathrm{sgn}(p)$ and $\dot p=-N'|p|$ with reflection. A near emitter of excited mass 11 ending at mass 10 emits $k=21/22$. Conservation gives $k+\sqrt{100+k^2}=11$. At the far detector $q=k/1.1=0.867769$. A mass 10 initially at rest recoils with momentum q and final rest mass $\sqrt{100+20q}=10.83307$. Its kinetic energy 0.03470 can be collected by braking. In [labs.csv](labs.csv) support_to_stop is the impulse magnitude, residual is $k-Nq$, and loop_gain uses a hypothetical second channel following the clock law. A physical return along the same reciprocal channel always has unit product. The clocks-only hypothetical loop requires an additional conversion device.

[Bothwell et al., Nature 602 (2022)](https://doi.org/10.1038/s41586-021-04349-7) reported a corrected strontium gradient of $-1.28(27)\times10^{-19}$ per mm in their probe convention. The weak-field expression $-g\,10^{-3}/c^2$ with $g=9.81$ m/s² gives $-1.092\times10^{-19}$ per mm, about 0.70 quoted standard errors away. This external comparison fixes the sign convention and scale. It cannot validate our 10% stress test, the rotor model or a new theory of gravity.

## A finite switched contact

In the single-excitation space use diagonal energies $(1,N_B\,10/11)$, real off-diagonal coupling 0.03, initial excitation at A and a rectangular gate of duration $\pi/0.06$. The local gaps were chosen for resonance at $N_B=1.1$. For detuning $\delta=1-N_B\,10/11$ the exact transfer is

$$P_B=\frac{4g^2}{\delta^2+4g^2}\sin^2\left(\frac{t}{2}\sqrt{\delta^2+4g^2}\right).$$

At the gate end $P_B$ is 1 for the common rule and 0.024805 for unweighted mechanical transfer. Switching on costs zero in the initial state. Switching off costs $-\langle V\rangle$, respectively near zero and −0.002255. The drive absorbs energy in the second case. Assigning a fraction of V to the left shifts transient cut power by a total derivative. At zero coupling before and after the protocol the ambiguity disappears if switching work is kept. [Gate traces](gate.csv) keep three allocations. The drive and gate timing are external inputs. This effective contact is a work control, with no inference of instantaneous propagation between separated stations.

## How a spatial gradient hides

Let $D=\log1.1$. For L equal-status edges, telescoping gives $\max|\Delta n|\ge D/L$. A linear log profile attains equality. This extremal profile is exponential in N and differs from the linear N used for the accelerated laboratory. A linear program independently verifies the bound through L=1,024. If each log ratio has absolute bias at most b, an exact null can be hidden when $D\le Lb$. Two uncertain histories overlap when $D\le 2Lb$. With b=0.001 those boundaries occur at 96 and 48 edges.

[Precision results](precision.csv) allocate 65,536 independent transmissions per route equally. Per-sample log noise has standard deviation 0.02. The sum of the estimated means therefore has standard error $0.02L/256$. Sample this exact Gaussian distribution and reject zero at absolute sum above $0.001L+3\,\mathrm{SE}$. With zero realized bias the detection counts are 4,096 of 4,096 at lengths 1,4,16, then 4,093 at 64 and zero at 128 and 1,024. An adverse bias at 64 cuts detections to zero. The simulation also stores the analytic probabilities. A direct measurement avoids summing many independent calibrations, assuming equal per-transmission precision despite the longer flight. No fixed-laboratory sensitivity theorem is implied.
