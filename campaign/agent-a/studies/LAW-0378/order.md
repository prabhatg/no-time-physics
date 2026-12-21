# Three readers of one conserved population

[Design](orderplan.md) · [Exact and interval calculations](order.py) · [Enclosures](order.log) · [Prior pitch challenge](../LAW-0377/filters.md)

**A relative duration and a transverse separation can be read separately from the same event memberships.** At the designed high budget the third reader's overlap is predicted within .00265. Dropping the uniform intensity assumption allows two independent changes in actual geometry while preserving even the complete order and every mark. Both statements are conditional. No spacetime measurements were made.

## Preparation, clocks and rulers

Use three stationary readers in flat 3+1 dimensions, in order A,B,C on a line, B at the midpoint, adjacent gap D. They close simultaneously at proper time T from a common preparation plane. The generator receives a preferred rest frame, the plane, simultaneous stops, spatial alignment, equal gaps, a fixed dimension, flat geometry and a signal cone with speed one. A cell belongs to a reader's set when its event is in the reader's causal past above the plane. The observer sees identified memberships and signs, with no event coordinates or clock stamps. It is given the layout class. C is hidden until the A,B prediction has been fixed. This is a flag for causal precedence, not a measurement of optical intensity. A physical ID broadcast would require encoding, propagation to all relevant readers, storage, suppression of spurious duplicates and a later common comparison. Neither efficiency nor bandwidth is derived. The order of processing does not matter.

Prepare M independent uniform event locations in a spatial ball of radius 2 about B through times 0 to 1.25. The full spacetime box has volume $40\pi/3$. Take the four settings $T=1,1.04$ and $D=.5,.525$ in all combinations. All truncated cones fit. Uniformly permute a fixed half-positive and half-negative sign list independent of location. The complete sign sum is zero. This conditioning models a fixed global resource, with no construction of a locally conserved stress current. Spacelike readers can share ancestors. Reading one sign twice does not transfer twice its charge.

At lookback r a single slice is a ball of radius r. The intersection with another equal ball at distance d consists of two caps of height $r-d/2$. Its fraction of one ball is $H(d/r)=1-3d/(4r)+d^3/(16r^3)$ for $d<2r$, zero otherwise. Integrating over depth gives single volume $\pi T^4/3$ and intersection fraction
$$
F(s)=1-s+s^3/4-s^4/16=(1-s/2)^3(1+s/2),\qquad s=d/T\in[0,2].
$$
The derivative is $-(s-2)^2(s+1)/4$. Fractions at or beyond disjointness cannot distinguish distances. Every point shared by the outer readers also belongs to B by convexity, so AC is the triple intersection. With $p=T^4/40$, $s=D/T$ and N denoting recorded counts, read
$$
\widehat{T/T_0}=(N_A/N_{A0})^{1/4},\qquad
\hat s=F^{-1}(N_{AB}/N_A),\qquad
\widehat{D/D_0}=\widehat{T/T_0}\,\hat s/\hat s_0 .
$$
A common baseline count scale cancels. Recovery of D uses the duration reading to remove depth dependence and does not assume the duration unchanged. Predict $N_{AC}/N_A$ by $F(2\hat s)$ with F zero beyond 2. A duration-only change increases overlap while a width-only change decreases it. No inference determines an SI scale.

|Duration ratio|Width ratio|AB fraction|Predicted AC fraction|Variance of outer signed difference per cell|
|---:|---:|---:|---:|---:|
|1|1|.527344|.187500|.040625|
|1|1.05|.506428|.163437|.041828|
|1.04|1|.543673|.207285|.046368|
|1.04|1.05|.523294|.182727|.047805|

For signed sums $Q_A,Q_C$, averaging over the joint locations and marks gives $\mathrm{Cov}(Q_A,Q_C)=M[pF(2s)-p^2]$. The subtraction comes from exact sign balance. Conditional on any fixed balanced sign list, the contributions to $Q_A-Q_C$ are independent with probabilities $v/2,1-v,v/2$ for $-1,0,+1$ where $v=2p(1-F(2s))$. This law is identical for every such list. The variance and fourth cumulant are therefore $Mv$ and $M(v-3v^2)$. This is a forecast over fresh preparations. The count guarantee below does not cover a sample cumulant estimator. The intersections are neither equal independent bins nor exchangeable under all permutations of A,B,C.

## Finite budgets

For each of A, AB, AC counts with marginal probability b, the chance of more than e relative count error is bounded by $2\exp[-Mb e^2/(2+2e/3)]$ by the binomial Bernstein bounds. Sum the bounds without assuming count independence. Any silence, zero denominator or failed preparation is a failure, with no extra device failures modeled. On the good event set $k=(1+e)/(1-e)$. A count ratio is between $1/k$ and k times its expected-count ratio. Invert AB bounds by rational bisection, propagate the duration error $k^{1/4}$ and evaluate both endpoints of each predicted AC fraction. At $M=1.6\times10^9$ per setting and $e=.0015$, the duration classes lie below 1.001 or above 1.039, and the gap classes below 1.009 or above 1.041. The maximum difference between forecast and observed AC fraction is below .00265. With the two feasible sampling challenges below included in the union, the tail bound is below .00430. At M=16,000 the primary bound exceeds one and is useless. These analytical bounds have no Monte Carlo error. Correlated losses, intensity drift, inaccurate tips and unknown reporting probabilities need additional budgets.

## Changing the temporal law

A,B membership for each event is completely specified by the three probabilities p,p and $pF(s)$. Matching them reproduces all A,B flags, unique IDs and assigned signs in distribution. The following slice alternatives do not preserve the entire order of earlier events.

1. **Failed planned rival.** Use two spatially uniform emission slices at lookbacks T and cT, plus a third after the tips. Let $w=[F(s)-H(s/c)]/[H(s)-H(s/c)]$. The required absolute slice probabilities are $pw/(T/2)^3$ and $p(1-w)/(cT/2)^3$. The proposed shallow lookback $D/3$ requires total probability above six in all four cases. It fails normalization.
2. **Exploratory repair.** Use $c=.4$ instead. Both probabilities are positive and the sum is below .926. This rival retunes weights per setting. Its AC fraction $wH(2s)+(1-w)H(2s/c)$ is higher, with forecast residual above .046 even after the finite guard. The planned .01 precision separates this particular repair.
3. **One common alternative for all four settings, exploratory.** Replace the uniform source law over coordinate times $[0,a]$, $a=59/80$, by the same mass at $0,a/2,a$ with weights $1,4,1$ divided by six. Leave later times untouched. For all calibrations $T-D/2\ge a$, so the single and AB volumes per slice are polynomials of degree at most three across this interval. Simpson's quadrature preserves their integrals exactly. The AC cutoff lies inside the interval. Its overlap shifts by −.00354 to −.00400, too little for the .01 test. A post-score design using $M=6.4\times10^9$ and $e=.00075$ has uniform-model absolute errors below .00133 and this rival's deficits above .00245. An absolute cut of .002 would separate them on the good event. The tail bound is below .00430 for this design as well.

An ideal continuum of chords offers a stronger control. Let $K(d)=\int_{d/2}^T(r^3-3dr^2/4+d^3/16)\,d\mu(r)$ for an unknown nonnegative time profile in a spatially uniform medium. The integrand and its first d derivative vanish at the boundary. Consequently $8K''(d)/(3d)=\mu((d/2,T])$ for $0<d<2T$ away from atoms, with one-sided limits at atoms. Curvature of the overlap curve recovers cumulative intensity in these coordinates. This needs calibrated relative displacements, controllable angular acceptance and precise derivatives. It cannot separate intensity from geometry below.

## An exact joint rival

Keep the reference setting fixed. In a test block let $u=\eta/T$ be the supplied conformal coordinate, and multiply the flat metric by $\Omega(u)^2$ with
$$
\Omega(u)=1+6t u(1-u)+d u(3u-2),
\qquad t\in\{0,.04\},\quad d\in\{0,.05\}.
$$
On $[0,1]$ this is at least $1-d/3>0$. Continue positively beyond the tips. Comoving readers measure duration multiplied by $\int_0^1\Omega\,du=1+t$ and final proper gap multiplied by $\Omega(1)=1+d$. Vary either alone or both. All order relations are identical. Set density per proper four-volume proportional to $\Omega^{-4}$, retain the coordinate distribution, signs and cell identities, and every count and overlap survives too. If a stop is imposed by a fixed known number of proper oscillations rather than a marked closing surface, that adds a standard and can invalidate this construction. The changed expansion and compensation have no demonstrated shared stress dynamics. A fundamental metric remains compatible. The prior filter test addresses driven complex response, absent here.

[Rideout and Wallden](https://arxiv.org/abs/0811.1178) and [Boguñá and Krioukov, Eqs. 16–29](https://arxiv.org/abs/2401.17376) motivate the overlap approach. The latter uses diamonds with a common lower event. This calculation uses a common lower plane. [0169](../LAW-0169/README.md), [0334](../LAW-0334/README.md) and [0350](../LAW-0350/README.md) already treat shared counts, density and geometry. The specific tests here are the third reader, signed contrast, finite guards and independent proper time and width changes at fixed full records.
