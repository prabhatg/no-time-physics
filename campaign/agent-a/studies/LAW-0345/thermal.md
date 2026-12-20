# From a past commutator to a finite de Sitter thermometer

[Pre-registration](thermal-plan.md) · [Numerical convolution](thermal.py) · [All cases](thermal.log)

## Graph-free state prescription

Use the massless real conformal field in four spacetime dimensions on the spatially flat de Sitter patch. Set $H=1$ in formulas, $a=e^t$, $\eta=-e^{-t}$. Restore $H=6\times10^9$ GeV for the benchmark. Rescaling the field by a gives flat conformal waves. For each continuous comoving wave number $k>0$, use $u=e^{-ik(\eta-\eta_c)}/(a\sqrt{2k})$ with plane-wave factors understood. The causal commutator in that Fourier block is the difference of the two rank-one kernels $uu^*$ and $\bar u u^T$ in a sign convention giving positive frequency first. These are basis solutions. No state populations have been specified yet.

At $t=0$ use only the prior interval $[-1-L,-1]$ centered at $\eta_c$. Take the positive part in the weighted volume $a^4 d\eta\,d^3x$ times $a^{-2}p_L(\eta-\eta_c)$. The density $p_L$ is the distribution of the sum of independent centered uniforms of widths $L/2^j$, $j=1,2,\dots$. This defines a deterministic smoothing weight. Its Fourier transform decays faster than every inverse power by retaining sufficiently many sinc factors. This is a weighted variant motivated by [Brum and Fredenhagen](https://arxiv.org/abs/1307.0482). We propagate the selected solutions outside the weighting interval. We do not invoke their compact-space theorem for this noncompact patch.

The two basis vectors have equal norm and real normalized overlap
$$
q(y)=\prod_{j\ge1}\operatorname{sinc}(y/2^j),\qquad y=kL,\quad \operatorname{sinc}x=\sin x/x .
$$
In their span the commutator acts up to a common norm factor by the rows $(1,q),(-q,-1)$. Its positive eigenvector, normalized to unit canonical commutator, gives mode
$$
v=(u-b\bar u)/\sqrt{1-b^2},\qquad b=q/(1+\sqrt{1-q^2}).
$$
This fixes a pure Gaussian state before selecting any detector. The occupancy relative to u is $n=(1/\sqrt{1-q^2}-1)/2$ and the anomalous amplitude has magnitude $|m|=|q|/(2\sqrt{1-q^2})$. The limit at fixed nonzero k as L grows gives the conformal vacuum. The isolated k=0 point has zero continuum measure. The integrable infrared enhancement below prevents treating convergence as uniform in k. The ultraviolet correction is smooth. This construction assumes global access to the past slice and a supplied continuum conformal geometry. It gives no local circuit for preparing its correlations on a finite order.

## Energy and detector error from the same overlap

Put $S=2n+2|m|$. For $0<y\le4$, the first sinc factor and the fourth-order Taylor upper bound imply $|q|\le1-y^2/30$, hence $S\le\sqrt{60}/y$. Above 4 the first factor bounds $|q|\le1/2$, and the first three give $S\le 2|q|\le128/y^3$. Thus $\int yS\,dy<64$ over the positive axis. The two-point correction on the comoving orbit obeys

$$
|\delta W(t,t')|\le 64 H^2 e^{-t-t'}/(4\pi^2 L^2).
$$

For the improved stress tensor the renormalization ambiguity and local anomaly cancel in the difference of states. In conformal coordinates the two contributions from temporal and spatial mode derivatives cancel anomalous terms in the energy. The improvement's spatial divergence has zero homogeneous expectation. Tracelessness of the difference and isotropy give $\delta p=\delta\rho/3$. Hence covariant conservation holds with

$$
\delta\rho=\frac{H^4}{2\pi^2 a^4 L^4}\int_0^\infty y^3 n(y)\,dy
<\frac{2080 H^4}{2\pi^2 a^4 L^4}.
$$

Below 8 use $n\le S/2$, above 8 use $n\le q^2\le4096/y^6$. At L=256 the excess after preparation is below $2.454\times10^{-8} H^4/a^4$. Any finite L here adds radiation, so an exactly constant de Sitter solution with only constant sources requires the limiting state or another compensating source. This calculation fixes only an energy difference. The light conformal benchmark does not determine the massive hidden scalar's state.

## Thermometry

On the comoving orbit the conformal vacuum has
$W=-H^2/[16\pi^2\sinh^2((t-t'-i0)/2)]$ by transforming the flat two-point kernel. Summing the poles spaced by $2\pi i$ in the Fourier integral yields the [conformal detector benchmark](https://arxiv.org/abs/gr-qc/0404058)
$R_1(E)=E/[2\pi(\exp(2\pi E)-1)]$
in H units. Thus the infinite-time ratio is thermal with $T_{\rm GH}=H/(2\pi)=9.5493\times10^8$ GeV. Replacing $2\pi E$ by $2\pi E/c$ models orbit spectra at temperature multiplier c, including the cold limit. All share $R_c(-E)-R_c(E)=E/(2\pi)$. These are rivals for orbit data. We do not assume regular global extensions of the alternative patch states.

A weak detector with $\chi=\sin^2(\pi t/T)$ on $[0,T]$ reads the convolution of R with $|\hat\chi|^2/(2\pi\int\chi^2)$, with $\int\chi^2=3T/8$. Positive and negative gaps give excitation and decay. The code uses 24-point Gauss quadrature per interval of width $\pi$ in frequency offset times T. Doubling the cutoff from $512\pi$ to $1024\pi$ changes excitation by less than $10^{-7}$. The reversal check passes at $10^{-8}$. The finite L correction in either rate is bounded by
$$
\frac{64}{4\pi^2 L^2}\frac{(\int_0^T e^{-t}\chi\,dt)^2}{3T/8}.
$$

At L=256 this bound divided by the numerical conformal excitation rate is below 0.0155% for all twelve trials. The usual inferred temperature $E/\log(R_{\rm down}/R_{\rm up})$ at T=256 differs from the Gibbons–Hawking value by 0.043–0.064% at the three gaps. At T=64 the smallest gap misses the 1% criterion. At T=4 the three ratios to the target temperature range from 2.43 to 2.51, even though the state is arbitrarily close to the reference for large L. Cold and double-temperature controls also suffer switching bias. These are leading-order expectation values and numerical checks, with no per-order samples or experimental error bars. Finite count sensitivity, the switch's work, initial detector preparations and backreaction of the instrument remain extra costs. The commutator alone does not select a temperature. Supplied proper times, scale factor and geometry permit an equivalent fundamental metric.
