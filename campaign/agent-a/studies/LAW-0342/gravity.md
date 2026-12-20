# A test of gravitational focusing using only interval structure

[Independent protocol](gravity-plan.md) · [Population calculation](gravity.py) · [All scores](gravity.log)

**Verdict.** All finite layer lists with the same flat light-cone normalization have the same leading error on the vacuum plane waves tested here. The strongest shear gives 59.83% of the correct wave amplitude even though the Ricci tensor vanishes. A correction estimated from the relative frequencies of long chains recovers 99.41% at population level. This costs additional events. The raw link has *no* interior events for this purpose. None of these calculations determines Newton's constant.

The benchmark is scalar retarded propagation in a specified four-dimensional metric. For context, [Nomaan, Dowker and Surya](https://arxiv.org/abs/1701.07212) treat link propagation including de Sitter and near-flat geometries. We derive the transport and the chain estimator here independently. The numerical cases use compact subregions of a Rosen chart away from caustics. The results concern Poisson means or populations. The curvature applies to the **whole** source-receiver path, even as the proper interval between the two events tends to zero.

## Diamond volume versus wave propagation

Use the Rosen plane wave
$$
ds^2=-2\,du\,dv+d{\bf x}^T h(u)\,d{\bf x},
$$
where h is a smooth positive two-by-two matrix. For two events with $u=a<b$, define
$$
U=b-a,\quad H_{ab}=\int_a^b h(s)^{-1}ds,\qquad
S=v_b-v_a-\tfrac12({\bf x}_b-{\bf x}_a)^T H_{ab}^{-1}({\bf x}_b-{\bf x}_a).
$$
The transverse geodesic has $h\,d{\bf x}/du$ constant. It minimizes the transverse kinetic integral, so chronology is $S>0$ and the squared proper interval is $2US$. Define
$$
D(a,b)=(\det h(a)\det h(b))^{1/4}\sqrt{\det H_{ab}},\qquad
I(a,b)=\int_a^b\frac{D(a,s)D(s,b)}{D(a,b)}\,ds.
$$
D is the square root of the transverse geodesic deviation determinant. In flat space $D=U$ and $I=U^2/6$.

At an intermediate slice s the available v width is the positive part of $S-\tfrac12 {\bf y}^T(H_{as}^{-1}+H_{sb}^{-1}){\bf y}$, with y measured from the geodesic. Integrate over y including $\sqrt{\det h(s)}$ to obtain $\pi S^2 D(a,s)D(s,b)/D(a,b)$. Hence the full diamond volume is $V=\pi I S^2$.

The retarded propagator for $-\Box_g$ is
$$
G_{\rm wave}=\frac{\theta(U)\delta(S)}{4\pi D(a,b)}.
$$
To verify it use $\Box_g=-2\partial_u\partial_v-(\partial_u\log\sqrt{\det h})\partial_v+h^{ij}\partial_i\partial_j$. The coefficients of the second derivative of the delta vanish by the null eikonal equation. Those of the first derivative vanish since $2\partial_b\log D=\partial_b\log\sqrt{\det h(b)}+\operatorname{tr}(H_{ab}^{-1}h(b)^{-1})$. There is no smooth tail since a function of u alone solves the wave equation. For the source jump, integrate the cone kernel against a transverse test function at $b\downarrow a$. Changing transverse variables using $H_{ab}^{1/2}$ yields $\theta(v_b-v_a)\delta^2({\bf x}_b-{\bf x}_a)/(2\sqrt{\det h(a)})$ in the limit. The mixed derivative in $-\Box_g$ gives the correctly normalized point source. These arguments are local to a causal patch with unique rays.

The mean order rule at two inserted endpoints, with density integration included, is
$$
G_{\rm ord}=j\sqrt{\rho}\,\theta(U)\theta(S)W(\rho\pi I S^2),\qquad
j=1/(2\pi\sqrt6),\quad W(t)=e^{-t}\sum_i b_i t^i/i!.
$$
The factor ρ from the sum over source events has combined with $\ell^2=\rho^{-1/2}$. Integrating in S, then taking the distributional limit on the forward cone gives $\theta(U)\delta(S)/(4\pi\sqrt{6I})$ because $\int_0^\infty t^{-1/2}W(t)\,dt=\sqrt\pi$. The same calculation with absolute coefficients gives an integrable dominating bound near $U=0$ after integrating over transverse positions in a bounded v patch, which contribute area $O(U)$. Consequently
$$
\boxed{\quad\frac{\text{order cone amplitude}}{\text{wave cone amplitude}}=\frac{D(a,b)}{\sqrt{6I(a,b)}}.\quad}
$$
The signed lists in [the common plan](plan.md), including the unmodified link, all have this limit. Their high-frequency and noise properties can differ. No fixed change of a normalized finite list removes the leading curvature error. This conclusion also holds for density-dependent lists of bounded degree and uniformly bounded coefficients preserving the same moment.

**de Sitter control.** In the receiver-centered [chart of LAW-0341](../LAW-0341/ds.md), if the squared flat interval radius is Q, the diamond volume is $\pi Q^2/24+O(Q^3)$. The metric conformal factor $(1-H^2 Q/4)^{-1}$ equals one at the receiver and along the cone. Thus the flat-normalized rule gives the correct direct term there, agreeing with the conformally coupled scalar obtained by multiplying the flat Green function by inverse conformal factors at both ends. A minimally coupled massless scalar in de Sitter also requires a tail. A correct direct term alone does not choose the curvature coupling.

## A count-only focusing correction

Let $p_n$ be the conditional probability that n independent points drawn uniformly by four-volume in the diamond are in strict causal order **in the prescribed sequence**. Let $D^{*r}(a,b)$ denote the integral of a product of r consecutive D factors over the $r-1$ ordered interior u slices. Then
$$
p_n=\frac{(2/I)^n}{(2n)!}\frac{D^{*(n+1)}(a,b)}{D(a,b)},\qquad
p_n^{\rm flat}=\frac{12^n}{(2n)!(2n+1)!}.
$$
To prove it, Laplace transform in S with parameter $p>0$. Each of the $n+1$ causal step functions gives $1/p$ from its v slack. The transverse Gaussian composition gives $(2\pi/p)^n\prod_i D(u_i,u_{i+1})/D(a,b)$ after multiplying the interior volume factors. This follows by completing the same square as for the single slice, or by iterating the Gaussian convolution. Inverting $p^{-(2n+1)}$ gives $S^{2n}/(2n)!$. Dividing by $V^n$ yields the formula, including $p_1=1$. In particular the chain probability is independent of S.

Put $c_n=p_n/p_n^{\rm flat}$. The crucial large-n identity is
$$
c_n=\left(\frac{U^2}{6I}\right)^n\frac{U}{D(a,b)}[1+O(n^{-1})].
$$
Indeed $\log[D(u,u+d)/d]=O(d^2)$ uniformly by the determinant formula. Smoothness and a regular compact chart extend that inequality to every subinterval here. In the convolution with $D=d$ the spacings divided by U have Dirichlet parameters all equal to two. The integral equals $U^{2n+1}/(2n+1)!$ and the expected sum of squared gaps is $3U^2/(2n+3)$. Bounding the product distortion by $\exp(C\sum_i d_i^2)$ and using $\sum_i d_i^2\le U^2$ proves the stated relative error by the mean value theorem.

The reader can therefore estimate both a propagation correction and an area factor:
$$
\boxed{C_n=\frac{c_n^2}{c_{2n}}\,c_n^{-1/(2n)}
\longrightarrow \frac{\sqrt{6I}}{D}},\qquad
\left(\frac{c_{2n}}{c_n^2}\right)^2\longrightarrow \frac{D^2}{U^2}.
$$
The second limit is the transverse area of a narrow beam relative to flat propagation at fixed affine normalization. Neither estimator needs h, a null coordinate, a reference axis, a density or an absolute distance as an argument. The proof assumes a plane wave and a uniform physical sampling measure. The formulas extract two different features of the same chain statistics, their exponential rate and the prefactor. They are not a universal reconstruction theorem for curved spacetimes.

**How to use it without looking up the geometry.** At fixed n and with m interior points, count chains of size n and divide by the falling factorial $(m)_n$. Each unordered subset that forms a chain has just one acceptable order. This is a consistent estimate of $p_n$ as $m\to\infty$: pairs of disjoint tuples have independent indicators, while the fraction sharing sites is $O(n^2/m)$ for fixed n. The same construction applies to $2n$. A link with no interior or a rank-one interval cannot supply this calibration.

A possible protocol independently colors events into propagation and calibration samples of intensities ρ and $r\rho$. The propagation order still uses its original layer weights. Compute $C_n$ on the calibration points inside each propagation interval. Cap the value to $[0,B]$ and use one for missing estimates, recording every fallback. In the cone integral at fixed $t=\rho V>0$ the expected calibration count is rt. Its chain fractions converge as $r\to\infty$ for fixed n. Their law is independent of S by rescaling the transverse deviation from the ray by $\sqrt S$ and the longitudinal slack by S, after subtracting the geodesic and its affine transverse momentum from v. Equivalently the fixed-n variance estimate above uses only the S-independent target probabilities. The bounded correction therefore gives the population result by dominated convergence. Take limits with fixed B and n, then n large, then B large, on a regular compact patch. This construction spends additional density and requires labels to distinguish the two roles. It does not preserve the earlier finite-noise guarantee or collapse to a single ordinary link. Calibration intervals for consecutive causal hops are disjoint, so their pilot counts do not violate the mean chain factorization in that expansion.

**Cost diagnostic.** In the strongest test $p_{64}\simeq10^{-372.006}$. Even one expected 64-chain requires $m\ge p_{64}^{-1/64}>6.49\times10^5$, since the expected number is $(m)_{64}p_{64}$. This is only a necessary count for that expectation. Shared chains make precision much more demanding. A fixed finite pilot-to-propagation density ratio does not by itself give the limit. This is a serious limitation of the proposed correction.

## Population tests and failure controls

Take constant transverse focusing coefficients $(K_1,K_2)$ and unit longitudinal separation, $h_{ii}=\cos^2(\sqrt{K_i}(u-1/2))$ with hyperbolic continuation for negative K. The metric is regular in these tests. Then $D(a,b)=\sqrt{S_1(U) S_2(U)}$ with $S_i''=-K_iS_i$, $S_i(0)=0$, $S_i'(0)=1$. The only possible Ricci component is $R_{uu}=K_1+K_2$, from the two transverse scale factors. Opposite signs of equal magnitude therefore describe genuine vacuum shear, independent of Ricci focusing. For weak curvature the raw ratio equals $1-(K_1+K_2)U^2/10+O(U^4)$ since $D=U[1-(K_1+K_2)U^2/12+\cdots]$ and $I=U^2[1+(K_1+K_2)U^2/30+\cdots]/6$.

|K₁|K₂|Raw amplitude / target|After n=32|After n=64|
|---:|---:|---:|---:|---:|
|0|0|1|1|1|
|1|1|.812069|.986403|.993003|
|−1|−1|1.212704|1.013605|1.006958|
|1|−1|.992450|.999911|.999956|
|4|−4|.876571|.998462|.999242|
|7|−7|.598321|.994131|.997096|

For the last case $n=1,2,4$ miss with ratios .75689, .86790, .93962. The first passing power of two is 8. The [script](gravity.py) uses formal Taylor convolution through the Laplace monomial coefficients of D and checks against direct integration of I. Series orders 120 and 180 agree in the tested amplitudes to better than $10^{-9}$. In the first implementation the diagnostic for absolute $p_{2n}$ used a wrong factorial. It was corrected to $(4n)!(4n+1)!$ in the denominator of its flat value. The relative chain ratios and all amplitudes were unaffected. These are numerical population results. Run `python -B gravity.py > gravity.log`. No random accuracy interval is implied.

## Mass, universality and a gravity benchmark

For each **fixed** mass insertion in the continuum wave chain, replace each hop by the corrected cone kernel. Repeating the transverse Laplace calculation with deltas rather than step functions gives, for $n\ge1$,
$$
G_{\rm wave}^{*(n+1)}
=\frac{\theta(U)\theta(S)}{4\pi D}
\frac{(U/2)^n S^{n-1}}{n!(n-1)!}.
$$
The zeroth term alone carries the delta signal. The massive chain with coefficients $(-m^2)^n$ has precisely the usual interior Bessel series multiplied by $U/D$. A bounded uncorrected amplitude ratio per hop changes those terms but does not create another delta. Thus an additive mass insertion cannot repair the focusing discrepancy. This is a claim about the continuum chain with finite masses on compact regions. No bound uniform in microscopic mass, delay or a changing matrix spectrum follows.

In the discrete rule each adjacent mass insertion contributes the dimensionless factor $-j m_i^2\ell^2 b_N$ in a fixed mass eigenchannel i. Under uniform volume scaling by $\lambda^4$ at fixed physical density, the Poisson means of interval counts scale by $\lambda^4$. With positions fixed and effective density replaced by $q\rho$, the equivalent change of the local spacing is $\ell\mapsto q^{-1/4}\ell$ and $m_i^2\ell^2\mapsto q^{-1/2}m_i^2\ell^2$ if the weight is recalibrated. These are different experiments. Under a constant conformal rescaling at fixed microscopic spacing, $D$ in the physical wave kernel and the endpoint normalization give $G_{\rm wave}\mapsto\lambda^{-2}G_{\rm wave}$ with volume $\mapsto\lambda^4$ times volume. The mass-chain response consequently scales as $\lambda^{-2}G_{\lambda m}$ in the same coordinate description. The null transport test is common to all channels with the same scalar rule. In particular a universal leading error in amplitude is not itself differential acceleration.

[The MICROSCOPE result](https://arxiv.org/abs/2209.15487) is $\eta_{\rm Ti,Pt}=(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})10^{-15}$. Quadrature gives a nominal standard uncertainty $2.75\times10^{-15}$ as in [LAW-0334](../LAW-0334/field.md). A separate point-body postulate $S_A=-M_A\int d\tau_g$ for every material would give zero differential acceleration and a .55-standard-error discrepancy. If accelerations are $a_A=(1+\delta_A)g$ instead, the test constrains $2(\delta_{\rm Ti}-\delta_{\rm Pt})/(2+\delta_{\rm Ti}+\delta_{\rm Pt})$. The chain calculation fixes neither material coefficient. None of the tested responses alone supplies stress from binding energy, the source's field equation, or the center-of-mass law of real Ti and Pt alloys. It cannot be scored as a MICROSCOPE pass without these inputs. No normalization of the Einstein action, vacuum energy, horizon entropy or Newton constant follows from the area ratio. A fundamental metric with the same order statistics remains allowed. Physical durations and lengths in the propagation tests use the supplied metric and density. Only the dimensionless correction and beam area ratio have a reconstruction from counts and order alone.

## Removing persistent pilot labels

One can eliminate the explicit color labels without removing the event budget. This analytical follow-up averages **over** all roles on one given finite order. Keep a marked receiver active. Give every other event independent probability p of being active, using the complementary events for calibration. The active density is $p\rho$ if the total density is ρ. For a strict endpoint pair with open interval J define
$$
\widehat G_0(x,y)=j\ell^2\sqrt{p}
\sum_{A\subseteq J}p^{|A|}(1-p)^{|J|-|A|} b_{|A|}
\widehat C_n(J\setminus A).
$$
Here $\widehat C_n$ includes the cap and fallback above. All terms are functions of the induced interval order. This is a deterministic causal rule. Its naive implementation can be expensive, although only sets A up to the largest nonzero layer contribute.

For a particular chain of r strict edges ending at the marked receiver the other r endpoints must all be active, with probability $p^r$. The r copies of the active normalization supply $p^{-r/2}$. Interior assignments are independent between the r disjoint open intervals. The chain expectation conditional on the full order is therefore exactly the product of r displayed effective edge factors. This equality extends to the full finite retarded sum by linearity and nilpotence. The deterministic sum has variance no larger than that with random roles by conditional expectation. This proves neither a useful finite upper bound nor stability.

The nested population limit requires $p\rho\to\infty$ together with $(1-p)/p\to\infty$ and increasing n slowly enough to estimate the rare chains. Thus p is a new resource parameter or scaling prescription. The effective transmission is not the original fixed finite list. Its graph-dependent weights reach arbitrarily large interval cardinalities and move the active scale from ℓ to $\ell p^{-1/4}$. A fresh stability, noise and spectral calculation is required before using it in a physics fit.
