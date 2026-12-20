# A spacelike ruler without a simultaneity tag

[Design frozen before trials](orderplan.md) · [Evaluator](order.py) · [Summary](order.log) · [Every preparation](order.csv) · [Earlier symmetric test](../LAW-0353/ordercheck.md) · [Prior work on causal overlaps](https://arxiv.org/abs/2401.17376)

## Invariant inverse problem

Two spacelike events X,Y lie strictly inside a flat four-dimensional diamond of duration T. For the lower tip O, count the points in each interval OX and OY and in their intersection, dividing by the total host count. Call the fractions F,G,H. Reversing all arrows gives the second set at the upper tip. Only the order relations to the marks are needed. No angular coordinates, equal radii, rest frame or synchronized endpoints enter the inverse.

In the population limit write $A=\sqrt F,\ B=\sqrt G$. These are **squared** proper times in units of $T^2$, since an interval has volume $\pi\tau^4/24$. In the plane through O,X,Y choose future null coordinates in units of T so $X=(a,b)$ and $Y=(c,d)$ with $a<c,\ d<b$. Then $A=ab,\ B=cd$. Define $q=ad$. The invariant spacelike separation divided by T obeys

$$
D^2=(c-a)(b-d)=(A-q)(B-q)/q .
$$

In the common region set the null coordinates equal to $ax,dy$. The available transverse disk has squared radius in host units

$$
q\min\{xy,\ (1-x)(g-y),\ (h-x)(1-y)\},\quad
g=A/q,\quad h=B/q,\quad 0\le x,y\le1.
$$

With Jacobian $q/2$, the common fraction H is $12q^2$ times the integral of the minimum on the unit square. Subtracting $xy$ from all three leaves affine functions $0,g(1-x)-y,h(1-y)-x$. Their meeting point is $(u,v)=(h(g-1),g(h-1))/(gh-1)$. Each negative minimum occupies a triangle adjoining the right or top edge with apex $(u,v)$. The integrated corrections are $-(1-u)/6$ and $-(1-v)/6$. Thus

$$
H(q)=q^2\frac{3AB-2q(A+B)+q^2}{AB-q^2},\qquad
\frac{dH}{dq}=\frac{2q(A-q)(B-q)(3AB-q^2)}{(AB-q^2)^2}>0.
$$

This runs from zero to $\min(F,G)$ on $0<q<\min(A,B)$, with the upper endpoint understood by continuity. Invert once per tip and average the two resulting D estimates. Mark either missing tip as failure. At equal F and G the old symmetric formula follows for the reference geometry. The clock separately counts the interval from the marked center to the upper tip and takes the fourth root of its host fraction. The ruler consumes no clock reading.

## Why both have a square-root statistical rate

At fixed host count n the one-event indicators for the two lower intervals and intersection have second moments

$$
M=\begin{pmatrix}F&H&H\\H&G&H\\H&H&H\end{pmatrix}.
$$

The lower and upper unions are disjoint because X,Y are incomparable. Thus the covariance of the six observed fractions is $(\mathrm{diag}(M_-,M_+)-pp^\top)/n$ with p their population means. For any fixed interior pair apply the derivative of the inverse map to that covariance. The relative RMS to first order is $K/\sqrt n$, where $K^2=\nabla D^\top[\mathrm{diag}(M_-,M_+)-pp^\top]\nabla D/D^2$ for the averaged estimator. The clock has $K=\sqrt{15}/4$. The code independently checks each analytic derivative by finite differences. This rate is pointwise. If a smaller interval has only a few points outside the other interval, its exclusive count can vanish. For an exclusive probability e the exact zero probability is $(1-e)^n$. Such a saturated reading cannot distinguish an almost-null pair from a nested one by counts.

## Outcomes

Each column uses the same frozen 128 hosts per size. Errors use valid readings only. Success requires a reading and absolute relative error at most 15%. Slopes fit log RMS against log n for 4,096, 16,384 and 65,536 points. The 1,024 samples use fresh seeds. All results are synthetic.

|Reading|Target|K|RMS at 1,024|RMS at 65,536|Successes at 65,536|Missing at 65,536|Slope|
|---|---:|---:|---:|---:|---:|---:|---:|
|Clock|.5|.968|2.86%|.342%|128|0|−.528|
|Reference ruler|.2|3.458|11.76%|1.32%|128|0|−.492|
|Boosted|.2|4.857|14.69%|1.78%|128|0|−.537|
|Orthogonal|.09354|11.238|41.12%|4.27%|127|0|−.425|
|Oblique|.27409|3.859|13.04%|1.52%|128|0|−.501|
|Near null|.06245|29.046|No readings|10.48%|87|21|−.674|

The boosted and orthogonal cases have identical individual interval volumes at both tips, but their intersections distinguish them. Reusing the old symmetric estimator gives 80.3% and 250.2% RMS error respectively even at 65,536. The new inverse removes this bias. The orthogonal case misses the prespecified completeness target at 4,096. The near-null case fails both the slope and completeness criteria. At 65,536 it has just 2.71 expected points in each smallest exclusive region. The 95% Wilson interval for its success fraction is .595–.754 versus .971–1 for each perfect row. The frozen exact single-case test rejects at 107 or fewer successes, actual size .0161 and power .9927 at .75. Failing cases do not support a uniform finite-density guarantee. No physical theory is retired by this simulation.

The evaluator supplies a four-dimensional flat metric, conditioning on count, uniform volume sampling, externally selected marked events, and common bounding tips. The coordinates only generate and score the records. A common change of all units is invisible. The inferred quantities are ratios to T in $c=1$ units. A fundamental metric producing the same records remains possible. Dynamical tag selection, inhomogeneous sprinkling and curvature corrections are untested.
