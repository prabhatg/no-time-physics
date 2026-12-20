# Varying the causal cone at fixed four-volume

[Protocol recovery](shear-plan.md) · [Numerical bounds](shear.js) · [Scores](shear.log)

Consider $ds^2=-dt^2+\sum_i e^{2(1+\epsilon d_i)t}dx_i^2$, $d=(1,1,-2)$ in H=1 units. The volume element and trace of expansion are independent of ε. A constant traceless offset in the logarithmic scale factors can be removed by a determinant-one spatial map. Per unit final physical volume, the integrated Einstein curvature increases by $2\epsilon^2(1-e^{-3N})$ over duration N since $R=12+6\epsilon^2$. A term in the trace of extrinsic curvature cancels between the histories.

Let $C=4\pi/3$, $Q=(Hk)^4=36/\mu^4$ and $F_\epsilon(v)$ the physical volume of the earlier spatial slice of the past cone at separation v. In physical coordinates at that slice, a direction n has maximal displacement
$$
 h(n)=\int_0^v e^{-w}\left\|\exp[-\epsilon w\operatorname{diag}(d)]n\right\|dw .
$$
This follows by maximizing velocity projection separately at each time. For the unweighted cone the coefficient of $\epsilon^2$ in F is
$$
 \frac{16\pi} {15} (1-e^{-v})^3 \sum_i d_i^2
 \left(1-\frac{v^2 e^{-v}}{(1-e^{-v})^2}\right).
$$
Indeed the [radial displacement formula](tensor.md) applies with the first two time moments weighted by $e^{-w}$ and radius $1-e^{-v}$. Inserting the two coefficients into the spherical integral of radius cubed divided by three leaves the weighted variance in parentheses. The unweighted pair count increases. The next steps retain all layer weights at finite ε.

## Cone envelopes

Define $L=1-e^{-v}$, $I_i=\int_0^v e^{-(1+\epsilon d_i)w}dw$, and $J_i$ the integral with twice ε. The triangle inequality and Cauchy–Schwarz applied to h give nested ellipsoidal bounds
$$
 A(v)=C\prod I_i\le F_\epsilon(v)\le C L^{3/2}\sqrt{\prod J_i}\le U=\frac C{(1+2\epsilon)\sqrt{1-4\epsilon}}.
$$
Hölder gives $\prod I_i,\prod J_i\ge L^3$. Both envelopes minus $F_0=CL^3$ increase. Differentiate the products and use $\sum I_i'/I_i\ge3e^{-v}/(\prod I_i)^{1/3}$ and its J counterpart. Both derivatives are at least $3Ce^{-v}L^2$. Thus $0\le\Delta F\le U-C$ and for $v\ge5$ also $\Delta F\ge A(5)-F_0(5)$.

## Ordered triples and interval variation

Let I be the integral over ordered endpoint pairs of $W(y)=e^{-y}(1-9y+8y^2-4y^3/3)$, $y=V_{\rm interval}/Q$. In the normalization $-2B1$ the action difference is $-8\Delta I/(\sqrt6\,q^6)$ with $q=Q^{1/4}$. The single-event term cancels. With $b(v)=1-e^{-3(N-v)}$, three times the unweighted pair integral is $P=\int_0^N b(v) F(v)dv$. Three times the integral weighted by **interval volume** is exactly
$$
 T=\int_{v+w\le N}b(v+w)F(v)F(w)\,dv\,dw.
$$
Each event in the interval splits the ordered pair into two successive steps. Homogeneity gives the product, and integration of the latest endpoint gives b. This accounts for the variation of interior events as well as of the outer boundary.

The difference of $P-10T/Q$ is at least $\int_0^N b(v)\Delta F(v)[1-\lambda(N-v)]dv$ where $\lambda=10(U+C)/Q$. This follows by expanding the convolution difference as $\Delta F*(F_\epsilon+F_0)$ and using $b(v+w)\le b(v)$. Put $B=\min(N-5,1/\lambda)$. A lower bound is
$$
 D=[A(5)-F_0(5)](B-\lambda B^2/2-1/3)
 -(U-C)\lambda\max(0,N-1/\lambda)^2/2 .
$$
The $1/3$ bounds the integrated exponential loss.

Every interval lies in the future endpoint's past cone, so $y\le vU/Q<.1$ in the tests. On that range $16y^2\le W-1+10y\le17.5y^2$ by $W''(0)=35$ and $-84\le W'''\le0$. Cauchy gives a lower bound $16T^2/(NUQ^2)$ on three times the perturbed remainder. Initially use 15 in place of 16 and $T\ge(1-e^{-3})A(5)^2(N-11)^2/2$ by requiring both steps to exceed five and their sum to be below $N-1$. The background remainder costs at most $17.5C^3N^3/(2Q^2)$ using $y\le NC/Q$ for one factor and integrating the other via T. Add the gain to D and subtract this cost. This gave 37 positive bounds and three inconclusive ones.

After scoring, refine the background cost by using $y\le vC/Q$ twice, replacing the denominator 2 by 3. Use the coefficient 16 for the gain and $T\ge C^2(N^2/2-4N)$. To see this, lower both cones to $F_0$ and subtract the integrated deficits from the full time triangle. Each cone costs at most $N\int_0^\infty[1-(1-e^{-v})^3]dv=11N/6$ and b costs at most $N/3$. All 40 refined lower bounds on $3\Delta I$ are positive, the smallest exceeding .85.

**Scope.** The full mean action decreases for these finite excursions, opposite the Einstein action. The endpoints differ. Neither a ghost nor a dispersion relation follows. Compact shears at identical boundaries, finite-order fluctuations and matter backreaction are open. The background metric and k are supplied. A metric model with equal records remains possible.

Run **node shear.js**. The replacement evaluator ran under V8. The original environment became inaccessible after the first verification. The displayed inequalities are analytical and the archived sign evaluations are numerical.
