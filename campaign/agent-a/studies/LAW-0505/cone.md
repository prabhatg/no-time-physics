# A common speed before choosing a clock

[Protocol](gate.md) · [Axis extension](axis-gate.md) · [Response calculation](response.py) · [Output](response.log) · [Axis calculation](axis.py) · [Output](axis.log)

## What the exchange supplies

On an even four-dimensional hypercubic graph use one identical compact exchange on each link. In units of one step,

$$
Z=\int \prod_\ell dU_\ell\,\det(mI+K[U])^N,\qquad
K_{x,x+\hat j}=\tfrac12(-1)^{\sum_{i<j}x_i}U_{x,j},\qquad K^\dagger=-K .
$$

The phases have normalized Haar measure. The missing gauge action means infinite bare gauge coupling. The determinant represents N identical, unrooted staggered Grassmann fields. Local endpoint rephasing is a redundancy. Each link can be integrated first, giving a single polynomial interaction between sites in [the transfer calculation](clock.md). This graph has no evolution variable, distinguished axis or external sequence. It has incidence, dimension, orientations, a bipartition, a prescribed exchange magnitude and a Euclidean weight. It assumes quantum statistics.

A uniform gauge field with antiperiodic twists is a global maximum of this determinant. The [flux comparison](flux.md) bounds configurations with curvature and tests twists. Fixed modulus forbids the precise unstable amplitude variation of LAW-0504. Work first at leading order around this maximum, for $m>0$. Physical claims need the infinite-volume limit at finite N, a separate and unresolved issue. The following calculation asks what this saddle would predict if both branches were physical.

At small momentum, signed permutations make the quadratic fermion kinetic form proportional to the identity. For the gauge field, axis reflections forbid mixing distinct components of $F_{ij}$ and permutations equate the six coefficients of their squares. If the phase remains deconfined and has a local kinetic term with positive finite coefficient, choosing any axis as Euclidean time and continuing it yields two transverse modes through gauge invariance and Gauss' constraint. The common slope is fixed before making the choice. This is a statement about the two-derivative action. It gives neither a value in meters per second nor a microscopic signal front.

The fermion dispersion in the reference background is $\sinh^2 E=m^2+\sum\sin^2 k_i$. This gives the linear coefficient one for zero gap. At finite m the coefficient of spatial momentum squared in $E^2$ at rest is $\operatorname{asinh}(m)/(m\sqrt{1+m^2})$. Its difference from one is $2m^2/3+O(m^4)$. At electron/Planck gap the difference is $1.17\times10^{-45}$. A massive particle at rest has zero group speed.

## Compute the photon from the same links

For a transverse link y and external Euclidean q with $q_y=0$, write $Y=\sin^2 k_y$, $d_i^\pm=\sin(k_i\pm q_i/2)$, $R_\pm=m^2+\sum_i(d_i^\pm)^2$ and $R=R_\pm(0)$. The quadratic kernel per graph site per unrooted field is

$$
\Pi_y(q)=\left\langle (1-Y)
\left[\frac{2Y-m^2-d^+\cdot d^-}{R_+R_-}
-\frac{2Y-R}{R^2}\right]\right\rangle .
$$

A uniformly integrated Brillouin zone and unit-normalized Clifford trace count each graph site once. A link variation supplies $\cos k_y$ at both vertices. Conjugating by the y matrix reverses the other Clifford components, which gives the displayed numerator. The second link derivative cancels the zero-momentum term by periodic differentiation. Omitting it would spuriously give the phase a mass. This is an effective action for fluctuations of the dynamical links. Shifting all integrated phases by an external field instead gives zero source-free response by Haar invariance. A physical probe needs a flux insertion, a Wilson source or a properly dressed charged correlator.

For momentum p on an axis and frequency $\omega$ on another, expand at fixed positive m,

$$
\Pi_y=K(p^2+\omega^2)+L(p^4+\omega^4)+M(p^2+\omega^2)^2+O(q^6).
$$

On $\omega=i E$, $E=p+\gamma p^3+O(p^5)$, the fourth-order pole condition is $-2K\gamma+2L=0$. The large Lorentz-invariant term M drops out. The coefficient of interest is therefore $\gamma=L/K$. No bare plaquette kinetic term has been included.

### Derivation and a sign check for every positive gap

Use a Feynman parameter $t\in[-1,1]$ with measure $dt/2$ to combine the two denominators. Shifting each integration phase brings the new denominator to $R'=m^2+\sum_i(1-r_i\cos 2k_i)/2$ with $r_i=\sqrt{1-(1-t^2)\sin^2 q_i}$. Odd terms integrate to zero. In the combined numerator the even part becomes

$$2Y-R'+\sum_i\frac{1-\cos q_i+(\cos q_i/r_i-r_i)\cos2k_i}{2}.$$

Integrating the first two terms with the vertex factor over y gives the mean of $-Y/R'$ by periodic differentiation. Now use the Laplace parameter $u>0$, $r=u/2$, $F(r)=e^{-r}I_0(r)$, $C(r)=I_1(r)/I_0(r)$ where I are modified Bessel functions. Write $A=(1-C)/2$, $P=(1+C)/2$, $d=rC'$. The measure is $dW=u e^{-m^2u} F(r)^4 du$.

For $b=1-t^2$, $r_i=1-bq_i^2/2+(b/6-b^2/8)q_i^4+\cdots$. In the integrand expand each $I_0(rr_i)/I_0(r)$ with log derivatives C and C'. On the null line the leading sum of the squared momenta vanishes. Use $\langle b\rangle=2/3$ and $\langle b^2\rangle=8/15$. This gives

$$
K=\int dW\left[\frac{AC}{6}+P\left(\frac14+\frac{C}{12}\right)\right],
\quad
L=-\int dW\left[A\left(\frac C{45}+\frac d{30}\right)
+P\left(\frac1{48}+\frac{29 C}{720}+\frac d{20}\right)\right].
$$

For positive r, $0<C<1$ and $C'$ is the strictly positive variance of $\cos\theta$ under weight $e^{r\cos\theta}$. Also $C/r$ is the weighted mean of $1/[2(j+1)]$ with weights $(r^2/4)^j/(j!)^2$. Its derivative is strictly negative by pairing the increasing index with the decreasing sequence. Thus $0<d<C$. The integrands of $L+K/3$ and $-L-K/12$ respectively are

$$
A(C-d)/30+P[(1-C)/16+(C-d)/20],
\qquad
A(C/120+d/30)+P(C/30+d/20).
$$

Both are strictly positive. This gives the conditional discriminator

$$
\boxed{-\tfrac13<\gamma_\text{induced}<-\tfrac1{12}} .
$$

The left endpoint is the **massless** nearest-neighbor fermion axis curvature, from $E=\operatorname{asinh}(\sin p)$. The right endpoint is an independent elementary Wilson photon, $E=2\operatorname{asinh}(\sin(p/2))$. This comparison is between calibrated response laws. For finite m, measure the actual fermion dispersion or subtract its gap using the exact relation. Do not infer that a single experiment at $p\ll m$ simultaneously sees a massless fermion.

Since $F(r)\sim1/\sqrt{2\pi r}$ and $C\to1$, $K\sim[2/(3\pi^2)]\log(1/m)$ and $L/K\to-11/60$. The ratio of this limiting curvature to the massless matter coefficient is **11/20**. The limits mean first expanding the gauge response at fixed positive m and then shrinking m. They do not imply a finite-residue massless photon at strictly zero m. At fixed N the induced charge vanishes in this approximation in that limit.

| Gap | K | L/K |
|---:|---:|---:|
| 1 | .02333892 | −.15547431 |
| .3 | .09923190 | −.18481290 |
| .1 | .17580234 | −.18713778 |
| Electron/Planck | 3.50157258 | −.18356003 |

The [replay](response.log) integrates over $\log u$, with a scaled Bessel expansion for large arguments. An independent calculation within the same script expands the original four-momentum integrand directly and integrates it with 24, 40 and 64 nodes per direction. The 64-node coefficients agree to better than $10^{-8}$ for all three moderate masses. The tiny gap uses the one-dimensional method and refinement, with the asymptotic logarithm as a check. These are numerical consistency tests, not rigorous interval enclosures.

## What if the clock is a physical change to the interaction?

A candidate arrow multiplies forward and reverse hops on a link by $e^{h}$ and $e^{-h}$. The Haar integral enforces equal counts on that link. Every neutral term contains $e^{hk}e^{-hk}=1$, even for independent edge choices. **The common directed bias cannot be read by this neutral sector.** An open charged line, imposed external current or a relative flavor bias changes the premise.

A different attempt multiplies both hops on a distinguished axis by $a>0$. Take this as a possible order parameter, with no claim that it forms spontaneously. The low-energy kinetic slope of the fermion is now $1/a$. Call the magnetic and electric coefficients B and E. Define

$$
dW_a=u e^{-m^2u} F(r)^3 F(a^2r)\,du,\qquad H=(3-C(r))/24.
$$

In the Feynman calculation the squared hopping multiplies the corresponding direction in $R'$ and in the additional numerator. Thus for transverse spatial polarization

$$B=\int dW_a[P/4+H C(r)],\qquad E/a^2=\int dW_a[P/4+H C(a^2r)].$$

Since $H>0$ and C is strictly increasing, **the wave and matter kinetic slopes match exactly only at $a=1$** in this one-parameter family. For $a>1$ light is slower. For $a<1$ light is faster. A passive relabeling of time rescales both equally and cannot remove their ratio $v=\sqrt{B/(E/a^2)}$. This conclusion is specific to microscopic hopping, a fixed cutoff and the leading determinant. It does not require bare Lorentz symmetry.

At equality the common weight variation cancels and

$$
-\partial_{\log a}\log v\big|_1=\frac{\int dW\,H rC'(r)}{K}.
$$

The [axis test](axis.log) gives .004112536 at electron/Planck gap. A factor two clock hopping gives $v=.9973309285$. A perturbation on the slower-light side must have $\log a\lesssim2.92\times10^{-9}$ locally if the LEP interpretation is imposed. A direct four-dimensional calculation checks both sides at gap .3. As $a\to\infty$, $aF(a^2r)\to1/\sqrt{2\pi r}$, precisely the continuous-time Gaussian frequency integration. At $a=10^6$ the independently computed ratios reproduce LAW-0504 at all three masses to $10^{-8}$ absolute. The disappearing clock anisotropy and the continuous-time failure now follow from one calculation.

A rival can add a magnetic response $E/a^2-B$ to restore equality at fixed static electric response when $a>1$. The neutrality constraint does not forbid it. A local four-derivative term can also change the curvature while keeping both linear slopes fixed. The test probes the stated zero-bare-action exchange in its Gaussian regime. It cannot by itself distinguish all fundamental metrics from all emergent ones.
