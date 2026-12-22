# Which changes of frame can a laboratory see?

[Formal statements](Work.lean) · [Lean output](Work.log) · [Solver checks](checks.py) · [External-response audit](independent.md) · [Likelihood](measurements.md)

Start with the comparison in the [0399 review brief](../../LAW-0399-handoff.md). The two descriptions refer to the **same events**. Set $P=M^2>0$, $a=\xi_m$, $b=\xi_g$, $d=a-b$ and $\psi=\delta\langle\phi^2\rangle$. About the common flat reference use $s=d\psi/(2P)$ and $\tilde g=(1+2s)g$. Work to first order, allowing s to vary. Assume an invertible, consistently transformed description of the apparatus, external sources, preparation and state, including derivative interactions, the measure and any anomaly terms. A state-dependent replacement of a metric in the Einstein equation alone need not be such a description. This distinction is the running-units issue in [Dicke](https://doi.org/10.1103/PhysRev.125.2163) and [Faraoni and Nadeau](https://arxiv.org/abs/gr-qc/0612075).

## Matching the generator of the response

Lengths and local proper periods change by s fractionally. The determinant on a k-dimensional non-null element changes its square root by ks. Put $I=\int_B\psi$, $E=\int_{\partial B}\psi$. Compare a common embedding, cancelling any shared surface displacement. Then

$$
\tilde V=V+3dI/(2P),\quad \tilde A=A+dE/P,\qquad
P\tilde A-aE=PA-bE .
$$

Thus fixing the changed volume in the original variables equals fixing ordinary volume in the rescaled variables. A physical independent constraint fixing V in the first variables need not fix the same set of variations. The last equality is for the Wald variation divided by $2\pi$. With $H_{\mu\nu}=(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\psi$ in four dimensions, the conformal linearized Einstein tensor changes by $dH/P$ and the flat improvement by $dH$. The difference $T-PG$ is unchanged component by component. The added divergence vanishes by commutation of ordinary derivatives. This is the change in the linearized source assignment here. A complete action also transforms detector masses and kinetic and interaction terms. These stipulated kinematic laws are the inputs to Lean **frame**, which verifies the three cancellations. It does not formalize quantum gravity.

## All accessible ratios in the stated measurement class

For a positive element x and standard u, the first variation of a count is $(u\,dx-x\,du)/u^2$. The metric variation gives $dx=sx$ for a magnitude of nonzero proper separation (**scale**). A running standard gives $du=su$, or equivalently a frequency changes by $-s\nu$. Hence both a clock count $\int \nu\,d\tau$ and a ruler count $\int dl/u$ stay fixed pointwise, including on different paths. A volume count uses 3s for both arguments. **common** and **records** prove this for arbitrary finite sampling, arbitrary local scale functions and every readout of the resulting first-order count vector. That includes any defined ratio. The physical use is for nonsingular standards, nonzero denominators and regular postprocessing, or literal functions of truncated records. The integral argument assumes convergent integrals. A discontinuous threshold exactly at the cut can depend on higher-order terms. Bare endpoint proper times without transformed clocks fall outside the claim. Gauge phase also survives since inverse local potential units cancel line units at fixed charge.

**Minimal break.** Hold the source variation z and standards fixed operationally, and let standard i acquire the extra fractional response $q_i z$. One nonzero differential coefficient $q_A-q_B$ suffices with nonzero excitation. A common response can be absorbed into the reference. **split** proves the nonzero-element criterion, **eta** the differential-acceleration criterion with nonsingular denominator. Transition sensitivities, inertial-mass sensitivities and static correlation lengths are separate unless a matter law relates them. Equivalence of universally transformed variables says nothing about whether an added universal dynamical force changes light deflection, expansion or orbital motion. See the [two-standard counterexample](lab.md).

## What is left of conformal matching?

The earlier [strict balance](../LAW-0399/gravity.md) assumes a free massless scalar in four dimensions, the completed conformal ball algebra, ordinary proper three-volume independently fixed in the chosen matter frame, the corresponding Wald term, an independently specified Einstein source, no competing scalar response and variations separating each scalar square. The residual $3(a-b)I/R$ must then vanish. One nonzero I per independent direction forces $b=a=1/6$. Dropping the volume premise restores the family above.

For the massive test the [necessary separated-point condition](../LAW-0399/gravity.md) is $\xi=1/6+(ms/12)K_0(ms)/K_1(ms)$, with s here the **separation**. The correction tends to zero as $O((ms)^2|\log(ms)|)$ but is .0583 at ms=1. The clean extrapolation is a **short-distance matching condition**. Applying it to the Higgs requires a justified interacting UV match and a fixed matter frame. In [0174's](../LAW-0174/cut/higgs/) one-loop approximation the beta equation is homogeneous in $\xi-1/6$. Integration multiplies that difference by an exponential, so zero remains zero (**runFixed**). No all-orders or threshold guarantee follows.

## Regulator check

For the covariant proper-time prescription of [0173](../LAW-0173/induction.md) with no bare term and common massless cutoff, write $x=M\ell$. The share is $W/(24\pi x^2)$, with $W=\sum_s(1-6\xi_s)+n_W-4n_V$ including ghosts. A running unit changes M and ℓ inversely, leaving x fixed. Choosing a physically different cutoff changes x. The field list controls the **sign and relative shares**. The regulator controls the conversion to an absolute share.

|Inventory|W|Percent at x=1|Required inverse-length multiplier|
|---|---:|---:|---:|
|SM minimal|1|1.32629|8.6832|
|SM conformal|−3|−3.97887|Impossible by positive rescaling|
|MSSM conformal|13|17.24179|2.40829|
|Nearby integers|75, 76|99.47184, 100.79813|No exact hit at x=1|

[Arb](fall.py) encloses $75<24\pi<76$. [Z3](checks.log) excludes any integer there and checks the scale condition. This integer argument presumes discrete weights. General scalar couplings, masses, counterterms and smooth regulator choices relax it. The [sharp-limit column](../LAW-0399/newton.md) gives a separate factor $\sqrt2$ at matched mode count (MSSM 24.384%). The truncated order contact experiment has a different normalization again. Never add these estimates. No independently fixed cutoff, no absolute score for G.
