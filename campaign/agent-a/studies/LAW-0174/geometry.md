# Can a causal quantum amplitude generate an Einstein wave?

## The mean-action calculation

**CONDITIONAL assumptions.** Use signature −+++, $\hbar=c_{\rm light}=1$, $M^2=(8\pi G)^{-1}$. Keep the [LAW-0173](../LAW-0173/vacuum.md) trial with two copies, spacing ℓ, $c=4/\sqrt6$, weights $w=(1,-9,16,-8,0,\ldots)$ on pairs with n strictly interior events. Let W sum the weights. The vacuum action is $-cW$. At fixed N a common term gives $S=c(N-W)=-\ell^2\sum B1$. Here B is the four-dimensional causal scalar wave stencil. For this section we test its **mean**. The curvature calculation uses the [small diamond expansion](https://arxiv.org/abs/hep-th/0703098) and [causal-set operator](https://arxiv.org/abs/1510.04656).

**VERIFIED leading derivative term.** In normal coordinates at the tip set ℓ=1 and $y=t^2-r^2$, $v=\pi y^2/24$. Take an infinitesimal slowly varying curvature at a finite time cutoff T, retain no curvature gradients, then take the large-T limit of the coefficient. Equivalently require a mesoscopic bulk window inside the curvature radius. To linear order the volume element changes by $-R_{ab}x^a x^b/6$ and the past interval volume by the fraction $R_{ab}x^a x^b/30-yR/180$. The causal domain relative to the origin stays a coordinate cone. Use $K=e^{-v}\sum w_j v^j/j!$, $L=vK'(v)$. Define

$$
J_j(y)=\int_{\sqrt y}^{T}t^j\sqrt{t^2-y}\,dt,\qquad
Q=J_2 R_{00}+(J_2-yJ_0)\sum_i R_{ii}/3.
$$

The first curvature correction to B1 is
$$
2\pi c\int_0^{T^2}\left[Q(-K/6+L/30)-yJ_0 R L/180\right]dy.
$$
By the three Mellin cancellations derived in LAW-0173 the integrals of $J_2 K$ and $yJ_0 K$ including $2\pi c$ tend to −2 and −8. Replacing K by L multiplies the surviving log moments by −3/2. Thus the Q term gives $2R(-1/6-1/20)$ and the last gives $-R/15$, totaling **−R/2**. [Numerical integration](curvature.log) at T=64 gives .50058446 for $R_{00}$ and −.50022861 per diagonal spatial component. Frame residual .000356. No assertion that all curvature gradients or boundary terms vanish at fixed density.

**VERIFIED shear test.** For the prescribed unimodular family
$$ds^2=-dt^2+dz^2+e^{2\beta(t,z)}dx^2+e^{-2\beta(t,z)}dy^2,$$
[direct Christoffel differentiation](curvature.py) gives $R/2=\beta_t^2-\beta_z^2$. Thus the candidate mean kinetic action is $\ell^{-2}\int(\beta_t^2-\beta_z^2)$. The other transverse polarization follows by rotating the transverse axes. For conserved prescribed sources its linear coupling is $\int\beta(T^{xx}-T^{yy})$. Variation with retarded boundary conditions gives
$$
2\ell^{-2}(\partial_t^2-\partial_z^2)\beta=T^{xx}-T^{yy}.
$$
This is a check on the sign and normalization of one tensor sector under a metric variation. Taking the smooth metric as a dynamical integration variable, using a local two-derivative truncation, cancelling the volume term, and treating the mean action as the physical generator are **extra** premises.

**CONDITIONAL benchmark.** With those premises the exchange between conserved sources is
$$
{T_{\mu\nu}T'^{\mu\nu}-TT'/2\over M^2[|\mathbf k|^2-(\omega+i0)^2]},\qquad M^2=\ell^{-2}.
$$
It has a positive two-helicity residue and gives $U=-m_1m_2/(8\pi M^2 r)$, so both masses accelerate inward. The length ℓ was supplied. Two actual conserved quadrupole sources, their scalar rivals and tidal response are [derived here](pole/README.md). This pole cannot be claimed on the basis of a mean curvature coefficient alone.

## The problem with exponentiating the mean

**VERIFIED finite-alphabet theorem.** At any fixed finite count, let $F(g_+,g_-)$ be an average of unit phases $\exp(i\Delta)$ with positive normalized weights. The two orders may be paired arbitrarily. Suppose the phase assigned to each order is fixed independently of the continuous source, so the difference phases have a finite alphabet. At equal histories require F=1. For $K_*=\max_{\Delta\not\equiv0}|\cot(\Delta/2)|$ (zero for a trivial alphabet),

$$|\operatorname{Im}F|\le K_* (1-\operatorname{Re}F).$$

Apply the chord identity to every term and sum. [Lean](Response.lean) checks the algebra and finite weighted sum. If F is two-sided differentiable at the diagonal, its real part has a maximum there. The imaginary derivative is then zero. In particular an influence with quadratic noise and a nonzero linear phase at that background is impossible. If smoothness holds in a neighborhood of backgrounds, the whole coefficient linear in the difference source vanishes there, so its derivative with respect to the common source also vanishes. **REFUTED in this class** a nonzero regular retarded gravitational susceptibility obtained by this phase average. A zero first derivative at a *single* flat reference does not exclude a quadratic action.

**VERIFIED limitations.** This applies to bare, deterministic smoothed and finite random suborder prescriptions with fixed weights at each finite N. It does not apply to the continuously driven source currents of [the fixed-order circuit](exchange.md), varying gate angles, nonclassical sums of amplitudes, or a singular continuum limit. For integer W, differences are bounded by $25\binom N2$. The loose envelope for $K_*$ over that range grows from 151 at N=5 to about 9.84 million at N=384. [Check](repair.py) uses best approximations to $c/(2\pi)$ and finite enumeration for small ranges. No uniform large-N exclusion follows.

## Two explicit tests of the obstruction

**VERIFIED two marks.** Use $u=t-z$, $v=t+z$, $\beta=b\sin^2(\pi u)$, and two labelled events at (u,v)=(0,0),(1,1/2), with the second transverse position uniform on a disk of radius two. There are no other events. The [light-cone inequality](distance.md) makes the related region an ellipse with squared axes $e^{\mp b} I_0(b)$, using the modified Bessel function. For the tested range it is fully inside the disk. Its probability is $P=I_0(b)/4$. The unwrapped action has derivative $-c P'$. The imaginary derivative of the coherent average with respect to branch difference is $-\sin c\,P'$, because each change is ±c. At b=.5 the slopes are −.105285 and −.064349. The ratio .611188 belongs to this pair test. The null profile has R=0 and cannot calibrate a bulk Einstein coefficient.

**VERIFIED cusp.** For branches $b=\pm\delta/2$ with shared positions the two ellipses are rotated by 90 degrees. Integrating their symmetric difference gives
$$
P_{\rm flip}= I_0(|\delta|/2)\arcsin(\tanh(|\delta|/2))/\pi,
\qquad 1-|F|=(1-\cos c)P_{\rm flip}
$$
for $|\delta|\le1$. Thus the loss starts at $.1690475|\delta|$, checked by [Arb and separate angular integration](phase.log). Pairing rotated positions instead can align the two ellipses and give unit coherence. A history pairing must be justified physically.

**VERIFIED finite control.** An independent [conformal bump study](paired/README.md) retains fixed volume and changes the physical sampling density in an interior region. At N=384, amplitude .30, the action target is .103276 rad. Averaging the generators over k=8 suborders gives visibility .99974 but a mean about .0109 rad. The study also proves a linear visibility cusp for both common transports at any fixed finite count. Independent samples even destroy equal-history normalization. They are a contrasting statistic, not a physical closed-time-path rule.

## Escape by a coherent controller

**CONDITIONAL.** Let R(b) be an ordinary real two-dimensional rotation. Prepare a fresh qubit in zero, apply $R(b)$, the controlled phase $\mathrm{diag}(1,e^{-ic/n})$, and $R(b)^\dagger$. Repeat in n independent copies. For output vector ψ of one copy the total phase connection and squared projective speed are
$$
n\,\operatorname{Im}\langle\psi|\psi'\rangle=-n\sin(c/n)\sin(2b),\qquad
g=n[2(1-\cos(c/n))-\sin^2(c/n)\sin^2(2b)].
$$
They follow by multiplying the three matrices. The visibility loss is $g\,\delta^2/2+o(\delta^2)$. A nonzero linear phase is now possible because the overlap includes rotated amplitudes. The unwrapped coefficient is reached within 1% for n≥7. [Checks](repair.log). This relies on continuous preparation angles, a controlled inverse and fresh copies, not simply taking the n-th root of one classical phase on the same history. The connection is an exact derivative and is shifted by a controller reference phase. This repairs differentiability without supplying dynamics, an independent source coupling or a selected gravitational phase.

## Could the scalar matter response itself be the tensor?

**REFUTED under explicit restrictions.** Suppose all currents couple reciprocally by the same real local linear source vertices into independent positive scalar poles, with no constraint sector. For each static Fourier mode the numerator on a source and itself is a sum of squared vertex amplitudes. It is nonnegative. At spacelike momentum along z the conserved test with only $T^{0x}=T^{x0}=j$ instead gives $-2|j|^2$ for the Einstein numerator. This is a signed perturbation, realizable as a source difference around a positive background, not an isolated negative-energy object. A trace scalar can match the static mass attraction by choosing the coefficient 1/2 of $TT'$, but misses exchange with traceless radiation. The restriction excludes such direct positive factorizations off shell. It does not apply to constrained gauge fields or arbitrary receiver-only filters.

**VERIFIED independent on-shell test.** The [tidal audit](pole/README.md) does not need the off-shell positivity assumption. The electric curvature amplitude made from accessible positive scalar waves must be a transverse, trace-free degree-two polynomial to give the null gravitational spectrum by local derivatives. Exact rank is 54 out of 54 electric unknowns at degree two, leaving no amplitude. Both electric and magnetic together first survive at degree four. The resulting calibrated example gives 1/16 and 16 of the required spectral weight at half and twice the matched frequency and misses the separated static quadrupole. A hidden gauge constraint could evade the premise. No two-source gravitational response was inferred from an autocorrelation alone.
