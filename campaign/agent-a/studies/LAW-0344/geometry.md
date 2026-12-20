# A curvature estimate before a future probe

[Protocol](geometry-plan.md) · [Reader and independent quadrature](geometry.py) · [Trial records](geometry.dat) · [Results](geometry.log)

**Independent gravity audit.** The same three prior echoes can estimate both a clock and a ruler, yet give the wrong sign of the scalar curvature needed at the return. The estimator has a controlled small-diamond limit in a restricted continuum class. Even calibrated aggregate null flux cannot bound curvature in the unrestricted smooth class at fixed spacing.

## One-sided reconstruction

In a spatially flat FLRW metric $a^2(-d\eta^2+d{\bf r}^2)$ place two comoving test rails A and B a comoving distance d apart. Reflect light pulses immediately, three times around the same route. In the evaluator use $x=\eta/d$ with the last reflection at x=0. The successive A tags lie at −5, −3, −1, 1. This arrangement uses neither synchronized clocks nor prescribed values of d, a or physical elapsed time in the reader. It assumes comoving preparation, lossless transfer, ideal turnaround and a constant calibrated physical Poisson four-density ρ. Use the independent volume channel, e.g. the immigrant process of [LAW-0343](../LAW-0343/kernel.md). Retain all sites in each open diamond and assume count information is collected by its end.

Let $W(x)=d^4 a(dx)^4$. Normalize the three consecutive counts by $2\pi\rho/3$, calling the results $v,w,y$. The counts are independent because the diamonds have disjoint interiors. Their means after normalization in chronological order are
$$
2\int_{-1}^{1}(1-|s|)^3 W(k+s)\,ds,\qquad k=-4,-2,0 .
$$
This follows by integrating three-ball volumes on the conformal slices. The averaging kernel has unit integral, mean zero and second moment 1/15. Invert the quadratic fit by
$$
C=(v-2w+y)/8,\quad B=(y-w)/2+2C,\quad A=y-C/15,\qquad P(x)=A+Bx+Cx^2.
$$
With population means this gives W exactly whenever W is quadratic. The last comoving proper duration and the physical rail separation on the last reflection slice are estimated separately by
$$
D=\int_{-1}^1 P(x)^{1/4}dx,\qquad L=P(0)^{1/4}.
$$
The comoving slice is an assumption. For a comoving massive body the first reading measures the proper-time variable of an assumed metric geodesic. The rule does not generate its oscillator frequency.

The correction needed in the [prior curvature comparison](../LAW-0343/bridge.md) at the **final A return** is
$$
Q=\frac{R}{3}=\frac{2a''(\eta)}{a^3}=
\frac{W''(1)}{2 W(1)^{3/2}}-\frac{3 W'(1)^2}{8 W(1)^{5/2}}.
$$
Here W derivatives use x. Replace W by P. The code floors P values at one tenth of the normalized average count with .5 added before normalization, keeping the fitted derivatives. No floor was triggered in the sampled cases. This one-sided estimate can be used at the return or in a later computation. Predicting Q further into the future needs a dynamical model. A 21% overestimate of ρ rescales D,L by .95346 but Q by 1.1 in the unclipped fit. Estimating R permits testing alternate couplings. It does not explain why the coefficient in the matter operator should be 1/2 instead of 1/6, fix G or determine the Weyl tensor.

## Precision and cost

For a smooth positive a with bounded third derivatives of $a^4$ locally, the residual after a quadratic expansion of W on the past stencil is $O(d^7)$, with the same order through two x derivatives. The fixed linear reconstruction reproduces all quadratic terms. Since W scales as $d^4$, the resulting absolute bias in Q is $O(d)$. Near flatness let $M=(2\pi/3)\rho L^4$ be the reference mean per diamond. At a constant background only the linearized error in C enters Q. Independent counting gives
$$
{\rm SD}(Q)\simeq\frac{\sqrt6}{8\sqrt M L^2}.
$$
Thus a narrowing stencil requires $\rho L^8$ large in fixed units for the absolute curvature error to shrink. The stochastic contribution is $O_p(1/(\sqrt{\rho}L^4))$ by the smooth map on normalized positive counts. With a bounded derivative class, balancing the leading noise and one-sided bias suggests $d\sim \rho^{-1/10}$ in fixed reference units. No such balance is uniform over arbitrarily fast histories.

Synthetic scores use 256 independent triples per row and flat mean M=2048. Time and length are relative RMS. Curvature is absolute RMS in inverse squared reference units. Background values here use d=1.

|W|Time|Length|True Q|Population estimate|Q RMS|
|---|---:|---:|---:|---:|---:|
|1|.570%|.550%|0|0|.00672|
|1+.10x|.569%|.555%|−.002955|−.002955|.00355|
|1−.03x²|.575%|.545%|−.03286|−.03286|.01176|
|1+.12x+.04x²|.543%|.536%|.02167|.02167|.00140|
|exp(.1x)|.546%|.533%|.001189|.000181|.00354|
|exp(.4x)|.586%|.581%|.01637|−.00696|.02342|
|Time rival|8.112%|.567%|−13.929|0|13.929|
|Length rival|1.770%|7.551%|−19.704|0|19.703|

The regular length range is .533–.581%. Even the quadratic with negative curvature misses the .01 curvature gate at low density. Increasing M to two million brings that case down to .000349. The steep exponential still gives .02334. For the fixed history $a(\eta)^4=\exp(.4\eta)$ the population error decreases from .02334 at d=1 to .00285 at d=1/32. That last calculation holds the reference mean high to separate the population bias from the empty-cell floor.

The [previous rivals](../LAW-0343/records.md) use $1+.97\sin(2\pi x)$ and $1+.4[\cos(4\pi x)-3/(4\pi^2)]$. The first keeps the length within tolerance while breaking the clock, the other reverses the outcome. Both have exactly the flat three-count law. Their independently normalized direct fluxes 1.18590 and .89579 would expose them.

## Stronger analytical attack after the trial scores

For integer $n>1$, let $f_n=\cos(2\pi n x)-3/(\pi^2 n^2)$ and $W=1+A f_n+B f_1$. Integrating against the diamond kernel gives one at **every integer center** by two integrations by parts. Evenness and periodicity imply that the two direct-cone fluxes from the prior test, in either time direction, equal the flat flux exactly when
$$
g(A,B)=\int_0^1 W(x)^{3/4}dx-W(1)^{1/4}=0.
$$
Indeed the massless conformal kernel gives $2W(1)^{-1/4}\int_0^1(1-x) W(x)^{3/4}dx$, and reflection about 1/2 removes the linear weight. Assume independent Poisson flux channels with calibrated rates, separate from the three bulk counts.

There is an exact root $B_n=O(|A|)$ for all sufficiently small A **uniformly in n**. At zero the derivative with respect to B is $-(1+6/\pi^2)/4<0$. In a common neighborhood $1/2<W<3/2$ all first and second derivatives of g with respect to the two parameters are uniformly bounded since $|f_j|<2$. Hence $g_B$ stays bounded away from zero and $|g(A,0)|\le c|A|$. The intermediate value theorem on $B=\pm C|A|$ for sufficiently large fixed C gives the root.

Set $A=\pm1/n$. Then W tends uniformly to one and both D and L approach their flat values. Yet $W'(1)=0$ and
$$
Q=-2\pi^2(n^2 A+B_n)/W(1)^{3/2}
$$
is unbounded with either sign. Even $A=\pm1/n^2$ keeps second derivatives uniformly bounded while Q approaches a nonzero limit. These smooth rivals preserve every tested aggregate echo, count and flux law at this spacing. They differ in fine structure, so the [full bulk-order theorem](../LAW-0343/geometry.md) is unaffected. A fundamental metric with the same record statistics is admissible. Testing progressively shorter rails at growing density supplies new measurements and costs.

Run **python -B geometry.py > geometry.log**. The raw file lists the three integer counts per trial in table order, first M=2048 then M=2,000,000 for each case, 256 rows each. The log contains approximate 95% delta-method RMS half-widths, empirical 95th absolute errors, individual gate failures and clipping counts. The quadrature targets use the exact profiles separately from the count-based reader.
