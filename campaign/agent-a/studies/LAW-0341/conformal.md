# Density variation of a smooth four-dimensional action

This independent analytical check continues the [point operator](../LAW-0340/four.md) and [two-dimensional curvature test](../LAW-0340/geometry.md). I use a Fourier representation of the uniform diamond average. It lets one differentiate **before** taking any continuum limit, including changes to every intervening count.

**Result.** For real smooth compactly supported f,g, the first Poisson projection of the weak reading below has standard deviation
$$
\ell^2\big\|\tfrac34(g\Box f+f\Box g)+\partial f\cdot\partial g+M f g\big\|_{L^2}
+O(\ell^2 k^2(1+|\log k|)).
$$
Lengths in error terms are in a fixed reference unit. The coefficient is sharp for this projection and can vanish. In the interior of a constant massless gravity window it does vanish. A nonzero curvature Hessian remains there. The formula does not bound the total noise from above.

## Reading and conventions

Use $\eta=\operatorname{diag}(-1,1,1,1)$, $\Box=\eta^{ab}\partial_a\partial_b$ and the corresponding gradient contraction. Take an unconditioned Poisson process of intensity $ρ=\ell^{-4}$ on flat spacetime. The observation volume contains the two supports and all intervening diamonds. Fix $ε=(\ell/k)^4\le1$, $a=-1$, $β=4/\sqrt6$, $\alpha=π/24$. The bilinear reading is
$$
I=ρ^{-1}\sum_x g(x)\left[β k^{-2}\left(a f(x)+\sum_{y\prec x}ε c(N_{yx}) f(y)\right)+M f(x)\right].
$$
Here c is the binomially averaged layer list of LAW-0340 and M is a signed external contact in inverse length squared. With the convention $\Box-m^2$ use $M=-m^2$. Reversing the sign of the entire kinetic term reverses the kinetic coefficient below. The fields are scalar test functions held fixed in the density variation. Changing the readout normalization, sampling f or g from the field state, or fitting k from the observed count requires extra terms.

Vary only the sampling intensity to $ρ q(x)$, leaving ρ in the instrument and ε fixed. This probes fluctuations in the number and positions of events. Let $d=x-y$ be future timelike, $a_d=-d^2$, $V=\alpha a_d^2$, $s=V/k^4$, and $\bar q_x(d)$ the volume average of q between $x-d$ and x. With $W(s)=e^{-s}(1-9s+8s^2-4s^3/3)$ the exact expectation is
$$
\mathcal I_k[q]=\int qg(β k^{-2}a+M) f\,dx+
βk^{-6}\int dx\int_{d\succ0} dd\,q(x)q(x-d)g(x) f(x-d) W(s\bar q_x(d)).
$$
One and two inserted endpoints give this identity by conditioning on the event count. The interior Poisson mean uses only the intensity integral on the diamond. For any smooth direction h, direct differentiation of the Poisson probabilities gives
$$
\mathcal I'_k[1](h)=\int h(z)K_k(z)dz,\qquad
K_k(z)=ρ\,\mathbb E[I(\Pi+\delta_z)-I(\Pi)].
$$
The orthogonal projection onto centered linear Poisson integrals is $I_1=ρ^{-1}\int K_k(d\Pi-ρ\,dz)$, from its covariance against each such integral. Its variance is $ρ^{-1}\int K_k^2$. At fixed k these statements are exact, including $ε=1$.

## A useful cone integral

For a function T supported at bounded lookback on the closed future cone, with bounded Cartesian derivatives through order six extending continuously up to the cone, define
$$
\mathcal T_k[T]=βk^{-6}\int_{d\succ0} W(s)T(d)\,dd.
$$
Then
$$
\mathcal T_k[T]=βk^{-2}T(0)+\Box_d T(0)+O(k^2(1+|\log k|)).
$$

Here is a direct check of the sign and normalization. For $u=a_d$ write the coarea trace as
$$
J_T(u)=2π\int_{\sqrt u}^{\infty}\sqrt{t^2-u}\,\langle T(t,\sqrt{t^2-u}\,\omega)\rangle_\omega dt .
$$
Its expansion at zero has a polynomial in u of degree two plus
$$
\frac π2 u\log u\,T(0)-\frac{π}{16}u^2\log u\,\Box_d T(0)+O(u^3(1+|\log u|)).
$$
For the constant and $t^2$ monomials, integrating $2π\sqrt{t^2-u}$ and $2πt^2\sqrt{t^2-u}$ up to a fixed positive t yields log coefficients $π/2$ and $π/8$ respectively. For the squared spatial radius use $t^2-u$ in place of $t^2$. Angular averaging divides its coefficient equally among the three spatial squares. Odd spatial terms vanish. The remaining linear and cubic powers with odd t have no logs by substitution $t^2-u$. For a Taylor remainder after degree three the contribution on $[\sqrt u,\sqrt{2u}]$ is $O(u^3)$. Above that range, three u derivatives of the integrand cost at most $O(t^{-1})$ near zero by the fourth-order remainder bounds and $\sqrt{t^2-u}\ge t/\sqrt2$. Integrating the Taylor error gives the stated logarithm. Continuing the first three coefficient integrals of this remainder down to zero changes the result by $O(u^3)$.

With $u=k^2 w$, the Mellin moments are
$$
P(p)=\int_0^\infty w^p W(\alpha w^2)dw
=\tfrac12\alpha^{-(p+1)/2}\Gamma((p+1)/2)\frac{-p(p-1)(p-2)}6 .
$$
Thus all three polynomial terms vanish. $P'(1)=2/π$ and $P'(2)=-4\sqrt6/π$ give the displayed operator. The expansion is uniform for a family with uniform support and derivative bounds. For a different fixed finite polynomial list calibrated to the same three zeros and kinetic normalization the same calculation applies, replacing the first contact coefficient by the one canceled by its diagonal. This argument by itself supplies no common constants across lists of increasing degree.

## The inserted point need not be an endpoint

Let $B_k f=β k^{-2}a f+\mathcal T_k[f(x-\cdot)]$ and let $B_k^*$ use the future. Differentiate the three factors involving q in the two-point expectation. With U uniform in the diamond from 0 to d set
$$
A_z(d)=\mathbb E_U[g(z+d-U) f(z-U)].
$$
The exact first coefficient is
$$
K_k=g B_k f+f B_k^* g-β k^{-2}a f g + Mfg
+βk^{-6}\int_{d\succ0}s W'(s) A_z(d)\,dd .
$$
The third term corrects the double count of the diagonal. The last term arises from inserting z **between** the endpoints. The Euler derivative satisfies $d\cdot\nabla_d W(s)=4sW'(s)$. Integration by dilation on the cone, which is invariant under positive rescaling, turns the last term into $-\mathcal T_k[(1+d\cdot\nabla_d/4)A_z]$. There is no separate flux at the null surface.

**Regularity of the diamond average.** In the unit rest diamond sample time T and spatial radius R with density proportional to $R^2$ on $0<T<1$, $0<R<\min(T,1-T)$, and uniform spatial direction. For a covector p the uniform distribution in the diamond of d has characteristic function
$$
\mathbb E e^{i p\cdot U}
=\mathbb E_{T,R}\left[e^{iT p\cdot d}\operatorname{sinc}\!\left(R\sqrt{(p\cdot d)^2-p^2 d^2}\right)\right].
$$
This follows by scaling the rest diamond and averaging the plane wave on its two-spheres. The discriminant is nonnegative on the closed timelike cone. The sinc as a function of the squared argument has bounded derivatives of every fixed order on the nonnegative half-line, by its Taylor series near zero and the elementary sine formula elsewhere. Thus derivatives in d are bounded by polynomials in the Euclidean norm of p on bounded d sets. Fourier inversion of the smooth fields in $A_z$, using the combined covector for U, gives all required derivative bounds uniformly in z, without singular boosts at the light cone. The support in d lies in the difference of the two supports. The z support is bounded by the intervening diamonds. The same argument works for a finite product of independent diamond averages at the same d.

The rest moments are $\mathbb E T=1/2$, $\mathbb E T^2=4/15$, $\mathbb E R^2=1/10$. Thus
$$
\mathbb E U^aU^b=\tfrac3{10}d^a d^b-\tfrac1{30}d^2\eta^{ab},\qquad
\mathbb E (d-U)^a U^b=\tfrac15d^a d^b+\tfrac1{30}d^2\eta^{ab}.
$$
Contracting the Taylor expansion gives
$$
\Box_d A_z(0)=\tfrac16(g\Box f+f\Box g)-\tfrac23\partial f\cdot\partial g .
$$
The Euler operator multiplies this quadratic contribution by $3/2$. Its contact exactly cancels the extra diagonal term above. Substitution gives
$$
K_k=\tfrac34(g\Box f+f\Box g)+\partial f\cdot\partial g+Mfg+O(k^2(1+|\log k|)).
$$
The error is uniform on a fixed compact set and hence strong in ordinary $L^2$. For a constant perturbation on the entire causal support, integrating the kinetic coefficient gives $\frac12\int g\Box f$ by parts, as required by the change in the nonlocality scale under uniform density multiplication. For disjoint compact supports the leading coefficient vanishes even if a null ray connects them. The smooth bilinear detector therefore has a different first projection from an isolated point instrument.

## Independent conformal check and the gravitational second variation

There is a compact formula for the limits of **every fixed finite density derivative at q=1** against smooth fixed directions. In the defining expectation, j derivatives falling on W give $s^jW^{(j)}(s)$ times j diamond averages. Integration by parts in s multiplies the Mellin moment $P(p)$ by $(-1)^j((p+1)/2)_j$ with rising factorial. At both simple zeros p=1,2 this rule also multiplies the derivative of the moment by that same factor. The uniform cone argument applies separately to each finite product.

Consequently, up to the chosen derivative order, the contact uses the Taylor coefficients of $(\bar q_x)^{-1}$ and the kinetic term those of $(\bar q_x)^{-3/2}$. The contact cancels the diagonal since $q(x)^2/q(x)=q(x)$. For the kinetic and mass terms take the same derivatives of
$$
\int g(x)q(x)\left[
\left.\Box_d\!\left(q(x-d)f(x-d)\bar q_x(d)^{-3/2}\right)\right|_{d=0}
+M f(x)\right]dx .
$$
Indeed $\partial_d\bar q_x(0)=-\partial q(x)/2$, $\Box_d\bar q_x(0)=\Box q(x)/6$. Thus the coefficient inside the integral, omitting g and the mass, is
$$
q^{1/2}\Box f+\tfrac12 q^{-1/2}\partial q\cdot\partial f+
\left(\tfrac34 q^{-1/2}\Box q-\tfrac9{16}q^{-3/2}(\partial q)^2\right)f.
$$
This equals $q(\Box_{\gamma}-R_{\gamma}/2)f$ for $\gamma=q^{1/2}\eta$ with $σ=\log q/4$ and $R_{\gamma}=-6e^{-2σ}(\Box σ+(\partial σ)^2)$. The determinant volume density of this metric is q. The first derivative reproduces the earlier coefficient after integrating the derivatives of h by parts. This derives the conformal response using a scalar density deformation at fixed cones. It supplies neither the transverse metric variations nor the Einstein field equation. No interchange of an infinite Taylor series with a limit was required.

**Gravity.** For a local bulk test take f and g equal to one near compactly supported perturbations h,j and ignore any overall gravitational coupling. The kinetic response in this region integrates by parts to $-3\int q^{-3/2}(\partial q)^2/16$ up to terms independent of the perturbations. The mixed second derivative at one is
$$
-\frac38\int\partial h\cdot\partial j\,dx .
$$
Thus the first count projection vanishes to leading order in the flat interior, but the next projection need not vanish. This is a signed Lorentzian form. Smooth compact wave packets with different time and spatial widths give directions with nonzero self-pairing. Derivatives at boundary tapers of f or g also contribute to the first projection and should not be omitted in a finite experiment.

One consequence is a lower bound independent of the first projection. Put $K^{(2)}_k(z,w)=ρ^2\mathbb E[D_z^+D_w^+ I]$ with the usual add-one difference. Differentiating the intensity twice pairs this kernel with $h\otimes j$. The second centered Poisson component has variance $\|K^{(2)}_k\|_2^2/(2ρ^2)$, by the two-distinct-point factorial identity with lower contractions subtracted. Cauchy–Schwarz therefore gives
$$
\operatorname{SD}(I-I_1)\ge
\frac{\ell^4}{\sqrt2\|h\|_2\|j\|_2}
\left(\frac38\left|\int\partial h\cdot\partial j\right|-o(1)\right).
$$
In fact $\|K^{(2)}_k\|_2\to\infty$ in any such open bulk region. Fixing successively higher-frequency compact h=j with unit norm makes the limiting pairing arbitrarily large. First choose a **fixed** direction for any desired bound and only then take k small. This does not determine a divergence rate. The smooth density Hessian cannot substitute for a bound on the entire second chaos.

**Vacuum.** A volume term $Λρ^{-1}\sum v(x)$ contributes $Λv$ to the first kernel and exactly zero to the second. Its variance is $Λ^2\ell^4\int v^2$. If evaluated on the same order as the kinetic term, the first kernels add before taking a norm. There is no independent shot-noise assumption. The amplitude Λ is supplied.

**Relation to the campaign units.** For $f(x)=f_0(x/L)$, $g(x)=L^{-4}g_0(x/L)$ multiply I here by $L^2$ as in the [main plan](plan.md). The leading standard deviation of its first projection is $(\ell/L)^2$ times the displayed norm in unit coordinates using $ML^2$ for the contact. The error in that coefficient is $O((k/L)^2(1+|\log(k/L)|))$ for fixed smooth profiles. The constants use higher derivatives and do not give a uniform numerical certificate over a class bounded only through order four. The exact cone calculation is an asymptotic check independent of the finite bounds. It uses a supplied smooth apparatus, fixed scales and a Lorentzian validation metric. No duration or length emerges from the count projection alone.
