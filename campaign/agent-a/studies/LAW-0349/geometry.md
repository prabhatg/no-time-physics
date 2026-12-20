# What an observer can infer from three counts

Use one Poisson process on the entire patch. In signature +−−− take two fixed spacelike receiver tips X,Y, a common preparation O and intervals A=I(O,X), B=I(O,Y). Supply endpoint identities, causal order, unit conversion $c=1$, dimension four, constant physical intensity $\rho$ and the family of geometries. No time stamps, coordinates, directions, redshift, or input separation reach the reader. Divide the three counts by $\nu=\rho\pi/24$. Their means are physical volumes divided by $\alpha=\pi/24$. The same sample restricted to a different root gives different intervals, with identical records wherever the intervals overlap. This alternative is a bulk process, independent of the proposed twistor projections. Compare [causal overlap distance](https://arxiv.org/abs/2401.17376). The technical target here is unequal ages, nonzero curvature and a test of the curvature parameter itself. No priority claim.

## Integrating an unequal pair of diamonds

Use a stereographic chart centered at O with metric $ds^2=(dt^2-d\mathbf r^2)/(1-K\sigma)^2$, $\sigma=t^2-|\mathbf r|^2$, $K=H^2/4\ge0$. A Lorentz transformation puts X,Y in a common plane. With null coordinates $u=t-r_1,v=t+r_1$ let the tips be $(a,b),(c,d)$ where $0<a<c,0<d<b$. Put $x=ab,y=cd,l=ad$. Then $0<l<\min(x,y)$ and require $Kx,Ky<1$.

At $u=ap,v=dq$ put $z=uv-r_\perp^2$. The lower cone imposes $z\ge0$. For the two upper cones one needs
$$
L=\max(0,lq-x(1-p),lp-y(1-q))\le z\le U=lpq .
$$
The Jacobian is $\pi l/2$ in $dp\,dq\,dz$. At $z=lr$, the area below the upper hyperbola in the sense $pq\ge r$ is $1-r+r\log r$. Remove the two regions where either affine lower bound exceeds $lr$. They lie inside this area since $L\le U$. In coordinates $(1-p,1-q)$ their boundaries are $x(1-p)+l(1-q)=l(1-r)$ and $l(1-p)+y(1-q)=l(1-r)$. Joining axis intercepts $(1-r,0),(0,1-r)$ to the intersection $(1-r)l(y-l,x-l)/(xy-l^2)$ gives union area $(1-r)^2W/2$ with $W=l(x+y-2l)/(xy-l^2)$.

Integrate the remaining area against $12l^2(1-Klr)^{-4}dr$. The part at $W=1$ has nth moment before the weight $1/[(n+1)(n+2)^2(n+3)]$. Expand the binomial in $Kl<1$. For the remainder use $\int_0^1(1-r)^2(1-Klr)^{-4}dr=1/[3(1-Kl)]$. The result for the marginal and common volumes is
$$
G_K(x)=\frac{2[-\log(1-Kx)-Kx]}{K^2},\quad
F_K(x,y,l)=G_K(l)+\frac{2l^2(x-l)(y-l)}{(xy-l^2)(1-Kl)} .
$$
Here $G_0(x)=x^2$. The marginal is the coincident-tip limit. Its derivative is $2x/(1-Kx)$. At fixed x,y,
$$
\partial_lF_K=\frac{2l(x-l)(y-l)(3xy-l^2-2Klxy)}
{(xy-l^2)^2(1-Kl)^2}>0.
$$
The last factor in the numerator exceeds $xy-l^2$. Endpoint limits are zero and the smaller marginal. This gives a unique inverse at fixed K for any strictly interior count triple. [Lean](Ports.lean) proves the flat derivative, strict monotonicity and injectivity, and the curved derivative algebra and sign given the marginal derivative. Integration and chart geometry are analytical.

## Two independent instruments

The radial timelike integral yields $\tau=\operatorname{atanh}(\sqrt{Kx})/\sqrt K$. Flat duration is the fourth root of the normalized marginal. For length use the invariant spacelike squared chord and principal distance
$$
Q=\frac{(x-l)(y-l)}{l(1-Kx)(1-Ky)},\qquad
D=\arcsin(\sqrt{KQ})/\sqrt K,\qquad KQ<1.
$$
The flat limits are $Q=(c-a)(b-d)$ and $D=\sqrt Q$. In embedding coordinates the stereographic map has first four components $X/(1-K\sigma)$ and fifth component $(1+K\sigma)/[H(1-K\sigma)]$ with negative fifth norm. Subtract the two embedded points to get Q. The geodesic circle gives $Q=4\sin^2(HD/2)/H^2$. The principal branch restriction is real, as [Z3](gates.log) illustrates. Causal comparability is a separate record. These volume formulas assume local constant curvature. They need no assertion that chain height equals a material clock.

For flat geometry and an ideal count reader, failure means no event in the common or either exclusive region. Its exact success probability is the product of $1-e^{-\nu v}$ over $v=C,A-C,B-C$ using normalized mean volumes. Duration instead only needs a nonempty marginal. Coarse dose can therefore yield usable times without usable lengths. In [8,192 draws](cones.csv) every duration channel passes the frozen RMS and loss gates. At 384 the O-based XY ruler loses 821 readings and its remaining RMS is 37.52%. At 1,536 the same reader loses 85 and RMS is 19.22%. At 6,144 and 24,576 all six length channels pass. At 6,144 the signed root-difference means for XY,XZ,YZ are −.00341, −.00023, +.00023 of true distance. [All channels and quantiles](cones.log). The bounding diamond and uniform density are evaluator inputs. Count fluctuations at a given root are correlated, as are estimates for nested preparations.

## Can the data choose curvature?

In the planar chart $ds^2=(d\eta^2-d\mathbf r^2)/(1-H\eta)^2$ the timelike squared chord from O is $A=[(\eta_X-\eta_O)^2-r_X^2]/[(1-H\eta_X)(1-H\eta_O)]$. Set $x=A/(1+KA)$. The spacelike chord similarly divides the flat squared interval magnitude by the product of endpoint conformal denominators. Generate the mean triples. Independently, [direct](curvature.py) integrates transverse disks in planar slices for the two collinear tips, splitting the axial integration at pairwise sphere switches. All six direct volume checks pass at relative $10^{-8}$. Other holdouts reuse the geometric generation formulas.

Find one H by equating the XY chords read from two triples. With H=.8 used to generate the volumes, the grid scan on [0,1.4] finds one zero at .8. A flat interpretation gives XY lengths .349091 and .341007. The recovered common distance is .365470. The held-out XZ and YZ are .472826 and .441191 at both roots. Proper times to Z are .597925 and .810476. Compare the independent planar proper-time expression $2\operatorname{asinh}(H\sqrt A/2)/H$. These are conditional synthetic closures, not external data.

At flat curvature the effect of changing K can be separated from clock recalibration. Holding all three measured means fixed, $x'=-x^2/3$ at zero, likewise for y. Differentiate F implicitly using $\partial_K F|_0=2l^3/3+l(F_0-l^2)$. Substitution gives
$$
\partial_K\log Q|_0=\tfrac23[x+y-h(l,xy)],\qquad
h(l,v)=l(2v-l^2)/(3v-l^2).
$$
Compare at fixed common flat Q. Then $l_x=l(y-l)/(xy-l^2)\in(0,1)$, $h_l\le2/3$ and $y h_v=y l^3/(3xy-l^2)^2\le1/4$. Thus the slope increases with x by at least $1/18$ and likewise with y. Strictly earlier comparable preparations increase both ages. Their chord difference has a transverse zero in K, giving local identification near flat space. This is one-sided at zero and does not imply a regular estimator of H there.

**Precision cost.** Invert the six nested means into independent categories, common, X only and Y only for the smaller diamond pair and again for added regions. For residual R and category rates v the delta method gives $\operatorname{sd}H\sqrt\nu=\sqrt{\sum v_i(\partial_i R)^2}/|\partial_H R|=57.388$ here. Varying the finite difference step by 100 leaves the displayed coefficient unchanged. At 24,576 the linear approximation is poor. [Exploratory trials](nested.csv) count any missing expected-direction endpoint bracket as a failure, and bisect a bracket without assuming global uniqueness. All 2,048 preparations per dose enter the success fraction. At 24,576 there are 287 missing, conditional relative RMS .3496 and only 25.83% within 15%. At one million the figures are 0, .07371, 95.70%. At one billion they are 0, .00225, 100%. These trials use exact joint Poisson splitting, avoiding huge explicit clouds. The noisy test targets H alone.

## Two different universes can pass

Take the exact decimal normalized triples
$$
(.01,5.76,.0078073320020915394864511226),\qquad
(2.25,2.25,.8050888174769319319637086594).
$$
[Arb](bounds.py) encloses opposite residual signs at the ends of **each** K interval [.014589448741,.014589448743] and [.153369014728,.153369014730]. Monotone inner inversion and continuity give a solution in each. Enclosures over the entire brackets separate the distances, near 1.015136 and 1.187915. Every recovered triple is realizable by choosing the null tips with the solved products. Equal principal separation allows the two ordered tip pairs to be aligned by de Sitter isometries. The ages change in opposite directions, so the roots are incomparable. This matches six means and each separate triple distribution. It makes no claim of equal cross-root covariance or equality of full orders. Reflection-exchanged roots are a simpler continuous degeneracy.

Finally, rescale all lengths and durations by s, density by $s^{-4}$ and H by $s^{-1}$. Even the entire random order agrees. In a fixed chart a flat metric with intensity $\rho(1-H\eta)^{-4}$ also gives the identical order and point process. Independently standardized matter could break this latter ambiguity. A fundamental metric reproducing the full statistics remains allowed.
