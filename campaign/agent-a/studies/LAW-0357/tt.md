# Probing the order gate with a transverse wave

[Independent forecast](ttplan.md) · [Exact moments and quadrature](tt.py) · [Results](tt.log) · [Original matter gate](../LAW-0355/variation.md) · [Earlier signed wave challenge](../LAW-0356/physical.md)

**Result.** At unit angular frequency the specified external plus strain increases the conditional probability of activation by **.00033117370 per unit metric strain**. Along a cube axis or body diagonal the linear coefficient vanishes. The nonzero result requires a wave varying across the cell. A conformal rescaling with the sampling law held fixed leaves causal order unchanged. The present perturbation changes null propagation anisotropically.

## Which boundary is being moved?

Take a unit spacetime cube centered on the origin in a supplied chart, uniform iid placement conditioned on exactly two interior points, and c=1. Freeze the coordinate surfaces, phase reference, scalar determinant and gate. External tips stay strictly beyond both points for the small perturbations. Let
$$
ds^2=dt^2-[\delta_{ij}+\epsilon e_{ij}\cos(\omega(t-\mathbf n\cdot\mathbf x))]dx^i dx^j,
\qquad e_{ij}=p_i p_j-s_i s_j.
$$
Here n=(1,1,0)/√2, p=(1,−1,0)/√2 and s=(0,0,1). The first polarization length expands where the cosine is positive. The volume element has zero linear variation. Changing the physical preparation so that rods or walls actively compensate the incoming strain could change this observable.

Write the future-directed unperturbed null separation as $(r,r\mathbf v)$ with v on the unit sphere, spatial difference measured from the earlier to the later event. Let T and X denote the coordinate midpoints. For fixed spatial endpoints and emission event, the linear change of the travel time per ε is
$$
\frac{r}{2}P(\mathbf v)
\int_{-1/2}^{1/2}\cos\{\omega[T-\mathbf n\cdot\mathbf X+r\ell(1-\mathbf n\cdot\mathbf v)]\}\,d\ell,
\qquad P=(\mathbf p\cdot\mathbf v)^2-(\mathbf s\cdot\mathbf v)^2.
$$
At zero strain the straight segment is stationary under variations of the spatial path with endpoints held fixed. Path bending and evaluating the already first-order metric term at a shifted time therefore contribute only beyond this order. The gate declares a pair incomparable if the received time difference is less than that null travel time. Differentiating its moving boundary evaluates the shift at the unperturbed null separation with a **positive** sign. At zero strain almost every individual pair has derivative zero. We differentiate the probability law.

The two temporal orientations give a factor of two, canceling the half in the time shift. Midpoint ranges have lengths 1−r and $d_i=1-r|v_i|$. Integrating over these ranges, with $S(l)=\sin(\omega l/2)/(\omega l/2)$, gives the derivative
$$
D(\omega)=\int_0^1 dr\, r^3(1-r) S(1-r)
\int_{S^2} d\Omega\,P(\mathbf v)
 S(r(1-\mathbf n\cdot\mathbf v))\prod_i d_i S(n_i d_i).
$$
There is no angular normalization divisor since the spatial difference comes from a unit cube. This is a direct shape variation of the two-point null boundary. No local curvature approximation is used. At zero frequency the angular second moment is isotropic by cubic symmetry. A quarter turn about a cube axis and a third turn about a body diagonal similarly eliminate the spin-two projection at all frequencies. Reflection across the xy plane kills the cross polarization of the oblique test. A shift of the incident wave's phase multiplies D by the cosine of that shift by midpoint symmetry. Reversing e reverses D.

## Two computations and an error bound

Expand each S in even powers. For the coefficient of $\omega^{2m}$ let a,b,c,h be the temporal, x, y and propagation powers divided by two with sum m. Their common factor is
$$
\frac{(-1)^m}{4^m 2^{b+c}(2a+1)!(2b+1)!(2c+1)!(2h+1)!}.
$$
Expand the remaining widths $d_x^{2b+1}d_y^{2c+1}d_z$ by binomials, taking powers i,j,k of the three absolute direction cosines. The radial integral is $\mathrm{B}(4+2h+i+j+k,2a+2)$. Only terms even in each direction survive in $P(1-\mathbf n\cdot\mathbf v)^{2h}$. For a final monomial with absolute powers u,v,w the spherical integral is
$$
\frac{2\,\Gamma((1+u)/2)\Gamma((1+v)/2)\Gamma((1+w)/2)}
{\Gamma((3+u+v+w)/2)}.
$$
These moments are rational plus a rational multiple of π. Exact fractions and Arb evaluation give the polynomial through order twelve. For the original cosine the absolute phase is bounded by $|\omega|(1+\sqrt2)/2$ along the segment because every point lies in the cube. Apply the degree-thirteen Taylor inequality with its zero odd term, then use $|P|,d_i\le1$ and $4\pi\int r^3(1-r)dr=\pi/5$ on the unit interval. The full absolute error from truncation is at most
$$
\frac{\pi}{5\,14!}\left(\frac{|\omega|(1+\sqrt2)}{2}\right)^{14}.
$$
The second evaluator integrates the unexpanded sinc expression by tensor-product Gauss quadrature separately in eight octants. Both orders 20 and 32 pass the comparison.

|ω|Direct derivative|Upper bound on polynomial truncation error|
|---:|---:|---:|
|.5|.000085634918291|6.14 × 10⁻¹⁵|
|1|.000331173701485|1.006 × 10⁻¹⁰|
|2|.00115601378163|1.647 × 10⁻⁶|

The leading coefficient is $+.00034640516813\,\omega^2$. At ω=1 the Arb polynomial and remainder imply $.000331173600<D<.000331173803$. With the [0355 activation probability](../LAW-0355/variation.md) $p_0=781/840-\pi/30$, the fractional slope of a nonzero calibrated loop current is $D/p_0\simeq.00040140216$. With Poisson mean one and loop phase π/2, the mean relative action derivative is $e^{-1}\log(47/45)D/2\simeq2.648939\times10^{-6}$. The corresponding bare matter response to an externally controlled phase derivative replaces the logarithm by 2/47. These assume the same fixed cost per active loop and no strain dependence of the holonomy or occupation weight.

## What this tests in gravity

The full gate derivative is a variation with respect to a **prescribed** metric. As a flat-space source by itself, the gate is incomplete. For example repeat the conditional test at ω=0 with only one positive uniaxial spatial strain $e_{ij}=p_i p_j$. The constant change of volume density cancels in the conditional uniform distribution. The same integral gives $D_{\rm axis}(0)=29/504$, using one third by cubic symmetry and the earlier shape derivative −29/21. A compactly supported conserved tensor would have zero response to a constant metric change, including that component. The missing wall and preparation terms cannot be ignored. The functional also counts a whole null segment in a finished cell. It supplies no causal rule by which individual earlier events learn whether the later endpoint was activated.

The earlier oblique calculation varied an additional *conserved* double derivative at fixed flat data. Its coefficient can still change wave sign. That example's normalized amplitudes ±.09507 or zero at unit frequency have different units, source envelope and polarization normalization from the conditional D here. Equal frequencies alone do not relate their magnitudes. A new coupling to the same dynamical metric that determines emission would need an independently fixed normalization, port stress, preparation law and boundary response. A reciprocal wave test becomes meaningful if one measures the **complete** source's response to an incoming wave and a calibrated reversed source process. In this calculation the response of the gate alone neither proves reciprocity of that apparatus nor predicts its total outgoing strain. A fundamental metric reproducing the measured order probabilities remains allowed.
