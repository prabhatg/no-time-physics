# A false positive for the shared speed test

A pair held together by **instantaneous Coulomb alone** passes the one-percent speed gate at every zero-tilt point. Its moving binding disagrees with the relativistic value by at least 139% at $P/M=2$. Adding transverse exchange with its frequency dropped still leaves at least 13% excess there. With the frequency retained, the binding agrees within 0.013% across the grid. These statements concern the leading weak-binding Hamiltonian. The useful discriminator is the **moving threshold gap**.

## Scope and inputs

Replace LAW-0190's deep contact state by a shallow bound state of distinguishable opposite unit charges in the same face-center kinematics. The independent flavor numbers forbid complete annihilation. Assume a stable symmetric Coulomb phase, no hard channel below threshold, no resonant short-range interaction, a differentiable charged threshold with a regular soft current, and one isotropic Maxwell photon with calibrated speed one. Fix the physical static coupling $\alpha$ independently of the line curvature. We use the free face line as the input charged dispersion. Matching an interacting line, current and photon in a common microscopic vacuum remains necessary. A sharp charged LSZ pole is unnecessary for the calculation and is not established.

Take infinite volume and extract the leading $\alpha^2$ binding at fixed $P/M$, then evaluate that term at three finite couplings. Without uniform errors for omitted terms the finite-coupling numbers are targets only. The charge is supplied. No deep-state contact, pair mass fit, or pair speed parameter enters.

## Moving Hamiltonian

Write $e=e(\mathbf P/2)$, $v=\nabla e$, $z=v^Tv$, $D=1-z>0$, $R=I-vv^T$, $H=\nabla^2e$. The two lines with relative momentum $k$ have total energy $2e+k^THk+O(k^4)$. For $k,q=O(M\alpha)$ the transfer frequency is $v^T q+O(M\alpha^2)$ up to orientation. Varying the on-shell energy under minimal substitution gives the unit current $(1,v)$ in energy normalization. We assume the soft Ward vertex takes this value. For opposite charges the Coulomb-gauge density and transverse terms combine to

$$
 V(q)=-4\pi\alpha\left[\frac{1}{q^2}-
 \frac{z-(v^Tq)^2/q^2}{q^2-(v^Tq)^2}\right]
 =-\frac{4\pi\alpha D}{q^TRq}.
$$

Thus the magnetic and frequency effects survive at leading order for finite boosts. Compare the continuum derivation in [M. Järvinen, Hydrogen Atom in Relativistic Motion, equations 32–35](https://arxiv.org/abs/hep-ph/0411208). Only the spin-independent soft part is needed. In $\ell=R^{1/2}k$ the Jacobian is $D^{-1/2}$, the kinetic tensor becomes $A=R^{-1/2}HR^{-1/2}$ and the potential becomes $-\alpha\sqrt D/|r'|$ with $r'=R^{-1/2}r$.

For $e(p)=\sqrt{M^2+p^2}$ one has $H=R/e$, $e=M\gamma$, $\gamma=\sqrt{1+P^2/(4M^2)}=1/\sqrt D$. Solving this hydrogen problem gives a contracted moving wave function and

$$
 B_P=\frac{M\alpha^2}{4\gamma},\qquad E_P=2e-B_P,\qquad
 E_P^2-E_0^2=4(e^2-M^2)-4(e B_P-M B_0)=P^2
$$

through order $\alpha^2$. Consequently the packet velocity $dE_P/dP=P/E_P$ to this order. This center-of-energy dispersion check gives no independent local stress tensor. Even for $\alpha=1/8$ the rest binding is only $0.00390625M$ in the continuum approximation. This mechanism cannot account for a mass near $1.5M$ in the regime tested.

## Finite spacing and the curvature trap

Use $M=2\,\mathrm{asinh}(m)$, $C=\cosh M$, $S=\sinh M$, $u=\prod_i[(2+\cos p_i)/3]$. The face symbol including a matter-only spatial tilt is

$$
 \cosh e(p)=\frac{C+2+4\eta\sum_i(1-\cos p_i)}{u}-2.
$$

For $e(p)=M+a p^2+b(p^2)^2+d\sum p_i^4+\cdots$ expansion yields

$$
 a=\frac{(C+2)/6+2\eta}{S},\qquad
 b=\frac{(C+2)/72+\eta/3-Ca^2/2}{S},\qquad d=-\frac{\eta}{6S}.
$$

Let $f=0$ for Coulomb alone and 1 with transverse current. The trace average of $H$ is $2a+(5b/3+d)P^2$. Stretching adds $2a^3 P^2/3$ to that average and the binding numerator gains $D=1-a^2P^2+\cdots$ for the Maxwell case. Traceless perturbations first affect the ground energy at order $P^4$ by the bounds below. Dropping the transverse frequency also first matters at order $P^4$. Thus to quadratic order in $P$,

$$
 B_0=\frac{\alpha^2}{8a},\quad B_P/B_0=1-\chi P^2,\quad
 \chi=\frac{4fa^2}{3}+\frac{5b}{6a}+\frac{d}{2a},\qquad
 c_{\rm pair}^2=2Ma+\alpha^2\frac{4M\chi-a}{8a}.
$$

For a relativistic line of squared speed $c^2=2Ma$ one has $2Mb=-a^2,d=0$. The recoil coefficient reduces to $(fc^2-1)/3$. Coulomb alone produces a $-\alpha^2/3$ defect. Both transverse prescriptions pass the curvature check at unit speed. At $\eta=0$ the Maxwell coefficient drops from $1.02\,10^{-5}$ to $2.53\,10^{-9}$ across the mass sequence, consistent with fourth-power suppression at tree level. At $\eta=1/8$ it tends to $1/6$ while $2Ma$ tends to $3/2$. Binding fails to lock speeds against an independent tilt.

## Enclosing an anisotropic ground level

In length units $2/(M\alpha\sqrt D)$ the scaled Hamiltonian is $-\nabla\cdot s\nabla-2/r$ with $s=MA$ and $4B_P/(M\alpha^2)=D b_*$ for ground eigenvalue $-b_*$. Put $h=\mathrm{tr}(s)/3$, $\lambda=\lambda_{\min}(s)$. A radial trial proportional to $\exp(-r/h)$ gives energy $-1/h$. Comparison with isotropic kinetic coefficient $\lambda$ gives $b_*\le 1/\lambda$ and first excited energy at least $-1/(4\lambda)$ by min-max. The trial variance is $V=2\mathrm{tr}[(s-hI)^2]/(3h^4)$. Indeed the angular mean square of $n^T(s-hI)n$ gives $2\mathrm{tr}[(s-hI)^2]/15$ and the radial mean square of $1/h^2+1/(hr)$ gives $5/h^4$. Averaging the nonnegative spectral product $(E-E_0)(E-E_1)$ gives the Temple improvement when $\delta=1/h-1/(4\lambda)>0$,

$$
 1/h\le b_*\le\min(1/\lambda,1/h+V/\delta).
$$

For model 1 (Coulomb) set $R=I,D=1$ in this solver. For model 2 set the frequency to zero only in the transverse propagator. In stretched momentum variables let $x$ be squared directional cosine along $v$. The ratios of the respective attractive kernels to model 0 (Maxwell) are

$$
 \frac1{D+zx},\qquad 1+\frac{z^2 x(1-x)}{(D+zx)^2}.
$$

The radial momentum trial is positive. Angular averaging and optimizing its size multiply the Maxwell trial binding by the square of the corresponding mean. Lower estimates for those means are $1+z/3$ (a deliberately loose tangent bound) and $1+(2/15)z^2/(1-4z/7)^2$ by convexity, since weighting by $x(1-x)$ gives mean $x=3/7$.

The initial Coulomb upper bound for model 2 left the lowest boost unresolved. In the follow-up use squared directional cosine $t$ in original position space. Fourier transforming gives attractive factors multiplying $\alpha/r$ of $1-z(1+t)/2$ for model 2 and $D/\sqrt{D+zt}$ for Maxwell. Their ratio peaks at $t=1/3$. Potential comparison and Coulomb homogeneity bound the model 2 binding by the Maxwell upper bound times $(1-2z/3)^3/D^2$. The first envelopes remain in [preliminary.log](preliminary.log).

## Threshold audit

The partition with both constituents carrying $\mathbf P/2$ is a global free two-line minimum for each tested total momentum. Fold individual lattice momenta to the nearest origin. For each coordinate the sum of absolute component lengths is at least $P_i$ by the circle triangle inequality. Reduce those lengths to nonnegative components summing to $P_i$. This can only lower energy since the symbol increases in each absolute component. On that box the code encloses the principal minors of

$$
 (\mathcal C^2-1)\nabla^2\mathcal C-\mathcal C(\nabla\mathcal C)(\nabla\mathcal C)^T,\qquad \mathcal C=\cosh e(p).
$$

This is the Hessian times $\sinh^3 e$. Inactive axes have positive diagonal curvature with vanishing cross derivatives. Arb subdivision at 160 bits resolves all boxes in at most 32 intervals per active coordinate. Strict convexity gives the equal split. Along the two rays one Hessian eigenvector is parallel to $v$ and the stretch divides its eigenvalue by $D$. Independently differentiating the original line with 55-digit mpmath agrees within $10^{-10}$ after conversion to doubles and checks the Taylor coefficients to $10^{-42}$.

A free fine-lattice Wilson photon has energy $w(q)=4\,\mathrm{asinh}\sqrt{\sum_i\sin^2(q_i/4)}$. The same component reduction applies to any finite set of such photons and two lines. On the reduced box $\sin x\ge x-x^3/6$ and $\mathrm{asinh}\,x\ge x-x^3/6$ for positive $x$ give $w(q)\ge |q|(1-|P|^2/48)$. The tangent to each line at the equal split can save at most $|v|\sum |q|$, strictly less than this cost for nonzero radiation throughout the grid. This argument concerns the free threshold. For the **single** line evaluated at $P$ instead, the tilted $P/M=2$ derivative exceeds unity. That comparator is a bare branch susceptible to radiation, so its tilted speed cannot be read as a stable particle measurement.

## Scores and the proposed measurement

For each row form the speed proxy $\sqrt{[E(P)^2-E(0)^2]/P^2}$ using squared energies through order $\alpha^2$ for the pair. Compare both ends of its enclosure, single-line and Wilson photon proxies at the same $P$, and infrared speed one. Require max/min less than 1.01. This secant probes dispersion and differs from a wave packet's group speed. Separately require $0.99<\gamma B_P/B_0<1.01$. No measured pair energy was used to determine $\gamma$.

| Zero tilt | Speed passes | Gap passes | Enclosed $\gamma B_P/B_0$ at $P/M=2$ |
|---|---:|---:|---:|
| 0 Maxwell | 72/72 | 72/72 | 0.99987–1.00001 |
| 1 Coulomb only | 72/72 | 0/72 | 2.39991–3.05829 |
| 2 Instantaneous transverse | 72/72 | 24/72 | 1.13481–1.18519 |

Each group has four masses, two directions, three boosts and three couplings. The gap ratios repeat across couplings by construction at this order. Model 2 passes the gap gate only at $P/M=0.5$. Both controls' failures at the higher boosts are disjoint from the target interval. The two lighter masses alone give 36/36 speed successes in every zero-tilt model. At tilt 1/8 all models fail both gates for every row. The leading bound tests at the highest tilted boost have little margin for a weak internal momentum expansion because constituent velocities approach the photon speed. They give no controlled finite-coupling rejection of a microscopic phase.

A robust experimental or numerical comparison would measure the separated-charge threshold, neutral line and rest binding independently, using the same volume and momentum standard. At $P/M=2$ the model 2 excess is at least $0.1348 B_0/\sqrt 2$. The one-percent gap criterion needs much finer absolute energy control than the one-percent speed criterion. With $m=.0125,\alpha=1/32$ the leading rest binding is $6.10\times10^{-6}$ and a naive inverse one-percent gap time is $1.64\times10^7$ coarse steps. This is an inverse resolution scale, without a fit or signal-to-noise model. The radius $4a/\alpha$ is about 2560 coarse lengths. In a periodic box where mode (2,0,0) gives $P=M$, the ratio of box side to radius is only 0.196 to 0.786 across all zero-tilt cases. Momentum labels alone do not establish that the atom fits. Image effects, extraction of tiny energy differences and finite matter-density effects require independent control.

Time here enters through a chosen transfer direction and energy normalization. Oscillation or inverse-gap records could compare clocks in that convention. Distance enters through the lattice spacing, Fourier momentum and Maxwell calibration. A bound radius gives an additional derived length in those units. Neither exercise derives a temporal or spatial metric from order. A fundamental metric producing the same records remains compatible. Equal axes supply the leading common quadratic speed. Electromagnetic recoil explains how binding can inherit it. There is no evidence here of attraction toward a shared speed from unequal input speeds.

## How large are the internal velocities?

An exploratory check after the scores uses homogeneity of the moving Maxwell kernel. Uniform dilation gives the energy $\xi^2 T+\xi V$. Minimization at $\xi=1$ implies $2T=-V$ and therefore $\langle k^T Hk\rangle=T=B_P$. With $h_-,h_+$ the extreme eigenvalues of the **original** Hessian, the bounds become

$$
 \sqrt{\langle |k|^2\rangle}/M\le \sqrt{B_P/h_-}/M,\qquad
 \sqrt{\langle |Hk|^2\rangle}\le\sqrt{B_P h_+}.
$$

The [gradient calculation](gradients.py) uses the binding upper envelopes. Across the zero-tilt grid the RMS relative momentum is below $0.0884M$. The RMS linearized single-line velocity correction is below 0.061. At $P/M=2,\alpha=1/8$ its upper estimate divided by $1-|v|$ reaches 0.151 at zero tilt and 0.385 with tilt. Those are bounds on typical internal scales. They leave the tails, energy dependence of the exchange kernel and microscopic remainder uncontrolled. See [gradients.log](gradients.log).

## Reproduction and proof scope

Run **bash replay.sh** here using Lean 4.19.0 (Std), python-flint 0.9.0, mpmath 1.3.0 and z3-solver 4.15.4.0. The protocol hash was recorded before scores. A second hash records the post-score extension and initial summary. These are local integrity checks without third-party timestamping.

* [boost.py](boost.py) writes [finite.csv](finite.csv) and [boost.log](boost.log). Ray 1 is axial and ray 2 uses equal positive components in two axes. v2 is $z$, K is $4B_0/(M\alpha^2)$, Brest uses coarse energy units, BL and BU are in units $M\alpha^2/4$. Ratios refer to the moving gap. vL and vU enclose the pair speed proxy. The CSV rounds for display. Gate comparisons use Arb before rounding.
* [cost.py](cost.py) checks derivatives, reference velocities, resolution and size estimates in [cost.log](cost.log).
* [Exchange.lean](Exchange.lean) verifies eleven integer identities and implications including the angular upper factorization, inverse-square tangent, Temple polynomial, and recoil reduction. [guard.py](guard.py) checks real arithmetic with 15 UNSAT negations and three SAT controls including a speed-pass false binding and a compensating current adjustment. These checks cover algebraic steps. The physics matching, Fourier transforms, analytic hydrogen spectrum and operator comparisons remain mathematical arguments in this note.

The leading soft result leaves hard matching, any strong short-range attraction, changes of dispersion from dressing, widths, possible threshold singularities, and all higher-order errors open. Even a relative correction of order $\alpha^2$ with unit coefficient exceeds the one-percent budget at $\alpha=1/8$. This is a falsifiable recoil prediction for a specified effective regime. It cannot certify a finite-replica microscopic neutral branch.

