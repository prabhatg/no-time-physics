# Relative motion from shared order records

[Plan after B #765](rapidplan.md) · [Coordinate test and interval evaluator](rapid.py) · [Certified grid and sprinkled samples](rapid.log)

The ratio measures **rapidity magnitude**, conditional on equal proper spans, a common center, constant intensity and correct event matching. It cannot distinguish a boost from its inverse. The overlap method has precedent in [Boguñá and Krioukov](https://doi.org/10.1103/PhysRevD.110.024008), who use intervals sharing a past endpoint to estimate spatial distance. Here the intervals share their center. B already checked two overlaps numerically. This test asks how a finite observer performs, including the case of no shared events.

## Why the shared fraction is exponential

Put $a=|\eta|$, with light speed one. In 1+1 dimensions the first interval is the box $|u|,|v|<T/2$ in null coordinates $u=t+x,v=t-x$. The other interval multiplies one width by $e^a$ and the other by $e^{-a}$. Centering makes the intersection a box with widths T and $T e^{-a}$. The Jacobian 1/2 cancels in the fraction $p=e^{-a}$.

In 3+1 use T=1 and the symmetric frame with boosts ±a/2. In the quarter t,z≥0 along the boost axis, the stricter diamond gives $t+z\le K=e^{-a/2}/2$ and transverse radius squared at most $1/4-t\cosh(a/2)-z\sinh(a/2)+t^2-z^2$. Integrate the transverse disk. The quadratic terms cancel by symmetry on this triangle. Include all four quarters and divide by the diamond four-volume π/24 to obtain $96(K^2/8-e^{a/2}K^3/6)=e^{-a}$. See [0361's separate geometry study](../LAW-0361/geom.md) for endpoint calibration and delay controls. This proof does not extrapolate to arbitrary dimension or curvature.

## What can actually be read?

Condition on N points inside A alone. Test each point for precedence relative to both marked tips of B. K below denotes the number satisfying those two comparisons. It is not necessary to supply coordinates or count points exclusive to B. The denominator is A's count, **not** the union count. Given a homogeneous Poisson process, the conditional A positions are iid uniform, so $K\sim\mathrm{Bin}(N,p)$. Conditioning also on a fixed B total would change the sampling law.

For $K>0$ report $\hat a=\log(N/K)$. For $K=0$ report silence. Assigning +∞ to that outcome makes the unconditional mean infinite whenever a>0 at finite N. Let $q=1-p$, $b_k={N\choose k}p^k q^{N-k}$, $d_k=\log(N/k)-a$. Then
$$
 P_0=q^N,\qquad B=\frac{\sum_{k=1}^N b_k d_k}{1-P_0},\qquad
 \operatorname{Var}(\hat a\mid K>0)=\frac{\sum_{k=1}^N b_k d_k^2}{1-P_0}-B^2 .
$$
For fixed positive p and large N the leading bias and variance are $q/(2Np)$ and $q/(Np)$ by expanding the log. At low exposure even the bias sign can change. Every finite answer is at most ln N.

|N|a|Silence|Conditional bias|Conditional variance|Conditional RMSE|
|---:|---:|---:|---:|---:|---:|
|64|ln 2|<10⁻¹⁰|.008004|.016272|.127812|
|64|3|.038066|.099491|.305417|.561529|
|64|6|.853135|−1.895522|.036547|1.905138|
|1,024|1|<10⁻¹⁰|.000841|.001684|.041044|
|1,024|6|.078757|.065981|.314299|.564493|
|16,384|ln 2|<10⁻¹⁰|.000031|.000061|.007813|
|16,384|3|<10⁻¹⁰|.000583|.001167|.034166|
|16,384|6|<10⁻¹⁰|.012545|.025527|.160263|

Values in the table are rounded. The [full log](rapid.log) gives outward intervals to 10 decimal places for every dose, including the exact null a=0. The 160-bit Arb calculation runs the full recurrence from $b_0$ using $b_k/b_{k-1}=(N-k+1)p/(kq)$, checks total probability encloses one, and handles q=0 separately. No tail truncation or Gaussian approximation enters these bounds. At N=16,384 only a=6 fails the stipulated .05 RMSE and .01 silence gate.

## A bounded alternative

Let $H_j=\sum_{i=1}^j 1/i$, $H_0=0$. Even on silence one can report the saturated value $H_N-H_K$ with a silence flag. The conditional binomial law is still for fixed N. Its expectation including K=0 is $\sum_{j=1}^N q^j/j$. Indeed, adding one Bernoulli draw increments the expected value by $1/(N+1)-pE[1/(K+1)]=q^{N+1}/(N+1)$ by the binomial theorem. Therefore the bias is negative or zero with magnitude bounded by $q^{N+1}/[(N+1)p]$. At N=16,384 and a=6 it falls below $10^{-10}$ and unconditional RMSE is .157716. At N=64 and a=6 the bias remains −1.408762. At N=1,024 and a=6 the unconditional harmonic RMSE .62138 exceeds the log estimator's conditional RMSE .56449, which omits 7.88% of starts. The estimands have different censoring rules. A bounded fixed-dose statistic cannot be unbiased for all a, since its expectation is a polynomial in p. [Inverse binomial sampling](https://pmc.ncbi.nlm.nih.gov/articles/PMC7758077/) offers another log estimator at variable cost. A first shared event costs $e^a$ independent draws on average and may exceed the available host.

## Direct sprinkling and identification failures

For d=2,4 generate 512 independent hosts per dose. By central reflection one may sample $t\ge0$. Draw $b=U^{1/d}/2$, $t=1/2-b$, $r=b V^{1/(d-1)}$ from independent uniforms. This accounts for the temporal cross-section and the spatial radial measure. The axial component z is ±r in 2D and uniform in [−r,r] in 4D. Membership in B is $|t\cosh a-z\sinh a|<1/4+t^2-r^2$ using the invariant interval. The estimator gets only K,N. The same hidden coordinates serve all rapidities within a dose. The smallest two-sided binomial tail among total shared counts and silent-host counts was .03921, above the .0001 rejection threshold. These simulation tails use floating point. At N=64, a=6 the 2D and 4D trials had 449 and 432 silent hosts of 512.

Independent matching efficiency f turns p into fp, exactly simulating an additional rapidity $-\log f$. For example, losing half the matched labels at zero boost looks like a=ln 2. Missing co-centering also matters. In 4D a purely temporal displacement $T(1-2^{-1/4})$ at zero boost gives the same fraction 1/2. Auxiliary marked-tip and coincidence controls are necessary. With known center and collinear axes, a calibrated third axis at signed rapidity b>0 can distinguish $+a$ and $-a$ via their distances $|a-b|$ and $a+b$. This uses an independent orientation standard.

The overlap itself requires shared records and a Lorentzian family of hosts. It infers no absolute interval scale, no event density and no gravitational coupling. The [separate duration and radar test](clock.md) uses a reference transition and additional null paths. A fundamental metric with the same recorded order remains admissible.
