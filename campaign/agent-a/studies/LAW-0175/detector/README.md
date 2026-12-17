# Can overlapping records recover a signed gravitational wave?

**VERIFIED conditional result.** In the prescribed plane geometry, varying the arm separation on a common diamond gives an invertible integral transform of the two shear profiles at linear order. One arm ratio can be blind while another changes sign. Even four arm ratios leave a measurable tidal ambiguity for general profiles. **UNRESOLVED** whether matter produces any of these waves. A classical metric model with the same sampled geometry gives the same counts.

## Data and observer

**CONDITIONAL.** Retain the comoving marks and axes of [LAW-0174](../../LAW-0174/distance.md). In null coordinates $u=t-z,\ v=t+z$ take
$$ds^2=-du\,dv+d\mathbf x^T(I+H(u))d\mathbf x,\qquad
H=\begin{pmatrix} h_+ & h_\times\\ h_\times & -h_+\end{pmatrix}.$$
Keep first order in arbitrary smooth $h_+,h_\times$. The trace-free perturbation depends only on u, and each profile solves the linear vacuum wave equation. Take central tips at $t=\pm1$ and paired screen marks at $u=v=0$, $\mathbf x=\pm a(\cos\theta,\sin\theta)$, $0<a<1$. The continuous metric, the reference marked separations and orientations, alignment to propagation, and a complete sampled diamond are supplied. Distinct background events are noiselessly classified by their order. All launches enter the denominator, even if neither arm includes them. One preparation gives an event-count estimator. The following means require an ensemble or continuum limit.

Let $f_\theta$ be the fraction of **all** background events to the common future of the two marks. Use flat $F(a)=(1-a)^4(1+2a)/8$ from the predecessor and define
$$G_\theta(a)=\frac{2(f_\theta-f_{\theta+\pi/2})}{aF'(a)}.$$
At zero wave $f_\theta=F(a)/2$. The past record probes the reflected profile $H(-u)$. The contrast is finite even when a sample leaves the range of the nonlinear inverse. No count clipping or postselection. Measuring only after the upper tip is permitted for inference, not as input to a launch.

**VERIFIED angular channel.** By linearity, rotations and reflection about the arm, the trace-free response uses
$$h(u)=h_+(u)\cos(2\theta)+h_\times(u)\sin(2\theta).$$
The reflection-odd off-diagonal perturbation integrates to zero for the x arm. An isotropic transverse disturbance is common to orthogonal arms and cancels. Thus $\theta=0,\pi/4$ isolate the two signed channels. This removes an isotropic contaminant, not all anisotropic classical rivals. [Z3 checks](test.log) test the algebra.

## Independent first variation

**VERIFIED calculation.** Rotate to the x arm. Write $L(u)=\int_0^u h(v)dv$, $H_1=L(1)$. Minimization of the null arrival coordinate as in LAW-0174 yields a common-future v width. For $x>0$ its flat value is the positive part of $1-[(x+a)^2+y^2]/u-(x^2+y^2)/(1-u)$. The zero at the boundary removes the moving-boundary term in the first variation. The volume density is unchanged at first order, and by rotational invariance so is total diamond volume $V=2\pi/3$. The factor two from reflecting x cancels the null-coordinate Jacobian 1/2. Hence the first variation of $Vf_0$ integrates
$$-[(x+a)^2-y^2]L/u^2-[x^2-y^2](H_1-L)/(1-u)^2$$
over the positive-width cap at each u. Put $d=a(1-u)$ and $X=x+d$. The cap is $X>d,\ X^2+y^2<u(1-u)(1-a^2)$, nonempty if $u>a^2$. Its first moment is
$$M_1=\int X\,dXdy=\tfrac23[(1-u)(u-a^2)]^{3/2},\qquad
\int(X^2-y^2)dXdy=dM_1$$
by direct integration. The term with L has coefficient $-a M_1/[u^2(1-u)]$. Constant strain gives $G=H_1$ by the constant transverse coordinate change at fixed labels. Subtract this solution. The result is
$$G(a)=H_1-\frac4{\pi F'(a)}
\int_{a^2}^1 (u-a^2)^{3/2}\sqrt{1-u}\,\frac{L(u)-uH_1}{u^2}du.$$

**VERIFIED injectivity on smooth profiles.** At the upper endpoint the integral is $O((1-a^2)^4)$ since $L-uH_1$ vanishes at one. Since $F'$ vanishes cubically, $H_1=\lim_{a\to1}G(a)$. Define
$$D(s)=-\tfrac\pi4 F'(\sqrt{s})[G(\sqrt{s})-H_1],\qquad
g(u)=\sqrt{1-u}\,[L(u)-uH_1]/u^2.$$
Then $D''(s)=\tfrac34\int_s^1 g(u)/\sqrt{u-s}\,du$. Exchanging integrals and using $\int_r^u[(u-s)(s-r)]^{-1/2}ds=\pi$ gives
$$g(r)=-\frac4{3\pi}\frac{d}{dr}\int_r^1\frac{D''(s)}{\sqrt{s-r}}ds,\qquad
h(r)=H_1+\frac{d}{dr}\frac{r^2g(r)}{\sqrt{1-r}}.$$
This holds on the open interval. Reconstructing a tide requires two more derivatives. Small fractions near $a=1$ and high-order derivatives make the inversion ill-conditioned. Uncalibrated constant or linear shear has no linearized tidal curvature. Its recovery here depends on the chosen mark histories.

## What finite measurements see

**VERIFIED numerical.** [Independent script](test.py) integrates the first variation with Jacobi weights at 80 and 160 nodes, rather than differencing the earlier nonlinear decoder. For cosine shear $\cos(\pi q u)$ the first tested zero between q=1 and 2 at a=.4 is **1.930124921414**, confirming the earlier root. At this q:

| a | .2 | .4 | .6 | .8 |
|---|---:|---:|---:|---:|
| Signed gain | .2228743 | 0 | −.1768173 | −.1978638 |

A sine profile at that frequency gives future and past gains of opposite sign and magnitude .6246301 at a=.4. Averaging the two halves would hide that quadrature.

**VERIFIED covariance.** Given N iid background points, the future-channel covariance times N at ratios a,b is
$$C_{ab}=\frac{4[F(\max(a,b))-2p_{ab}]}{aF'(a)bF'(b)}$$
where $p_{ab}$ is the fraction meeting both orthogonal future criteria at a and b. Along a common axis the larger arm's future implies the smaller arm's. To integrate the orthogonal intersection, in each quadrant use polar radius r and angle θ. The v width is the positive part of
$$1-r^2/[u(1-u)]-\max(a^2+2ar\cos\theta,b^2+2br\sin\theta)/u.$$
Integrate r analytically, splitting at the crossing of these two lines when inside the range. The [results](test.log) use 192 and 384 angular and u nodes, with largest C change about $1.2\times10^{-7}$. For an even profile, average the two halves. Their disjoint indicators with zero contrast means have zero cross covariance in the flat limit, giving $C/(2N)$. At a=.4 the full overlap is .02249838199 and standard deviation $1.7812704/\sqrt N$, independently recovering the previous calculation.

**CONDITIONAL sensitivity.** With known even waveform sampled through signed gains R, the minimum variance linear unbiased amplitude estimate has nominal SD $[2NR^TC^{-1}R]^{-1/2}$. An amplitude .01 at three nominal SD costs about 92,400 common points for constant shear, 266,370 for one cycle and 3.66 million at the old null. The number of calibrated arms and orientation are supplied. There is no finite-response detector, loss model or measured strain. For an unknown cubic future profile the noiseless coefficient vector $(1,-2,1/2,3/4)$ is recovered to the printed precision in the derivative test, but the matrix condition number is about 3673. The quadratic coefficient alone has nominal SD $3557/\sqrt N$. This is a local response calculation per unit infinitesimal input.

**VERIFIED exploratory counterexample.** For $h=u^j$ the integral needs only $(J_{j-1}-J_{-1})/(j+1)$, with $J_m=\int_{a^2}^1(u-a^2)^{3/2}\sqrt{1-u}\,u^mdu$. For nonnegative m expand $u=a^2+(1-a^2)t$ and integrate beta moments. For $m=-1$ write $(u-a^2)/u=1-a^2/u$ and substitute a cosine, giving $J_{-1}/\pi=(1-a^2)^2/8-a^2(1-a)^2/2$. The [exact calculation](counter.py) gives the cubic determinant $32882607/7812500000000$. It also constructs an [even polynomial](counter.log) in powers 2 through 10 with **all four mean gains exactly zero** and $h(0)=0,\ h''(0)=2$. Multiplying by a small ε leaves the central screen metric unchanged yet changes $R_{uxux}(0)$ by $-\epsilon$ to first order. At a=.5 the response is −.000336247 times ε. This defeats finite mean reconstruction, not all possible higher-order or multi-arm joint data. A fifth baseline distinguishes this particular rival.

**UNRESOLVED physical interpretation.** The common events allow a tomography experiment conditional on an assumed continuum wave and marked baselines. Consistency between the arm means does not require a quantum mediator, select its action or fix Newton's constant. Test the signed pattern across baselines, interchange past and future, and vary the central positions to challenge the assumptions. [Design](protocol.md), [post-score extension](counter.md) and bash replay.sh use the parent environment.
