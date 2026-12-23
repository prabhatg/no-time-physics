# Does gravitational feedback select a unique geometry?

**Hypothesis H9.** A direction in the matter gradients contributes to curvature through several channels. The response of that same action to curvature defines transport and the tensor-wave cone. Require every stable matter probe on every weak timelike background to remain inside or on that cone. In the class below this forces all channels to have identical kinetic weights. The bold extension, that the construction also fixes what every physical clock and ruler reads, fails.

## A metric from a response

Supply a differentiable four-manifold, a torsion-free connection, scalar fields, boundary data, $M>0$, $V(\phi)>0$, and a time-oriented Lorentzian branch $(-+++)$. Use $c=\hbar=1$. There is no independent input metric. Write

$$
A=M^2 R_{(\mu\nu)}(\Gamma),\qquad B=\sum_i d\phi_i\,d\phi_i^T,\qquad
{\cal L}=V^{-1}\sum_j w_j\sqrt{-\det K_j},\qquad K_j=A-a_j B .
$$

Use a finite positive distribution with $\sum w_j=\sum w_j a_j=1$ and $a_j\ge0$. The gravitational response is

$$
D=2\pi=2\partial_A{\cal L}=V^{-1}\sum_j w_j\sqrt{-\det K_j}\, K_j^{-1}
=\sqrt{-g}\,g^{-1}.
$$

Thus $g_{\mu\nu}=\sqrt{-\det D}\,(D^{-1})_{\mu\nu}$ uniquely for fixed nonsingular Lorentzian $D$. Variation with respect to the connection, integrating by parts, gives

$$
\nabla_\lambda D^{\mu\nu}-\delta_\lambda^{(\mu}\nabla_\sigma D^{\nu)\sigma}=0 .
$$

Contracting sets the divergence to zero. Compatibility with the density gives the Levi-Civita connection in four dimensions. On a regular Legendre branch introduce an auxiliary $A$ and add $\pi:(M^2 R_{\rm sym}-A)$ to the density. Eliminating it gives the Einstein term $\sqrt{-g} M^2 R/2$ and matter pressure $P=({\cal L}-\pi:A)/\sqrt{-g}$. This is the familiar [affine gravity construction](https://arxiv.org/abs/1705.05822). Its use here makes the spin-two cone dynamical. The matter variation sources the metric and the same metric enters the matter equations. Diffeomorphism invariance implies covariant conservation of total matter stress on shell. There is no separate energy source for the feedback.

For $a_j=1$, $A=B+Vg$ and $P=-\mathrm{tr}(g^{-1}B)/2-V$. This recovers Einstein gravity with canonical scalars. No selection of initial conditions, topology, dimension, signature, vacuum energy or absolute scale follows. $V=0$ is singular in this formulation.

## Exact exclusion of a spread in weights

Take only one field rolling and set $X=-g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi/2>0$, $x=X/V$. Freeze field values in the principal symbol. In an orthonormal frame of the responding metric write $A/V=\mathrm{diag}(-u,b,b,b)$. With $r_j=\sqrt{u+2a_jx}$ and $t=E_w r$, the time and spatial components of the momentum equation reduce to

$$
b^{3/2}E_w(1/r)=\sqrt b\,t=1,\qquad b=t^{-2},\qquad E_w(1/r)=t^3 .
$$

For $u>-2x\min a_j$, the last residual strictly decreases from positive infinity to negative infinity. This proves uniqueness on this symmetric branch. Substitution gives $P/V=-(u+b)/2$.

Define normalized weights $\rho_j=w_j/(r_j t^3)$ and $m=E_\rho a$. Stationarity in $A$ leaves just the explicit derivative $P_X=m$. Primes below differentiate in $x$ at fixed fields. Put $h=u'/2$. Then $r'_j=(a_j+h)/r_j$ and

$$
t'/t=t^2(m+h),\qquad
E_\rho[(a+h)/r^2]=-3t^2(m+h).
$$

Use $\sum \rho'_j=0$ to write $m'=\sum (a_j+h)\rho'_j$. Differentiating the weights gives the key identity

$$
\boxed{m'=-E_\rho[(a+h)^2/r^2]-3t^2(m+h)^2.}
$$

Every nonzero spread gives a strictly negative derivative. For the rolling field the spatial and temporal kinetic coefficients are $m$ and $T=m+2xm'$. On a healthy branch $T>0$, so $c_\parallel^2=m/T>1$. An orthogonal scalar perturbation has no first-order variation of $B$, so its coefficients are $S=E_w(ar)/t$ and $m$. Using $E_\rho r^2=1/t^2$ gives

$$
c_\perp^2=S/m=1+2xt^2\,\mathrm{Var}_\rho(a)/m .
$$

Both squared speeds start at $1+2x\,\mathrm{Var}_w(a)+O(x^2)$. The transverse mode here is another scalar. Gravitational waves remain luminal in the Einstein formulation. Arbitrarily weak positive pumps suffice since $T(0)=1$. Thus cone containment forces $a_j=1$ in every channel. This is a **new selection assumption**. A wider characteristic by itself proves neither an instability nor an acausal ultraviolet front. See [Babichev, Mukhanov and Vikman](https://arxiv.org/abs/0708.0561).

For symmetric species matrices $C_j$ with mean identity replacing the scalar weights in $B$, restrict fields and fluctuations to a unit direction $v$. The projected coefficients use $a_j=v^TC_jv$. Even with kinetic mixing, a Rayleigh quotient above one forces some generalized eigenvalue above one for positive temporal kinetic matrix. Testing every $v$ therefore fixes $C_j=I$ by polarization. Testing coordinate axes misses opposite off-diagonal entries.

## How far the claim extends

A nonlinear counterexample is to use $K_j+2\alpha B K_j^{-1}B$ in each determinant. To second order in $Y=g^{-1}B$, stationary elimination gives

$$
P=-V-\tfrac12\mathrm{tr}Y+
\frac{\mathrm{Var}_w(a)}{8V}[(\mathrm{tr}Y)^2-2\mathrm{tr}(Y^2)]
+\frac{\alpha}{V}\mathrm{tr}(Y^2)+O(Y^3/V^2).
$$

Expand about $A=Vg+B$. The linear residual averages to zero, so shifting the stationary point at second order leaves the displayed terms unchanged. The two squared speed slopes become $2\mathrm{Var}-16\alpha$ and $2\mathrm{Var}-8\alpha$. Both are negative for $\alpha>\mathrm{Var}/4$. Thus more general weak-gradient feedback defeats the selection argument. Symmetric stress and uniform motion of an isolated center of energy in flat space hold in these reversible models even when the pump splits characteristics. A wave can exchange momentum with the pump. LAW-0444's center condition concerns the whole system.

Even a curvature coefficient can be redundant. In four dimensions $\sqrt{-\det(F A-K_{ij}d\phi_i d\phi_j^T)}/U$ depends only on $K/F$ and $U/F^2$ for $F>0$. Choices $K=FI$, $U=F^2V$ give identical dynamics for arbitrary positive $F$, including a local $1-\xi\phi^2/M^2$. Varying $F$ alone generally changes physics. Independent curvature and contact terms require independent tests.

## A rolling universe with its own gravitational response

For equal weights at $1\pm d$, put $R=\sqrt{1+d^2x^2}$. The roots $r_\pm=\sqrt R\pm dx/\sqrt R$ give $b=1/R$, $u=(1+2d^2x^2)/R-2x$. Hence

$$
P=X-\sqrt{V^2+d^2X^2},\quad K=m=1-d^2x/R,\quad T=K-2d^2x/R^3,\quad S=2-K .
$$

Eliminating the kinetic coefficients gives $(1-c_\parallel^{-2})(1+d^2x^2)=c_\perp^2-1$. At $dx=1$ the minimum of $T$ is $1-\sqrt2d$ for $d>0$. The half-split is stable here but violates containment. The .9 split at the minimum has $T=-0.27279$ and fails stability. Numerical metric inversion and independent differentiation agree within $10^{-8}$ at the [locked points](gate.md).

Take spatially flat expansion with scale factor $a$, constant $V$ and no other source. Let $N=\ln a$, $\tau=\sqrt V\,t_{\rm proper}/M$, $\mathcal H=MH/\sqrt V$. The current conserves $a^3K\sqrt{x}$ [as in kinetic k-essence](https://arxiv.org/abs/astro-ph/0402316). Evolve

$$
3\mathcal H^2=2xK-P/V,\qquad
d\mathcal H/d\tau=-xK,\qquad dx/dN=-6xK/T .
$$

Start at $a=1,x=1/4$ on the expanding branch. Initial expansion follows from the constraint and differs across models. Integrate to $a=2$. Time follows from the monotone scalar, $d\tau=d(\phi/M)/\sqrt{2x}$. Relative separation follows independently from the conserved current. Comoving signal range in these units is $\int c_s\,d\tau/a$.

|Split|Final x|Elapsed time|Scalar excursion in M|Metric null range|Longitudinal range|
|---|---:|---:|---:|---:|---:|
|0|.00390625|1.168023|.341910|.838077|.838077|
|.5|.00344269|1.171268|.329408|.840824|.855564|

[Integration](affine.py) and [output](affine.log) check the charge, Friedmann constraint and separate inversion plus quadrature to below $10^{-8}$. Exploratory failure for $d=.9$ from $x=.1$ today occurs at $x=.513674$, where $Q=xK^2$ reaches .198943 and $Q'=KT=0$. Since $Q\propto(1+z)^6$, the regular low-gradient branch ends by $z=.15336$. These are model histories, with no fit to our universe.

## Two readings of the same geometry

Keep the selected determinant but set $V=V_0+\sum_i m_i^2\exp[2\beta_i(\phi-\phi_0)^2/f^2]\chi_i^2/2$. At $\chi_i=0$ the entire rolling solution, including backreaction, is identical for every choice of $\beta_i$. A weak adiabatic clock counts $\int m_i\exp[\beta_i(\phi-\phi_0)^2/f^2]\,dt_{\rm proper}/(2\pi)$. Two initially matched clocks can drift. A local wavelength standard inversely proportional to the gap changes reciprocally. Finite excitations also source the rolling field and metric, consistently with conservation. No change to the principal cones is needed.

One metric per response survives. Universal clock rates, rod lengths and the arrow of time require additional physics. A theory taking the equivalent dynamical metric action as fundamental gives the same records in both tests. With matched priors the origin likelihood ratio is exactly one.
