# Flat spacetime · a divergent off-shell trace variation

[Plan](trace-plan.md) · [JavaScript](trace.js) · [Output](trace.log) · [De Sitter insertion](insert.md) · [Earlier fixed-window local limit](../LAW-0341/conformal.md)

**Obstruction.** At fixed k in Minkowski space, let the endpoints of the mean four-layer action range over a growing slab. Its mixed second variation diverges at least linearly with slab duration for some smooth compact, strictly spacelike-separated conformal probes. This exhaustion cannot give an unrestricted distributional trace Hessian on compact test functions. A bulk Fourier pole calculation needs an additional prescription. The calculation concerns an off-shell variation and does not identify a physical scalar particle.

## Differentiate first

In units k=1 write
$$
 S[q]=\int q(z)\,dz-\int_{y\prec x} q(x)q(y)W\left(\int_{I(y,x)}q(z)\,dz\right)dx\,dy,\qquad
 W(s)=e^{-s}(1-9s+8s^2-4s^3/3).
$$
Here $g=q^{1/2}\eta$ with fixed Minkowski causal cones. A finite spatial box larger than the causal influence region of both probes suffices at each slab thickness. Use $q=1+\epsilon f+\delta g_1$ with nonnegative smooth nonzero test profiles. Every cross pair z,w is spacelike at proper distance $L>3.1$. The endpoint-endpoint and endpoint-interior terms vanish because endpoints of one interval and any interior point are causally related. The diagonal term contributes zero. With $\alpha=\pi/24$ the surviving bilinear kernel is
$$
 S''[f,g_1]=\int f(z)g_1(w)K(z,w)\,dz\,dw,\quad
 K=-\int_{\{y\prec z,w\prec x\}} W''(\alpha\tau^4)\,dx\,dy,\quad
 \tau^2=-(x-y)^2 .
$$
Both insertions are inside the same interval. A logarithmic conformal change multiplies the separated Hessian by 16 for unit perturbations of the logarithmic scale factor. At fixed proper density the distribution of sampled events changes with q.

A rest diamond of duration τ has spatial diameter τ. Thus $\tau\ge L$, $s=\alpha\tau^4>12$ and
$$
 W''(s)=e^{-s}(35-49s+16s^2-4s^3/3)<0 .
$$
The last two terms together are nonpositive and the first two strictly negative. Every contributing diamond has the same sign.

## Transverse boosts

Translate and Lorentz-transform the pair of probes to times zero and positions $\pm L/2$ along the first spatial axis. First restrict the coordinate time difference of the two **endpoints** to $t\le T$ in that frame. Write $d=x-y=(t,u,\mathbf d_\perp)$, so $\tau^2=t^2-u^2-|\mathbf d_\perp|^2$. After integrating the transverse azimuth,
$$
 d^4d=2\pi\tau\,d\tau\,du\,dt,\qquad t\ge\sqrt{\tau^2+u^2}.
$$
For fixed d the four-volume C of allowed translations of the diamond midpoint is the intersection volume of two rest diamonds. In the rest frame of d the insertions have time difference $h=L|u|/\tau$ and spatial separation $D=\sqrt{L^2+h^2}$. C is independent of t. Positive volume requires $\tau>h+D$, equivalent to $|u|<u_*=(\tau^2-L^2)/(2L)$.

Put $A=\tau-h-D>0$. At rest time j the two spatial balls have radii $r_\pm=\tau/2-|j\pm h/2|$. The nonempty slices have lens volume $\pi(r_++r_--D)^2[D^2+2D(r_++r_-)-3(r_+-r_-)^2]/(12D)$, obtained by adding the two spherical cap integrals. Integrate over $0\le |j|<(\tau-D)/2$, splitting at $h/2$. This gives
$$
 C=\frac{\pi A^2}{12D}
 \left[h(3D^2+2DA-h^2)+A(D^2-h^2)+DA^2/2\right].
$$
Hence
$$
 K_T(L)=4\pi\int_L^\infty \tau[-W''(\alpha\tau^4)]d\tau
 \int_0^{u_*} C\, (T-\sqrt{\tau^2+u^2})_+\,du .
$$
Dividing by T and sending it to infinity replaces the last factor divided by T by one. This yields a finite **strictly positive** slope. Integrability follows from $C\le\alpha\tau^4$, polynomial growth of $u_*$ and the exponential decay in proper time. The constant offset is finite as well. Noncompact transverse boosts cause the divergence.

At equal insertion times a slab with endpoints in $[-T,T]$ includes all pairs of duration at most T and only pairs of duration at most 2T. Its K lies between $K_T$ and $K_{2T}$. For compact bumps with a strict spacelike separation margin, the boosts taking each tested pair to equal times are uniformly bounded. The translations taking their midpoint to the origin stay bounded. The slab therefore contains all diamonds used by a rest-frame cutoff $cT$ for a sufficiently small constant $c>0$ and sufficiently large T. A converse inclusion holds with a larger constant. On a compact range of L above 3.1 the slope is continuous and positive by the same integrable bound. Integration over the bumps preserves linear divergence.

## Numerical checks and scope

The [evaluator](trace.js) substitutes $s=\alpha L^4+6x/(1-x)$ and $u=u_*a$ with x,a in [0,1]. Its first log line records the maximum absolute lens error against an independent sliced quadrature at 100 points, $2.14\times10^{-14}$ or below. The remaining lines give L, slopes at quadrature orders 48 and 96, relative change, finite slope from T=32 to 64, relative error and values at T=3,4,5,8,16,32,64. Slopes for L=3.2,3.5,4 are $6.88460\times10^{-7}$, $1.90474\times10^{-9}$ and $1.77430\times10^{-15}$. All slope gates pass and the T=3 response vanishes. The JavaScript computation ran in V8 with a result callback while the shared executor was offline. The file uses a console callback for replay via node trace.js. Last digits can depend on the runtime. This numerical exercise checks the cutoff formula and its slope, without simulating individual orders.

LAW-0341 takes k to zero at fixed compact endpoint tapers. Here the tapers recede at fixed k. At large physical separation compared with k the divergent slope can be exponentially small. Local counterterms vanish on disjoint supports. A changed kernel, different boundary terms or a different limiting procedure each need testing. One cannot infer a ghost, a count of physical scalar poles or a wave speed from the divergent off-shell trace. A retarded observable response and the tensor sector require separate analysis.
