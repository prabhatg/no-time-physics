# One spectrum for decay, strain, coherence and work

[Exchange derivation](exchange.md) · [Independent bath](bath.md) · [Order instruments](order.md) · [Joint calculation](joint.py) · [Joint results](joint.log)

## Cross-check on one hidden population

This exploratory test was motivated by the failed single-mass forecast and the independent qubit test. It is conditional on real canonical exchange, the same clamped modes and gains, a zero-temperature Gaussian ground state, a uniform normalized spatial mode, a known exponential pulse, no subtraction uncertainty and the [4,8] clamped mass band. It uses neither a measured particle decay nor an observed gravity wave.

Set $x=m^2/(m^2+4)\in[u,v]=[4/5,16/17]$. Write $E[h]=\sum_j v_jv_j^t h(x_j)$ with positive matrix weights. In particular $B=E[1], F=E[x]$. Four further readings are governed by just two functions,
$$
 f(x)=\frac{x}{2x-1},\qquad g(x)=\frac{\sqrt{x(1-x)}}2,
 \qquad Y=C(4)=E[f],\quad G=E[g],\quad S=8E[g^2].
$$
The [thermal calculation](bath.md) gives $W=\lambda^2 F_{00}/8$ for pump work and $V=\exp(-\lambda^2 G_{00}/4)$ for relative visibility. Use $\lambda=4$ throughout the shared example. Thus a destructive work measurement can be done on separate equally prepared trials. S is the metric strain derivative below. G here denotes a coherence kernel, not Newton's constant.

Let $h_c$ be the secant of h on [u,v]. Then $U_*=E[f_c]$ is the upper exchange matrix and $G_{\min}=E[g_c]$ is the lower coherence kernel. The curvature ratio is monotone on this band,
$$
 \frac{-g''}{f''}=\frac{(2x-1)^3}{32[x(1-x)]^{3/2}}\in[m_*,M_*]=[.10546875,1.64794921875].
$$
The functions $g+m_*f$ and $g+M_* f$ are respectively concave and convex. Comparing each with its chord and summing positive weights gives
$$
 \boxed{m_*(U_*-Y)\preceq G-G_{\min}\preceq M_*(U_*-Y)},
 \qquad \boxed{S\succeq 8GB^{-1}G}.
$$
The second bound is the block Gram inequality for weights and g times weights. Restrict the inverse to the measured range. A violation by one calibrated state would refute this shared Gaussian exchange mechanism, subject to the stated measurement assumptions.

**Stronger bound after the independent bath review.** The curvature constants suffice to narrow the ideal reference fraction to [.450195,.459055]. The chord constants can be made sharp. Since the slope of $g_c$ is $-7/12$, factor $g^2-g_c^2=(85/144)(x-u)(v-x)$ and cancel the same quadratic in $f_c-f$. For interior x,
$
 \frac{g-g_c}{f_c-f}=\frac{85(2u-1)(2v-1)(2x-1)}{288(g+g_c)} .
$
The numerator increases and the positive denominator decreases. The two endpoint limits **15/64 and 75/128** replace the curvature constants in the secant bound. Arbitrarily near-endpoint masses approach both constants. Use the original curvature bound for Jensen below. This sharpening was developed after inspecting the first score.

**How visibility can constrain a different experiment.** Take a lower confidence limit for V to upper-bound $G_{00}=-\log V/4$. This bounds the 00 entry of $E_*=U_*-Y$ by $\delta=(G_{00}-G_{\min,00})/(15/64)$. Since $0\preceq E_*\preceq W_*=U_*-L_*$,
$$
 |e_0^t E_* w|^2\le\delta\, w^t W_* w.
$$
Set $w=e_2-r e_1$ at the unknown slope r, so that $e_0^tYw=0$. Solve the resulting quadratic inequality for r and intersect it with the [two-matrix result](exchange.md). An analogous constraint from the opposite side uses $\bar x=F_{00}/B_{00}$ and Jensen's inequality for $g+m_*f$,
$$
 (Y-L_*)_{00}\le B_{00}f(\bar x)-L_{*,00}
       +[B_{00}g(\bar x)-G_{00}]/m_* .
$$
Use an upper limit on V here. These are conservative bounds. The separate inequalities need not be jointly sharp.

|Reference experiment|Allowed primary mixed percentage|
|---|---:|
|Exact two matrices|44.3136–46.6518|
|Also V=.5278366276, ideal|45.1653–45.7596|
|Visibility tolerance ±.0001|45.0999–45.8250|
|Visibility tolerance ±.0005|44.9112–46.0139|
|Visibility tolerance ±.002|44.4871–46.4388|
|Withheld decay|45.4418|

Only the two matrices and qubit reading enter the prediction. The generator supplies the illustrative V, so the test is internal and post hoc. The mirror has identical V and work, yet its distinct matrices imply 86.8429–87.0381% at ideal V. For the failed single-mass control, equality $G_{00}=B_{00}g(\bar x)$ forces all modes coupled to the parent to have the same x by strict concavity. Even if orthogonal modes differ, the **entire parent column** is then $Y e_0=f(\bar x)B e_0$. This restores .447358 for perfect calibration. The tiny residual interval in [joint.log](joint.log) includes a numerical pad of $10^{-10}$.

At visibility tolerance .0005, the distribution-free Hoeffding sufficient count for a two-sided 95% interval on independent ±1 readings is **29,511,036**. This assumes an exactly known baseline, no gain drift, known phase and ideal state preparation. It is not a minimum or an experiment proposal at existing sensitivity. The uncertainty in B and F and the drift test below are separate. The ideal joint table does not include them. A warm or squeezed source, frequency-dependent coupling or finite backreaction could defeat the transfer. [Restoring the parent](bath.md) moves the example V to .526424, more than the .0005 tolerance. Distinct calibration and decay preparations must share the same irreducible kernel or be corrected for the difference.

## Applied strain and two loop currents

Apply the static spatial metric $d\ell^2=(1+2\epsilon)dx_1^2+(1-2\epsilon)dx_2^2+dx_3^2$ with a prescribed coordinate modulation $k_1=2$. To linear order the volume is unchanged and $\partial_\epsilon s=8$. Keeping the external profile and local couplings fixed,
$$
 S=8 C'(-4)=2 E[x(1-x)],\qquad
 2[(1-u-v)F+uv B]\preceq S\preceq 2(F-F B^{-1}F).
$$
The lower bound follows from $(x-u)(v-x)\ge0$. The upper follows from positivity of the moment matrix for 1 and x. Endpoint mixtures or diagonalizing $B^{-1/2}FB^{-1/2}$ realize the two limits. Exchange the axes to reverse the derivative. A diagonal wavevector gives zero. [Direct differences](metric.py) check all three and both extremizing spectra.

|Derivative in the reference case|Lower|Held out|Upper|
|---|---:|---:|---:|
|Parent self|.217451|.217547|.227266|
|U(1) normalized phase|.215256|.216967|.227581|
|SU(3) normalized phase|.204836|.206345|.218512|

For a loop holonomy V use the fixed cost $\mathrm{tr}\log[(47{\bf1}-V-V^\dagger)/45]$. Subtract its reference value and divide by the derivative at that point to define the two real source coordinates. The U(1) derivative at π/2 is 2/47. For the SU(3) eigenangles $(0,a,-a)$ it is $\sqrt3/24$ at $a=2\pi/3$. The phase response matrix is conditional on this gain normalization, checked by direct differentiation. As all sources are singlets the link derivatives sum to zero at a vertex with the appropriate parallel transport. The last two columns are calibrated probes. They are not an emergent gauge group, QCD bound states or a computed flux tension.

The applied strain is a background change of the wavelength relative to fixed marks. It has no local curvature and would be a coordinate transformation if sources were transported too. In the minimal covariant Lagrangian each propagating scalar contributes $\partial_\mu Y\partial_\nu Y-g_{\mu\nu}{\cal L}_Y$ with the interaction counted once and any metric dependence of J also varied. Explicit external J supplies work. A closed source needs the pump and supports. [0357's incident oblique wave](../LAW-0357/tt.md) still gives D=.00033117370 and the cost derivatives .000002649 and .000007863. The Weyl completions still permit opposite emitted signs. The leading two-stable-charge relation $\mathcal H=w\mathcal A$ and [finite-frequency cascade](../LAW-0357/infrared.md) remain conditional, with a 1% guarantee only through .185 in that example. No gravitational emission or gain calibration follows from the static S. No new Maxwell, weak, or gravitational constant is fixed.

## Can the instrument set the wavevector?

[Order tests](order.md) give distinct period and radius errors of .503% and .338% at $2^{20}$ counts, yet directly substituting the estimated ratio for the commanded setting exceeds the .0001 absolute operator budget in at least 3,983 of 4,096 examples. A shared error in the physical drive is more structured than arbitrary entry noise.

Exploratory remedy. Assume $s=-4\chi$ with $\chi\in[1-r,1+r]$ known separately and the timelike target fixed. Put $x=m^2/(m^2+4\chi)$. Then $Y=E[\chi x/((1+\chi)x-1)]$. At fixed x the response decreases with χ for positive denominator. The matrix lower bound becomes
$$
 \frac{\chi}{1+\chi}\left[B+B((1+\chi)F-B)^{-1}B\right].
$$
Apply it at the largest χ, where the denominator is positive for the feasible moment data. The upper scalar secant joins values 4/3 and 16/15 at $4/(4+\chi)$ and $16/(16+\chi)$. At fixed x its derivative is $[-64(1-x)/\chi^2-x]/45$, so take the smallest χ. [Implementation](drift.py) also propagates .0001 matrix errors by the same block-square argument. For 5% setting error this gives **.43281–.47661**. At 20% the width .10331 exceeds the original .10 target. [Results](drift.log). The full bound presumes an independent limit on drift and gradient. Phase aliases and transverse wavevectors defeat that premise. The count probabilities are not absolute calibration.

## Hadronic benchmark

The pion vector form factor is a physical illustration of the limits of static information. Charge fixes $F_\pi(0)=1$. In an elastic approximation a phase δ supplies the once-subtracted Omnès factor
$$
 \Omega(s)=\exp\left[\frac{s}{\pi}\int\frac{\delta(t)\,dt}{t(t-s)}\right].
$$
An illustrative phase step to π at $(.775\ {\rm GeV})^2$ gives a simple pole, checked numerically at three spacelike points in [metric.log](metric.log). Its squared charge radius is $6(\hbar c)^2/.775^2=.38897\ {\rm fm}^2$ using $\hbar c=.1973269804$ GeV fm. The joint dispersive analysis of [Colangelo, Hoferichter and Stoffer](https://arxiv.org/abs/1810.00007) reports .429(1)(4) fm². The step approximation undershoots by about 9.3%. A fitted pole mass .738 GeV would simply encode the radius. The measured timelike cut, elastic phase and inelastic corrections are essential. This comparison has no calibrated mapping of our six-channel model to pions.
