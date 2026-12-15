# Can the metric suppress its own count noise?

**REFUTED in the numerical test.** At unit strength the expansion still misses the 10% target. Allowing the metric to update both the cone and its centering volume gives 31.74% endpoint RMS in the finest run. The same innovations on fixed geometry with linear response give 29.96%. The [LAW-0170 stationary prediction](../../LAW-0170/gravity.md) was 30.20%. These are different initial-value problems. **UNRESOLVED** is the exact continuum endpoint distribution. This is an adversarial rival, separate from the scalar-clock action.

## Causal reveal instead of redrawing the past

**CONDITIONAL.** Set $t=H_* t_{\rm proper}$, $y=H/H_*$ with $H_*$ from LAW-0170. Start at $y(0)=1$, with $y=1$ in a preparatory cap of depth $U=0.7262260397$. Use the same unit compensated count, approximated by Gaussian white noise in physical four-volume. In units of $H_*^{-1}$, for emission time $v$ let
$$
R(v,t)=\int_v^t e^{-\int_v^s y(u)du}\,ds,\qquad
x(t)=H_*^4 V(t)=\frac{4\pi}{3}\int_{t-U}^t R(v,t)^3dv.
$$
The observation frontier grows at $\partial_tR>0$ even in contraction. For arrival time $s$ let $q(v,s)=4\pi R(v,s)^2\partial_s R(v,s)$. Define
$$
Z(t)=\int_{s=-U}^t\int_{\max(-U,t-U)}^s \sqrt{q(v,s)}\,W(ds,dv),\qquad \chi(t)=Z(t)/(3x(t)),
$$
with empty ranges zero and $W$ a standard white Gaussian measure. A shell discovered at $s$ remains until $v+U$. At each step only the unseen annulus has independent noise. This implements an adapted intensity on the central worldline. Conditioning on the whole metric and then drawing a Gaussian with variance $x(t)$ would lose feedback. The enormous reference population motivates the Gaussian limit. **UNRESOLVED** are a convergence theorem for the endogenous Poisson law and a spatially complete source. Homogeneous extension across the patch is still an extra assumption.

**VERIFIED algebra.** In units $3M^2H_*^2$, total energy and pressure are $\rho=y^2$ and $3p=y^2-4(1+\chi)$. The trace equation
$$
y'=2(1+\chi-y^2),\qquad (a^2)''=4(1+\chi)a^2
$$
gives $\rho'+3y(\rho+p)=0$, even across finite pressure steps by continuity of $y$. The compensating radiation-like energy $y^2-1-\chi$ starts at $-\chi(0)$, of either sign. **REFUTED** as positive radiation from an empty bath. **VERIFIED controls.** Zero drive leaves $y=1$. A single global HT offset with positive total vacuum and compatible initial data instead gives $y=\sqrt{1+\chi_0}$, zero temporal noise and no extra radiator. Starting that offset at $y=1$ inserts compensating matter unless the offset was absorbed into $H_*$.

## A continuum obstruction independent of discretization

**CONDITIONAL theorem.** Suppose an adapted regular solution exists up to its first singularity in the Gaussian law. Over $D=1/2$ the probability of singularity or time RMS above 10% exceeds **19.05%**. This bound alone does not exclude 10% ensemble RMS.

**VERIFIED reduction.** Write $\delta=y-1$, $w=1-t/D$ and $E_e$ for regularity with $\|\delta\|_2\le e\sqrt D$ on $[0,D]$. On this event all $R$ and $\partial_sR$ ratios to reference lie between $\exp(\pm De)$ by Cauchy–Schwarz. Write $X(r)=(4\pi/3)\int_0^r(1-e^{-u})^3du$, $X_+=X(U)e^{3De}$. Then $x\le X_+$ and $\|x'\|_2\le6X_+\|\delta\|_2$. Indeed at fixed lag $r$, differentiating $R(t-r,t)$ inserts $\delta(t-r)-\delta(t-r+s)$ inside the lag integral $0\le s\le r$. With zero extension of $\delta$, each translate has norm at most $\|\delta\|_2$. Apply the triangle inequality and the exponential bounds to the derivative of $R^3$.

**VERIFIED integral.** The trace gives $\chi=\delta'/2+2\delta+\delta^2$. Integrating by parts with $\delta(0)=w(D)=0$ gives
$$
A=\int_0^D w Z\,dt
=3\int_0^D x[(2w-w'/2)\delta+w\delta^2]dt-\frac32\int_0^D x'w\delta\,dt,
$$
hence $|A|\le B=3X_+D[e\sqrt{4/3+1/D+1/(4D^2)}+4e^2]$ on $E_e$.

**CONDITIONAL probability step.** Stop at the first budget excess or loss of regularity. By stochastic Fubini, on $E_e$ the integral equals the terminal value of a continuous martingale from $-U$ with integrand $\sqrt q\int_{\max(0,s)}^{\min(D,v+U)}w(t)dt$ for $-U\le v\le s$, empty intervals zero. Its bracket on $E_e$ lies in $[a,b]=V_0\exp(\pm3De)$ in increasing order. The reference bracket from overlap is
$$
V_0=2\int_0^D X(U-r)\left(D/3-r/2+r^3/(6D^2)\right)dr .
$$
By the continuous martingale time-change theorem, extending Brownian motion if necessary, $E_e$ requires a visit to $[-B,B]$ during $[a,b]$. No independence of the stopping clock is assumed. At $a$ the absolute position is $\sqrt a\,|N_1|$. The maximum subsequent excursion opposite its sign has law $\sqrt{b-a}\,|N_2|$ by reflection, with independent standard normals. Thus
$$
P(E_e^c)\ge P\left(\sqrt a\,|N_1|>B+\sqrt{b-a}\,|N_2|\right).
$$

**VERIFIED bounds.** [theorem.py](theorem.py) uses 8192 monotone bracket rectangles, outward endpoints and 80 bins of width 1/16 for $|N_2|$ with the rest discarded. At 10% and 20% the bounds exceed .1905 and .00217. Integrating 30 lower steps gives only .06950 as a lower bound for ensemble RMS of time RMS capped at .3, charging singularity .3. Z3 checks the trace identities and the constant-step transfer invariant. [Full log](theorem.log).

## Numerical challenge

**VERIFIED replay.** Each row uses 4096 histories. The drive is held at each left endpoint, the Riccati evolution solved exactly over the step, conformal distances and time averages integrated by four-node Gauss quadrature. Midpoint emission volumes use $a(v)\int_v^t ds/a(s)$. The control obeys $f'=2\chi_{\rm ref}-4f$, $f(0)=0$. RMS is relative to $y=1$, including the mean shift. Time RMS averages squares over both the interval $[0,U]$ and histories.

| Steps | Emission nodes | Linear RMS | Nonlinear RMS | Time RMS | Turns | Endpoints outside 10% |
|---:|---:|---:|---:|---:|---:|---:|
|8|1|.30888|.34471|.26728|48|3098|
|32|1|.30712|.32581|.26054|44|3029|
|32|3|.30709|.32578|.26051|44|3027|
|128|1|.29955|.31736|.26106|35|3062|

**VERIFIED.** No first zeros of $a^2$ or invalid volumes in these runs. A turn includes any contraction even if followed by recovery. At 128 steps the endpoint mean shift is −.03218, SD .31572 and the RMS capped at unit displacement .31510. Paired 32-step emission quadratures differ by .000966 RMS. Step counts use independent seeds, so differences include sampling error. **UNRESOLVED** are rare collapses and continuum bias. Neither this transient test nor the stationary predecessor fits cosmological data.

**VERIFIED replay instructions.** Run bash replay.sh here using [parent dependencies](../requirements.txt). [Pre-score design](protocol.md), [digest](protocol.sha256), [path generator](simulate.py), [scores and headerless CSV digests](simulate.log). Add --export to the generator for every path including failure flags. Floating-point digests can depend on the platform.
