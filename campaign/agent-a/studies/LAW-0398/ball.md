# The scalar ball and the source seen by gravity

**The long-distance vacuum selects 1/6 in a specified expansion of its modular operator. It leaves the gravitational coupling free.** The calculation tests three distinct claims. The first is the continuum identity. The second asks how a finite ball reproduces it. The third asks whether the metric source must couple to precisely that operator.

[Continuum derivation, boundary terms and literature](scalar-audit.md) · [Lattice code](ball.py) · [Numerics](ball.log) · [Separate surface fit](surface.log) · [Exact and enclosure checks](checks.log)

## Which experiment would see the difference?

For a massless real scalar in flat 3+1 dimensions, change the action by $-\frac12\int\sqrt{-g}\,\delta\xi_g\,\mathcal R\phi^2$. Every flat-space reduced density matrix on the same ordinary local algebra is unchanged. Varying the metric *before* setting the curvature to zero changes the stress by an improvement. With ball weight $f=(R^2-r^2)/(2R)$, integration by parts gives

$$
\frac{K}{2\pi}=\int_B f T_{00}(\xi_g)+\xi_g\int_{\partial B}\phi^2+
\frac{3(\xi_m-\xi_g)}{R}\int_B\phi^2+\mathrm{constant}.
$$

Casini–Huerta–Myers use the CFT stress tensor. In the completed scalar convention the surface contribution cancels a term from the improvement. Requiring stationarity of the mixed two-point function at separated **interior** points then gives $2d\xi_m=(d-1)/2$ in d spatial dimensions. The exact coherent-state relative entropy gives the same coefficient, including its normalization. See the [independent derivation](scalar-audit.md). The representation with $\xi_g=0$ and a residual bulk term agrees identically with the one with $\xi_g=1/6$ and no residual. Equating the physical stress with the conformal one assumes the physical curved-space extension obeys the extra restriction. A free massless conformal theory coupled Weyl-covariantly would impose it. The Higgs sector and gravity have not been shown to obey that hypothesis.

The half-space question in [0173](../LAW-0173/replica/wave-design.md) has a concrete answer for this apparatus. A smooth Gaussian displacement of boundary amplitude A gives relative entropy per transverse area $\pi A^2/2$ for **both** actions. Dropping the surface term shifts it by $-2\pi\xi_g A^2$. This would even allow negative relative entropy. A conical replica derivative and an ordinary relative entropy are different observables.

## Calculation on a radial lattice

Use unit radial spacing, $\hbar=c=1$, harmonics normalized on the unit sphere, $q_i=r_i\phi_{\ell m}(r_i)$, $r_i=i$, with zero endpoints at 0 and M+1. The ground state comes from $(p^Tp+q^TD_\ell q)/2$ with diagonal $2+\ell(\ell+1)/i^2$ and off diagonal −1. Restrict $X=D_\ell^{-1/2}/2$ and $P=D_\ell^{1/2}/2$ to sites 1 through n **after** forming the powers. The cut lies at $R=n+1/2$. Each mode contributes entropy $(1+u)\ln(1+u)-u\ln u$ with $u=\sqrt{\mathrm{eig}(XP)}-1/2$. Compute the eigenvalues by symmetric congruence and clip negative roundoff only above −2×10⁻¹⁰.

The candidate $K=\pi(p^TFp+q^TVq)$ has $F_i=f(i)$ and

$$
q^TVq=\sum_{i=0}^{n-1} f(i+1/2)(q_{i+1}-q_i)^2+
\sum_{i=1}^n\left[\frac{\ell(\ell+1)}{i^2}F_i+\frac{6\xi_m-1}{R}\right]q_i^2 .
$$

The canonical radial square $(q'-q/r)^2$ adds $f'/r=-1/R$ on integration by parts. The completed improvement contributes $6\xi_m/R$ to V. The midpoint discretization also gives the canonical term exactly by expanding links $i(i+1)f(i+1/2)(q_i/i-q_{i+1}/(i+1))^2$ from 1 through n−1. At zero coefficient the s-wave has null vector $q_i=i$. The trial partition function diverges. This rules out the bare canonical **ansatz** without an extra bulk term, while the minimally coupled physical theory remains admissible.

Let $\omega^2$ be the eigenvalues of $F^{1/2}VF^{1/2}$. Sum the following with degeneracy $2\ell+1$ over 0 through the stated angular cutoff.

$$
D=\pi\,\mathrm{tr}(FP+VX)-\sum_k\ln[2\sinh(\pi\omega_k)]-S,\qquad
\partial_{\xi_m}D=\frac{6\pi}{R}\,\mathrm{tr}(X-X_{\rm trial}).
$$

The derivative has a unique zero in the tested stable interval by the strictly positive thermal covariance of the nonconstant generator. We bracket it on [.06,.4] and difference the score at ±10⁻⁵ for curvature. All rates fixed to the geometric 2π.

|n, M=8n|s wave|through n/4|through n|Curvature through n|Minimum D|D at 1/6|
|---:|---:|---:|---:|---:|---:|---:|
|8|.168068|.167511|.167160|99.70|.015950|.015962|
|16|.168006|.167067|.165438|140.78|.047960|.048066|
|32|.167976|.166775|.163350|191.69|.165464|.166516|
|64|.167961|.166524|.160357|252.44|.615481|.620487|

D is in nats per **whole truncated ball**. The growing number of short-distance modes matters. At n=16 the through-n fit changes from .166065 to .165291 on moving the wall from 4n to 16n. Such differences exceed numerical precision. The through-n sequence moves away from 1/6. Extrapolating that prescription as a universal continuum measurement fails.

### Two independent limits and a boundary challenge

* Removing the outer wall analytically in the s wave gives $X_{ij}=\pi^{-1}\sum_{k=|i-j|}^{i+j-1}(2k+1)^{-1}$ from the sine transform, and $P=DX$ before restriction. The fitted coefficient runs from .166677632 at n=8 to .166666707 at 128. Losses printing as zero are below display resolution.
* On an infinite cubic lattice the centered mixed-covariance test gives $\xi_m=-(j^2-1/4)P_{0j}/(12X_{0j})$ along a lattice axis. The heat kernel is $e^{-6t}I_j(2t)I_0(2t)^2$. Integrate it with $t^{-1/2}/(2\sqrt\pi)$ for X and $-t^{-3/2}/(4\sqrt\pi)$ for off-site P. Log-time quadrature uses $-35<\ln(t/j^2)<15$, large-argument Bessel expansion above 10⁷ and leading analytic upper tail. At j=8,32,64 the estimates are .173842, .167076, .166769. Replacing midpoints by site averages gives .174524, .167116, .166779. Numerical checks, without interval certification.
* Omitting surface compensation at 1/6 subtracts $2\xi_m$ from the last diagonal of the s-wave V. The rank-one positivity test is $2\xi_m(V^{-1})_{nn}<1$. The last-site compliance is a series sum $\sum_{j=0}^{n-1}1/f(j+1/2)=H_{2n}$ by partial fractions. Already $H_{16}>3$. The uncompleted candidate is unstable at every tested n. [checks.py](checks.py) verifies this rationally.
* **Exploratory.** Allow a separate $\zeta q_n^2$ in $K/(2\pi)$ in every angular sector. At n=64 the [joint fit](surface.py) gives (.169999, −.002151), improving D by .028169. Its normalized Hessian cross term is .5433. That small boundary freedom moves the bulk estimate past 1/6. There is no data award for buying this extra coefficient. For m independent copies the optimistic one-extra-parameter BIC hurdle is $m\Delta D>\ln(m)/2$ for each nested extension. Population D alone gives no experimental odds.

## Conditional Newton accounting

For the proper-time regulator in [0173](../LAW-0173/README.md), $W=4(1-6\xi_g)+45-48$. With all four real Higgs components at zero coupling the share of the required inverse Newton coefficient is **+1.326291%**. Setting them all to 1/6 by hand gives W=−3 and **−3.978874%**, a **−5.305165 percentage point** change. This would worsen the sign. The separate truncated contact regulator gives shifts of −.03248737 in $M^2\ell^2$ and −.20412415 in $S\ell^2/A$ per real scalar. These follow from $-2\pi\xi_g hK$ for the entropy with $h=1/(2\pi\sqrt6)$ and K=3. Never combine the two regulators. [Arb checks](checks.py) enclose the conversions at 140 bits. The evidence-supported revision of the original benchmark is **zero**.
