# Does the chosen state generate its own de Sitter geometry?

[Initial design](cosmos-plan.md) · [Action extension](action-plan.md) · [Arb and numerical evaluator](cosmos.py) · [Output](cosmos.log) · [Small-scale repair](precise.py) · [Corrected controls](precise.log) · [Independent integral](patch.md)

**No for these six benchmarks and the specified sources.** There are two separate obstacles. The matter energy is far too small in the chosen subtraction scheme. Also, the mean causal curvature operator itself is outside its local regime at the prior dark fits. A simple action constructed from its finite-scale value still demands much more energy. This leaves a full nonlocal gravity calculation open.

## Response, state and stress

Work in four dimensions with signature −+++ and $\hbar=c=1$. Use the same scalar equation $(-\Box+m^2+\xi R)\phi=0$ as in [production](relic.md) and $R=12H^2$. The retarded solutions fix the antisymmetric two-point function. In flat-patch de Sitter assume positive-frequency incoming rescaled modes as conformal time tends to minus infinity. Their Wronskian fixes normalization. This is the Bunch–Davies choice used on the incoming side of the transition. It is an additional state condition. No graph or finite past work protocol has selected the massive state. A canonical minimum in stationary laboratory time cannot simply be imposed during expansion. For a separate, graph-free conformal example we also test a [smooth past weighting](thermal.md) with its energy cost.

Use the adiabatic subtraction result in [Anderson et al., Eq. 3.6](https://arxiv.org/pdf/gr-qc/0005102#page=6). For $u=m^2/H^2$, $d=12\xi-2$, $\nu^2=1/4-d-u$ and $D=\psi(3/2+\nu)+\psi(3/2-\nu)-\log u$ the full expectation is
$$
 \langle T_{ab}\rangle_{\rm ren}=-g_{ab}\rho,\qquad
 \frac{64\pi^2\rho}{H^4}
 =u(u+d)D-u(d+2/3)-d^2/2+1/15 .
$$
The pressure is $-\rho$, and covariant conservation follows from constant H. This is a renormalized one-species expectation. It is distinct from real particles produced after the transition. Its provenance is continuum field theory. Arb encloses the evaluation using the displayed constants, real log and complex digamma at 180 bits. As a check, the massless conformal limit is $H^4/(960\pi^2)$. Its nonzero Einstein root $H/M=\pi\sqrt{2880}=168.596$ lies far above the assumed gravitational scale. Adding a finite past smooth preparation of the conformal field adds positive radiation proportional to $a^{-4}$ for nonzero occupation. A constant vacuum source cannot support exactly constant H with this extra term at all times.

Take $M=2.435\times10^{18}$ GeV and hold the extra cosmological term at zero. The Einstein target is $3M^2H^2$. At $H=6\times10^9$ GeV and $k=7.5\times10^{-25}$ m, $m=\sqrt6\,\hbar c/k=6.44467\times10^8$ GeV. For $\xi=1/6$ the source is $1.22182\times10^{35}$ GeV⁴, and for $1/2$ it is $-1.58167\times10^{37}$ GeV⁴. See below for the signed comparison. An inflaton, bare source or other field would change the question. Failure of the scalar to drive inflation by itself does not refute its use as a spectator.

**What survives subtraction?** In this background the standard finite ambiguity contains a constant and an $H^2$ term. The variations of the quadratic local curvature invariants vanish on constant-curvature four-dimensional spacetime. See the [semiclassical equation and renormalization constants](https://arxiv.org/abs/2206.07774). Hold mass fixed and compare three hypothetical geometries with squared expansion rates $h,2h,3h$. The difference $\rho(3h)-2\rho(2h)+\rho(h)$ removes both terms, including a change of constant logarithmic scale in the displayed prescription. At the midpoint the results divided by $3M^2 h$ are $+4.27090\times10^{-22}$ and $-5.07609\times10^{-20}$. All twelve intervals across the six cases exclude zero. Two counterterms may force two matches, while exact Einstein closure fails on a third in this restricted class. These are different supplied spacetimes, not an evolutionary solution. Higher operators change this test. The [earlier mixed determinant](../LAW-0341/matter.md) retains $-3\log Q/(2\pi^2 A k^4)$ before renormalization. Taking a finite part of a single scalar does not cancel the full tower logarithm or predict the vacuum constant.

## Does the order operator see the proposed curvature?

Use the minimal four-layer Benincasa–Dowker mean on unity. Its continuum target is $-R/2$. The dimensionless ratio $b(q)$, with $q=Hk$ in natural units, is derived from the exact flat-patch interval geometry in the [second evaluator](patch.md). For a past event at proper timelike distance τ set $z=\cosh(H\tau)$, $x=\log[(1+z)/2]$ and $y=4\pi(x+e^{-x}-1)/(3q^4)$. The volume measure per dx in H units is g in that derivation. Then
$$
 J[P]=q^{-4}\int_0^\infty g(x)e^{-y}P(y)\,dx,\quad
 P=1-9y+8y^2-4y^3/3,\quad
 b(q)=c_q(1-J[P]),\quad c_q=\frac4{6\sqrt6 q^2}.
$$
For large q subtract $(4\pi/3)(1-e^{-x})$ from g. This integrates to zero against the layer weight by changing variables to y. The nonnegative remainder has integral below $10\pi/3$, by the tighter independent bound $3\pi$. Thus $|J[P]|\le35(10\pi/3)/q^4$. The code uses an even looser $8\pi$ measure bound on the row alone. This controls the mean, with no claim about fluctuations on a particular order.

**A constructive action test.** Define the local metric surrogate $f(R)=R b(k\sqrt{R/12})$ for positive R, using the above mean as an action density. In $M^2\int\sqrt{-g}f/2$ vary the metric, keeping k fixed. The constant-curvature field equation requires $\rho/(3M^2H^2)=2b-f'$. Here $f'=b+qb'/2=2c_qJ[Q]$ with $Q=(1-y)P+yP'$. Differentiation under the integral is justified locally for $q>0$ by exponential decay at large x. Since $e^{-y}|Q|\le198$, we have
$$
 2b-f'\ \ge\ 2c_q\left(1-\frac{233\cdot10\pi}{3q^4}\right)>0\quad(q\ge8).
$$
Arb verifies a lower bound above $10^{-4}$ at the five tested large q values. Their individual field fractions are below $10^{-16}$ in absolute value. Positive $f'$ alone would not establish full perturbative stability. The surrogate is a choice of extension from a one-parameter family of action densities. A causal nonlocal metric variation, boundaries and perturbations are not fixed by the row.

|Benchmark|q|Mean b|Local action target|Scalar fraction at 1/6|Scalar fraction at 1/2|
|---|---:|---:|---:|---:|---:|
|1 × 10⁻²⁵ m|3.041|.02728|.05108|−9.79e−23|−1.47e−20|
|7 × 10⁻²⁵ m|21.284|.000601|.001201|+1.88e−22|−2.46e−20|
|7.5 × 10⁻²⁵ m|22.805|.000523|.001047|+1.91e−22|−2.47e−20|
|8 × 10⁻²⁵ m|24.325|.000460|.000920|+1.93e−22|−2.48e−20|
|Rounded fit μ=.1|24.495|.000454|.000907|+1.96e−22|−2.50e−20|
|Rounded fit μ=.3|8.165|.004075|.008137|+1.14e−23|−3.08e−21|

The first four use the fixed H above. The last two use B's rounded $(m,H)$ in GeV, $(6.03\times10^8,6.03\times10^9)$ and $(6.72\times10^8,2.24\times10^9)$. The [production replay](relic.md) uses unrounded fits. All six miss both source targets. The energy closure test conditions on continuum modes even when the local approximation to the order fails. A self-consistent nonlocal stress tensor remains to be derived.

**Numerical limitations.** A first tail subtraction used twice the required asymptote and failed the cutoff check. The corrected row agrees with a separate two-dimensional integral at every displayed point. At q=.001 the double-precision control still fails through cancellation, with apparent b=1.02555 and a derivative check off by 55.7. The [44-digit recomputation](precise.log) uses $x=q^2t$ without subtraction through t=25. It gives b=.999954, .997189 and .892403 at q=.001,.01,.1 with derivative residual below $1.1\times10^{-12}$. The first two pass the 1% row criterion. The figure uses these corrected values. These quadratures are numerical, distinct from the certified stress and inequalities.

## Can the same operator have both ξ values?

The gravitational row on a constant scalar can define $-2B1$ as a curvature estimator. At small q add $+R/3$ to the matter wave operator $B\simeq\Box-R/2$ to obtain $\Box-R/6$. This uses the same row data and a **different** matter term. In a covariant action vary that same matter term for the stress, including its curvature variation. Using a scalar action with ξ=1/2 while propagating its field with ξ=1/6 leaves a nonzero Euler–Lagrange residual proportional to $R\phi/3$. Diffeomorphism invariance makes the stress divergence proportional to this residual times the field gradient. A separate pure-gravity action is consistent with either scalar coupling. No unique ξ has been selected.

Two calibrated curvatures at fixed mass distinguish the mode shifts $m^2+\xi R$ by their slope, using the [prior static protocol](../LAW-0344/bridge.md) with the [new spectral safeguards](check.md). A single nonzero curvature allows a mass shift. In de Sitter the rescaled squared frequencies differ by $4a^2H^2$ at fixed mass. Both a second background and production across a known smooth transition are useful discriminators. If q is large, the local slope itself must be checked before either inference.
