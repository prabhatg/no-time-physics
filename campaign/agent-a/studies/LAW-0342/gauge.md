# Gauge transfer · a missing magnetic tail

[Independent protocol](gauge-plan.md) · [Exact finite checks and integration](gauge.py) · [Results](gauge.log)

**The signed layer rule fails the response of a massless charged scalar in a constant magnetic field, even with exact gauge covariance.** At the same spatial position a time T after a point source, its response is independent of B on every order. In minimally coupled scalar theory the coefficient of $(qB)^2$ is $-T^2/(192\pi)$. Two calibrated auxiliary Wilson loops give a constructive extension with the correct mean coefficient. The extension assumes access to more transports and an oriented spatial standard.

## What conservation follows from the layer rule?

Use signature $(+,-,-,-)$, $D=\partial-iqA$ and $c=\hbar=1$. In a fixed external connection assign each link a unitary transporter. Multiply the coefficient $3j\ell^2$ of a link by its transporter and the coefficient $-4j\ell^2$ of a rank-one interval by the product on its unique two-link path, with $j=1/(2\pi\sqrt6)$. All other strict entries vanish. Call this matrix K here. Set $G=K(I+m^2K)^{-1}$. Under frame change $Q_x$ on each event, each path transforms by the two endpoint matrices since the internal factors cancel. Therefore $G\mapsto Q G Q^\dagger$ and every pure gauge is just an endpoint rotation. This holds for arbitrary compact groups in unitary representations and neutral mass matrices commuting with the frames.

For a scalar amplitude G from source b to detector a, let a dimensionless link phase $\theta_{ij}$ multiply each transporter by $e^{i\theta_{ij}}$, with index i later. Differentiating the endpoint identity gives the finite current insertion relation
$$
\sum_{j:j\to x}\partial_{\theta_{xj}}G_{ab}
-\sum_{i:x\to i}\partial_{\theta_{ix}}G_{ab}
=i(\delta_{xa}-\delta_{xb})G_{ab}.
$$
This follows also by expanding every path in link phases. For a continuous variation, $\delta G=(I+m^2K)^{-1}\delta K(I+m^2K)^{-1}$. The [script](gauge.py) tests covariance, a pure-gauge control and this derivative identity by exact arithmetic on a five-site order with a diamond and a tail, absorbing the common jℓ² into the units. Neither the charge magnitude nor the field dynamics nor the work source maintaining the flux is determined by this identity.

## Adversary with identical on-axis amplitudes

Assign straight transport on each individual link of a flat Poisson order. Use symmetric gauge $\mathbf A=B(-y,x,0)/2$, $A_0=0$. For source at spatial origin and detector there at $T>0$, every allowed massless path has zero projected area. This includes the unique path via any one intervening point. Both phases vanish individually in this gauge. A frame-independent comparison divides by straight reference transport. Consequently the magnetic change is zero at every density and every B. This also holds for any two coefficients on the same two path classes. It is specific to the massless response, since the mass series can introduce additional paths.

For comparison let $P=D_0^2-\mathbf D^2$ and $E(t,\mathbf x)=\delta(t-r)/(4\pi r)$ the ordinary massless retarded kernel. On rotationally symmetric profiles P reduces to $\Box+(qB)^2r_\perp^2/4$, since the term linear in B is proportional to the azimuthal derivative. Write $r_\perp^2=x^2+y^2$. The second-order term in the retarded solution is
$$
-\frac14\int E(T-t,-\mathbf x)\,r_\perp^2 E(t,\mathbf x)\,dt\,d^3\mathbf x
=-\frac{T^2}{192\pi}.
$$
The two null constraints fix $t=r=T/2$ with radial Jacobian 1/2. Angular averaging gives $2r^2/3$. The zeroth-order response vanishes for T strictly positive at that spatial position. The coefficient comparison is an absolute one. A separated receiver and emitter at nearby spacetime points would also see a smooth interior correction. The bare finite-density timelike mean at any fixed strictly timelike separation is bounded by a polynomial times $e^{-\rho V}$ and tends to zero. The mismatch therefore persists on smooth profiles supported strictly inside one another's temporal cones.

For a commuting SU(3) test field along $T_8=\operatorname{diag}(1,1,-2)/(2\sqrt3)$, the normalized color trace after parallel comparison has coefficient $\operatorname{tr}(T_8^2)/3=1/6$ times this answer. This is an external classical color field test. A real detector would need a gauge-invariant comparison of source and receiver, a known phase and geometry, a maintained field and a loss model.

## A correction suggested by the missing response

For any straight parallel transporter U between x and y in the given smooth background define the distribution $K_c(y,x)=U(y,x)E(y-x)$. The subscript denotes the continuum. The straight transport equation $(y-x)^\mu D_\mu^y U=0$ makes the mixed derivative term vanish in $P_y K_c$. More explicitly the gradient of E away from coincidence is proportional to the displacement times the derivative of its null delta, and $D^yU$ vanishes at coincidence. The coefficient of the contact is fixed by $U(x,x)=I$. Hence
$$
P K_c=I+J_c,\quad J_c(y,x)=(P_y U(y,x))E(y-x),\qquad
G_c=K_c(I+J_c+m^2K_c)^{-1}.
$$
This is a retarded correction to the mass vertex. For the constant field, $P_yU=(qB)^2|\mathbf y-\mathbf x|_\perp^2 U/4$ exactly by direct differentiation. On a compact time interval with smooth bounded coefficients the inverse exists as a causal Volterra series on test functions. Each null transfer at time separation t has spatial integral bounded by a constant times t. Iterating the time integrals supplies factorial decay.

One operational extension obtains the required quadratic coefficient without reading B directly. Use two oriented reference displacements of size δ, with earlier reference points $a_i=x-(2\delta,\delta\mathbf e_i)$ for $i=1,2$ in the transverse plane. At endpoint y compare a direct straight reference from $a_i$ with the route through x. Use
$$
V_i=U(y,x)U(x,a_i)U(y,a_i)^\dagger,\qquad
H_\delta(y,x)=\delta^{-2}\sum_{i=1}^2(2I-V_i-V_i^\dagger).
$$
The signals are future-directed, with the conjugation used only for comparison. For the present Abelian field $V_i$ has phase $qB\delta [\mathbf e_i\times(\mathbf y-\mathbf x)]_3/2$ up to orientation. Thus $H_\delta=(qB)^2|\mathbf y-\mathbf x|_\perp^2/4+O((qB)^4\delta^2|\mathbf y-\mathbf x|^4)$. The quadratic coefficient is independent of δ at every positive span. H transforms by conjugation at y. Set $J_{yx}=H_\delta(y,x)K_{yx}$ and use $G_\delta=K(I+J+m^2K)^{-1}$. This preserves the causal support and endpoint identities.

**Cost.** The auxiliary straight references are additional calibrated signals. In particular $a_i\prec x\prec y$ forbids a direct bare link $a_i\to y$. For this test even the reference $U(y,x)$ uses an externally supplied straight comparison, including when K uses the bent rank-one route. The protocol therefore adds information beyond the unique path rule. A dynamical autonomous apparatus and a proof of quantum spectral positivity are open. For a general connection, $(P_yU)U^\dagger$ can also include a divergence term absent from the two real flux contrasts.

## Finite-density mean

For fixed inserted endpoints use density-normalized impulse entries $\rho G_{yx}$ so that sums over source events give continuum integrals. In the massless on-axis test, to order $(qB)^2$ only $-KJ$ contributes to the change. Its two successive open intervals are disjoint. Given the intermediate event, their rank weights are independent Poisson averages. The K factors in this term use zero field because J already supplies the two powers. Write $h=\ell/T$,
$$
W(u)=e^{-\alpha u^2}(3-4\alpha u^2),\quad \alpha=\pi/24,\qquad
D=(1-h^2(p+q'))^2-4h^4pq'.
$$
Here p and q′ are the squared proper lengths of the two displacements in units of $\ell^2$. Their conditional mean kernels equal $j\ell^{-2}W(p)$ and $j\ell^{-2}W(q')$. Integrate over the intermediate event using
$$
p=(t^2-r^2)/\ell^2,\quad q'=((T-t)^2-r^2)/\ell^2,\quad
dt\,dr=\ell^4\,dp\,dq'/(4Tr),\quad r=T\sqrt D/2 .
$$
The resulting ratio to the continuum quadratic coefficient is
$$
\mathcal A(h)=\frac16\int_{\sqrt p+\sqrt{q'}\le1/h}
D^{3/2} W(p)W(q')\,dp\,dq' .
$$
Since $\int W=\sqrt6$ and $\int uW(u)du=-12/\pi$, this tends to one with first correction $+72h^2/(\pi\sqrt6)$. To justify expansion split at $p+q'=1/(4h^2)$. Below it D is bounded away from zero and Taylor remainders are integrable with the Gaussian moments. Above it polynomial-Gaussian tails are smaller than any power. The single-link reference with the same J prescription uses $W=e^{-\alpha u^2}$ and has the opposite leading error.

|ℓ/T|Bare signed response ratio|Link with insertion|Signed rule with insertion|
|---:|---:|---:|---:|
|1/2|0|.079487|.616727|
|1/4|0|.510223|1.406227|
|1/8|0|.859453|1.130327|
|1/16|0|.963802|1.035513|
|1/32|0|.990885|1.009072|
|1/64|0|.997717|1.002280|
|1/128|0|.999429|1.000571|

Both registered gates at 1/64 pass for the corrected signed mean. Its scaled excess is 9.33959 versus the limiting 9.35636. The correction needs a physical residual calibration at finite h. The transformed quadrature doubles Gauss–Legendre order from 64 to 128, cutting p and q′ at 24, where $\alpha p^2=24\pi$. The absolute tail is below $10^{-28}$ by bounding $D^{3/2}\le1$ and integrating the Gaussian envelope. A separate direct null-coordinate integral at the three coarsest scales gives the largest numerical discrepancy of $1.82\times10^{-12}$. These comparisons describe the **mean**. No single-order signal-to-noise threshold follows for the quadratic channel.

## Static strong-sector control

The free signed exchange also has a decisive limitation. Integrating the flat zero-field massless mean over positive time gives the static kernel at spatial separation r,
$$
V_\ell(r)=\frac j2\int_0^\infty \frac{W(u)}{\sqrt{r^2+\ell^2u}}\,du
=\frac j2\int_0^\infty e^{-\alpha u^2}\left[
\frac1{\sqrt{r^2+\ell^2u}}+\frac{\ell^2 u}{(r^2+\ell^2u)^{3/2}}\right]du .
$$
The second expression integrates $W=e^{-\alpha u^2}+2(u e^{-\alpha u^2})'$ by parts. The kernel is positive, strictly decreasing, finite at zero and asymptotic to $1/(4\pi r)$. At $r/\ell=.01,.1,1,10,100$ the normalized $4\pi rV_\ell$ is .02436, .22278, .99541, 1.00739 and 1.00008. A finite-range overshoot occurs. A single such exchange, even with a constant color factor, cannot produce a linear confining potential. The analysis does not constrain forces from dynamical non-Abelian self-interactions.

Replay with `python -B gauge.py > gauge.log`. The gauge background, reference geometry, Wilson lines, time intervals and spatial separations are supplied. Counts determine the base weights and allowed paths. Neither a physical duration nor a ruler follows from these tests. A fundamental metric giving the same records is admissible.
