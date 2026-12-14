# The height, period, spectrum and photon anomaly together

**CONDITIONAL normalization.** Use the [sphere and gauge audit](wgc/README.md) including its alternative conjectures. Write F for the cosine decay constant divided by reduced Planck mass. The potential coefficient $\rho=2.5\times10^{-11}\ {\rm eV}^4$ from $(2\times10^{25}\ {\rm eV})^4 e^{-A}$ requires $A=257.44324\ldots$. A unit harmonic at F=1 requires $S\le1$ or $S\le\sqrt{3/2}$ as the weak-gravity witness. On the equal-area diagonal every sphere harmonic satisfies $FS=\sqrt{3/2}$ with its own period. At A this gives F≈0.00475734. A higher degree shortens the period at fixed area. The primitive solution is outside weak coupling. The stronger requirement that the dominant harmonic satisfy the bound has different consequences from an existence requirement.

## How close to a hilltop?

**VERIFIED comparison.** Let $x=\pi-\theta$, $B=b\rho$, and include an offset such that total dark energy at rest at the crest is ρ. The density is $\rho-B(1-\cos x)+f^2\dot x^2/2$. Use reference $H_*$ defined by $\rho=3\bar M_P^2 H_*^2\,0.7$. In dust plus constant, $a^3=(3/7)\sinh^2 y$, $y=3\sqrt{0.7}H_*t/2$. Then
$$
x_{yy}+2\coth y\,x_y=\frac{4b}{3F^2}\sin x,\qquad
G(y)=\frac{\sinh(\kappa y)}{\kappa\sinh y},\qquad
\kappa^2=1+\frac{4b}{3F^2}.
$$
Multiplying the linearized equation by sinh y gives $(x\sinh y)''=\kappa^2 x\sinh y$. G is the regular rest amplification, evaluated at $y_0=\tanh^{-1}\sqrt{0.7}$. Until first exit at d use $1-d^2/6\le\sin x/x\le1$ to bound the nonlinear amplification by replacing b. Symmetry covers negative x.

**VERIFIED exploratory backreaction bound.** Start at rest at $a=1/1100$ and include $0.00009a^{-4}$ radiation. Let R be reference dust-plus-constant H divided by actual H at the same a. In reference proper time the system for x and $P=a^3\dot x$ has right-hand sides $RP/a^3$ and $Ra^3(B/f^2)\sin x$. Until d the energy decreases from at most ρ and stays above $\rho-Bd^2/2$. Hence $R^2\le1/(1-0.7bd^2/2)$. After $a_i=0.02$, $R^2\ge1/(1+0.00009/(0.3a_i))$. Compare positive integral kernels. Upper growth uses the upper R at both integrations, linear sine and regular start at zero a. Lower growth drops the initial growth and momentum up to $a_i$, uses the lower R twice and lower sine factor. With κ adjusted accordingly its amplification is
$$
[\sinh y_i\cosh(\kappa\Delta y)+\cosh y_i\sinh(\kappa\Delta y)/\kappa]/\sinh y_0 .
$$
The reference H scale need not coincide exactly with today's H. This comparison concerns remaining near the crest through a=1, without assuming a slow-roll attractor.

| F | b | log₁₀ G in reference | Dynamic log₁₀ initial displacement for d=0.01, sufficient / necessary upper cuts |
|---|---:|---:|---:|
| 0.005 | 1 | 118.504 | −120.507 / −119.475 |
| 0.005 | 1/2 | 83.112 | −85.113 / −84.404 |
| 0.00475734 approximately | 1 | 124.672 | −126.675 / −125.586 |
| same | 1/2 | 87.467 | −89.469 / −88.720 |

**VERIFIED interpretation.** At the first row, a displacement below $10^{-120.507}$ suffices, one above $10^{-119.475}$ escapes. [Rational calculation](hill.py) · [enclosures](hill.log). The log uses a positive atanh series after binary rescaling, the exponential a 30-term Taylor sum at x/1024 with geometric remainder followed by ten squarings. The 0.1-radian criterion is also retained. The rough $10^{-130}$ depends on age, damping, normalization and tolerance. At F=.005 and b=1 the potential curvature parameter is 40000 in magnitude. A small force today near the top does not make the curvature small. Even the regular reference spectator fluctuation scale $H_{\rm inf}/(2\pi f)$ would require $H_{\rm inf}$ below about $10^{-94.6}$ eV for that .01 cut if unsuppressed. A heavy spectator during inflation, nonstandard initial state or later trapping changes this argument. No probability distribution on initial states is assumed.

## An exploratory joint construction

**REFUTED with the ordinary charge hypothesis.** The [degree-21 aligned example](wgc/README.md) has F≈1.214 and three potential cycles per true period. Its photon coefficient cannot be the frozen unit coefficient with color zero and a constant slope, by the [global test](matching.md). The degree-ten example has only one cycle. Neither passes the leading-harmonic weak-gravity test along the trough.

**VERIFIED arithmetic escape.** Use two cosines of charges $(27,1),(29,1)$ on the same metric with actions $2\pi q\cdot t$. Fix the latter to A and hold the former phase fixed. Along $v=(1,-27)$ the light charge evaluates to 2. The first closed displacement is 3v since the two shifts must agree modulo three. Thus there are **six** potential cycles and the charged-singlet construction has total $E_\gamma=6$, $N=W=0$. For $u=t_2/t_1$,
$$
F^2=\frac{(29+u)^2}{8A^2}\left(1+\frac{729}{u^2}+\frac{676}{(1+u)^2}\right).
$$
At u=1 obtain F≈1.23531. Opposite endpoint signs for $F^2-1$ bracket a crossing between 1.27703031618 and 1.27703031712. This gives $t_1\simeq1.35328,t_2\simeq1.72818,g_s^2\simeq0.0480$. The heavy to light coefficient ratio is $\exp(4\pi t_1)$. Add (36,0) and (0,36) with the same exponential law. Their action gaps exceed 48 and their summed peak curvature along v relative to the light term is below $36^2(1+27^2)e^{-48}/4<10^{-14}$. These axes saturate the relaxed two-dimensional hull test. [Code](joint.py) · [output](joint.log).

**CONDITIONAL scope.** This reproduces the inputs of the frozen trial in the rigid-trough, fixed-saxion limit with a separately chosen offset, phase origin and initial condition. It uses an engineered area ratio and assumed anomalous mass phase. The sign of the trial is chosen by the rolling branch. The degree-36 corrections and finite stiffness are absent from the scored history. Unit-normalized sphere gravity, the leading-only condition and the full additive three-axis test including universal S all still fail. Primitive harmonics of ordinary strength would dominate. [LAW-0160](../LAW-0160/README.md) cancels the desired singlet superpotential terms too. A potential requires actual amplitudes and phase interference. No stability proof at the new areas, surviving selective instantons, physical charged column, tower matching, controlled metric or stabilized vacuum is supplied. **UNRESOLVED** realization. High harmonics and monodromy remain effective rivals with quantitative costs in the [audit](wgc/README.md).
