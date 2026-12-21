# A clock bound from the entire causal interval

[Plan](protocol.md) · [Extension](extension.md) · [Transfer and records](pulse.py) · [Results](pulse.log) · [Shear and tip attack](optics.py) · [Results](optics.log) · [Force conversion](amplification.log)

Consider a scalar that changes **ratios** of two local standards. Energy in a null gradient focuses the neighboring rays. For fixed proper time between the tips this focusing can *increase* the intervening spacetime volume. Does a measured change in the ratio demand a minimum number of intervening events on average?

## Model and restrictions

Take units $c=\hbar=1$, Einstein action $M^2 R/2$, canonically normalized massless $\phi$, $\sigma=d\phi/M$, and an adiabatic local clock ratio $c_r=\log(f_1/f_2)$ with $|dc_r/d\sigma|\le S$. Assume no other cause of its change and a signal response tied to the same scalar as the static force. Work in the count metric h. The source-free null solution $\phi(u)$ obeys the wave equation for any sufficiently regular profile. The plane wave is

$$
ds_h^2=-2\,du\,dv+dX^T dX-X^T A(u)X\,du^2,\qquad
R_{uu}=\mathrm{tr}\,A\ge (\partial_u\phi/M)^2 .
$$

Here A is symmetric 2 by 2, and any extra null source obeys the null energy condition. Require a causally convex wave region containing the whole diamond, no shortcuts, and a strictly positive Dirichlet form for the transverse motion. One sufficient condition is $\sup\lambda_{\max}(T^2A)<\pi^2$. The exact wave has infinite plane fronts. Ignore apparatus stress and tune away the scalar potential and vacuum curvature on this scale. These are substantive restrictions. For a massive field the exact null ansatz breaks down.

Use central geodesic $X=0,v=u/2$, tips $u=0,T$. Its proper duration is T. Scale coordinates by T, write $t=u/T$, $P=T^2 A$, $K(t)=(\partial_t\phi/M)^2/2$ and $F=24V_h/(\pi T^4)$. Under homogeneous sampling this last quantity compares expected counts in equal-duration diamonds here and in flat space. Individual draws can lie below the bound.

## Finite volume including shear

1. For a future causal path the cost in v is at least half the integral of $|\dot X|^2-X^TPX$. Minimize on either side of a prescribed transverse point x at t with zero outer values. Positivity gives a unique minimizing broken Jacobi curve. Write the sum of the minimum integrals as $x^T H(t)x$. Equivalently $H^{-1}$ is the diagonal of the Dirichlet Green matrix of $-\partial_t^2-P$ by the derivative jump equation. The two null portions with $du=0$ at the tips have zero four-volume.
2. The remaining v thickness is $(1/2-x^THx/2)_+$. The volume density in these coordinates is one. Changing variables to $H^{1/2}x$ and integrating gives $\pi/(4\sqrt{\det H})$. Hence
$$
F=6\int_0^1\frac{dt}{\sqrt{\det H(t)}}.
$$
3. Let $g(s,t)=\min(s,t)[1-\max(s,t)]$, $v_0=t(1-t)$ and $k=\int_0^1 K(s)g(s,t)^2ds$. Use the trial curves $g(s,t)e_i/v_0$ in the two transverse directions. Their kinetic integrals each equal $1/v_0$. Summation and the trace bound give
$$
0<\tfrac12\mathrm{tr}\,H\le (v_0-k)/v_0^2,\qquad
1/\sqrt{\det H}\ge 2/\mathrm{tr}\,H\ge v_0+k.
$$
The final slack in the rational step is $k^2/(v_0-k)$. No simultaneous diagonalization of P at different t is needed.
4. Integrate, using $\int_0^1 g(s,t)^2dt=s^2(1-s)^2/3$. Put $w=t^2(1-t)^2$. Then

$$
F-1\ \ge\ 2\int_0^1 wK\,dt
\ \ge\ \frac{|\Delta c_r|^2}{S^2d^2 I},\qquad
I=\int_{1/4}^{3/4}\frac{dt}{w}=\frac{16}{3}+4\log 3.
$$

The last step uses the **inner** clock values at one quarter and three quarters, absolute continuity and weighted Cauchy–Schwarz. Use the multiplied form when $Sd=0$. This is a continuum derivation. The [Lean checks](Work.lean) cover the scalar algebra, finite Cauchy inequality and final implications. The variational, Einstein and integration steps above are analytic arguments outside Lean.

### An observable consistency test

For an unscreened long-range source use $|\eta|=A_f d^2/(1+B_f d^2)$ with $A_f=2|q_E(q_{\rm Ti}-q_{\rm Pt})|$, $B_f=q_E(q_{\rm Ti}+q_{\rm Pt})$. If the applicable endpoint is e and $A_f>eB_f$, both positive-denominator tests imply

$$
\boxed{|\Delta c_r|^2(A_f-eB_f)\ \le\ S^2eI(F-1)} .
$$

This eliminates the arbitrary normalization d within a specified charge model. For the [baseline](units.md) and ideal mass versus confinement standards, $S=7/9$. An independently established upper limit $F-1\le 10^{-6}$ implies $|\Delta c_r|\le 5.910\,10^{-9}$ at the chosen force endpoint. Conversely a larger lower limit on the inner contrast would defeat this combination. This is a **hypothetical sensitivity**, not a measured causal volume or a bound on the real universe. Account jointly for clock systematics, uncertainty in e, S and composition, density drift and duration bias before applying it. Additional pure shear only increases the derived minimum's slack. Opposite scalar gradients can yield the same focusing.

## Independent calculations and attacks

For $P=K I_2$ with no extra source, the scalar Green diagonal is $D_L D_R/D_{\rm full}$ using unit inward-slope Dirichlet solutions. Vary the Jacobi equation by adding a constant q to K. The Wronskian with the right solution gives $\partial_qD_{\rm full}=-\int D_LD_R\,dt$. Thus $F=-6\partial_q\log D_{\rm full}$ at zero, or six times the **one-component** inverse trace. For constant $K=x^2$,

$$
F=3(1-x\cot x)/x^2=1+x^2/15+O(x^4).
$$

This agrees with the small-diamond Ricci term $T^2R_{00}/30$ at zero scalar curvature. Adding the exact free tail in the Dirichlet spectrum leaves error at most $2x^2/[\pi^4(1-x^2/\pi^2)n^3]$ by summing the residual inverse fourth powers. At x=.6 the 1024-mode discrepancy is $6.88\,10^{-12}$ or less.

* For independent quadrature take Rosen scale B initially one at rest, satisfying $B''=-KB$. Until B vanishes, $dU=dt/B^2$ makes the metric conformally flat. Integrate $6B^2 U(U_1-U)/U_1$ over t. It agrees in all five profiles. The first numerical implementation gave 0.9375 for empty space due to cancellation in the complex-step derivative of sinc near zero. A local power series restored unity. All scores use the corrected implementation.
* In a second calculation propagate 4 by 4 Jacobi matrices from both ends, sum the inward logarithmic derivatives and integrate the ellipse directly. With rotating traceless terms of amplitude 4, the constant .36 case rises from 1.024854 to 1.063070. Pure shear gives 1.034438 even without a clock signal. This numerical stress test uses 16 and 32 Gauss nodes per cell. The general inequality comes from the trial curves.
* Keep the **outer** contrast fixed by putting $\sqrt K=.6/\epsilon$ in the final $\epsilon$ only. For this pulse $D(0)=(1-\epsilon)\cos(.6)+\epsilon\,\mathrm{sinc}(.6)$ with unnormalized sinc. As $\epsilon\to0$, $D'(0)\to-\cos(.6)/6$ where prime here denotes the q derivative. Thus $F\to1$ although exit B remains $\cos(.6)$. The excess is only $2.805\,10^{-7}$ at $\epsilon=10^{-6}$. The positive zero-energy solution B through exit guarantees positivity by the identity $\int(y'^2-Ky^2)=\int B^2[(y/B)']^2$ for Dirichlet y. No post-exit window is used in this attack. The limiting sequence demands unbounded peak stress at fixed T.
* A Maxwell plane wave can carry the same null stress, including profiles with changing sign of the scalar gradient. Geometry alone cannot tell them apart. An independent clock drive can then copy the contrast. Unobserved recording-rate changes also defeat the volume test. The theorem presupposes h measures both proper duration and sampling volume.

## What the two readers see

The central reader sums $(N_i/N_{\rm ref})^{1/4}$ on short intervals. The scalar clock provides **only** the five contrast tags. Differential readings divided by estimated quarter fractions, $\sqrt 2 S d$, recover the piecewise signed profile for an exactly linear response. The full-diamond count and transverse returns are withheld. The volume prediction is tested against $N_{\rm full}/(N_{\rm ref}\hat T^4)$, in reference units. This tests consistency across channels after the pulse. It assumes the chosen four-cell profile class and known d. Continuous arbitrary profiles cannot be inferred from five marks. Coarse inner timing errors would have to enter an actual bound.

For the independent length test use separated geodesic markers at constant Rosen coordinates before, during and after the wave. In a flat coasting window of duration a, B is linear. The cross interval has squared duration $a^2-B_i B_f\ell^2$ by integrating $B^{-2}$ along the transverse geodesic. Consequently $\sqrt{(\sqrt{N_{\rm auto}}-\sqrt{N_{\rm cross}})/\sqrt{N_{\rm ref}}}$ measures $\ell\sqrt{B_iB_f}$ in reference units. The ratio cancels both the reference and unknown initial separation. This is an effective two-endpoint width. The instantaneous exit width is a separate model quantity. Timed endpoints and parallel initial frame are provided. Material probes with scalar force require compensation or separate trajectories. Use test bodies with negligible backreaction.

|Signed profile by half|F|Exit B|Post/pre effective width|Full signed log contrast|
|---|---:|---:|---:|---:|
|0, 0|1|1|1|0|
|.6, .6|1.024854|.825336|.781841|6.600 × 10⁻⁷|
|.6, −.6|1.024854|.825336|.781841|0|
|.9, .2|1.029773|.700540|.647604|6.050 × 10⁻⁷|
|.2, .9|1.029773|.886299|.833808|6.050 × 10⁻⁷|

Reversal is unitary conjugation on the Dirichlet operator. Initial parallel transport distinguishes the two directions. For constant .6 the **inner** contrast is half the tabulated full signal. Even this small clock signal uses a total scalar excursion $0.849 M$. Local curvature can be made small by extending T. This does not give a laboratory source.

At $10^{14}$ mean events per reference interval per color and 32 subdivisions, all 2048 trials in each of five profiles pass each of six criteria. The simultaneous one-sided 95% binomial lower bound for each rate is $(.05/30)^{1/2048}=.996881$ under independent repetitions. The six scores are duration, predicted F and width versus truth, width read independently, full count normalized using true duration as a diagnostic, and the held-out count versus the complete forecast. At $10^8$ and 32 subdivisions just 486–523 durations and 607–650 complete counts pass per 2048. Refinement costs events as the fourth power. Retain every failure. Trials sample independent Poisson interval totals conditional on geometry, as realizable with separate colors. They neither reconstruct a general order from scratch nor count an experimental dataset.
