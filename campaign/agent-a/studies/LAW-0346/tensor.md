# The temporal tensor coefficient from a moving causal cone

[Protocol and recovery note](tensor-plan.md) · [JavaScript evaluator](tensor.js) · [Output](tensor.log)

The full four-layer mean recovers **one** Einstein coefficient in an ordered limit of flat homogeneous tensor perturbations. The short-window response has the opposite sign. Only the temporal quadratic coefficient is determined. This calculation does not establish the spatial term, light speed, ghost absence, the Newton potential or a retarded prescription.

## Geometry of the variation

In units $k=1$ take $ds^2=-dt^2+dx^T\exp(2\epsilon D t)dx$ with D a fixed real traceless symmetric three-matrix, $\operatorname{tr}(D^2)=1$. The volume element is exactly unchanged. Constant offsets of t are removable by unit-determinant spatial coordinate changes, so put the midpoint of each endpoint pair at zero. The Einstein scalar is $R=\epsilon^2$ by summing the squared directional expansion rates and the square of their sum. The extrinsic-curvature trace vanishes. This supplies the benchmark and a constant-anisotropy null. The histories have different boundary shapes. Treat the calculation as the long-wavelength time derivative coefficient under a prescribed time window.

First take pair duration $T=1$ and displacement magnitude $0<r<1$, $z=1-r^2$. The causal interval at intermediate time $t=s-1/2$ is the intersection of two reachable bodies, of unperturbed radii $s$ and $b=1-s$. The support of the first in unit direction n is the integral from $-1/2$ to t of $\|\exp(-\epsilon D u)n\|du$. At each time this is just the maximal projection of the allowed velocity on n. With $I=-sb/2$ and $J=s^3/3-s^2/2+s/4$, the first two perturbations of the support are
$$
 h_1=-I n^TDn,\qquad h_2=J[n^TD^2n-(n^TDn)^2/2].
$$
For radial displacement at fixed direction, minimize the support divided by the cosine of the angle to that direction. The minimizing tilt to first order is $-\epsilon\nabla h_1/s$, so the radial coefficients are $\delta_1=h_1$ and $\delta_2=h_2-|\nabla h_1|^2/(2s)$. Averages over common rotations of the endpoint and section give
$$
 m=\langle\delta_2\rangle=4J/15-2I^2/(5s),\qquad
 v=\langle\delta_1^2\rangle=2I^2/15 .
$$
These follow from the isotropic second and fourth moments of n. For the second body swap s and b and flip the sign of I. At fixed pair displacement the first variation of interval volume vanishes by time reversal and endpoint exchange. Thus averaging its second variation commutes with evaluating the layer derivative.

## Two cone boundaries

For $a=(1-r)/2<s<1-a$ define
$$
 c=\frac{r^2+s^2-b^2}{2rs},\quad
 c_s=\frac{s^2-r^2+b^2}{2rs^2},\qquad u=\frac{r^2-s^2-b^2}{2sb}.
$$
Here $c_s$ differentiates the cap at **fixed** b. Divide slice volume by π. Vary the first indicator of a ball using its shell delta distribution times $\delta_2$ plus half the radial derivative of the shell times $\delta_1^2$. Applying the cap area $2s^2(1-c)$ and its derivative gives
$$
 A=2s^2(1-c)m+v[2s(1-c)-s^2c_s].
$$
The two moving shells give the intersection-circle measure $2sb/r$ times the covariance of their first shifts. Under rotations the traceless quadratic harmonic gives the Legendre factor $(3u^2-1)/2$ and the opposite signs of I contribute a minus. This term is
$$
 B=-\frac{2sb}r v\frac{3u^2-1}{2}.
$$
In the contained region $0<s<a$ the full smaller sphere gives $C=4s^2(4J/15-4I^2/(15s))$. At the switch the cap loss starts quadratically in penetration depth. Shifting that switch over an interval of width $O(\epsilon)$ adds no quadratic correction. The radii 0 and 1 are handled by limits. The $1/r$ shell factors are integrable against the spatial volume measure. For smooth strictly convex deformations the near-concentric region $r=O(|\epsilon|)$ has measure $O(|\epsilon|^3)$ with bounded integrands.

Integrating the polynomials in s, including both ends by symmetry, gives
$$
 2\int_0^a C\,ds+\int_a^{1-a}(2A+B)\,ds
 =zF(z)/24,\qquad F(z)=4/45-z/10-z^2/36 .
$$
Restoring duration T, put $r=|\Delta x|/T$, $\alpha=\pi/24$. Then $V_0=\alpha T^4 z^2$ and the orientation-averaged $\epsilon^2$ coefficient is $V_2=\alpha T^6 zF(z)$. The evaluator checks this reduction independently at six radii.

## Temporal kernel and edge terms

The mean row uses $W(y)=e^{-y}(1-9y+8y^2-4y^3/3)$ at $y=V$. The outer reachable body has $I=0$ and $J=T^3/12$ over the full pair. Hence its volume contributes $4\pi T^5/45$ to the second-order pair count since $W(0)=1$. The interior contributes
$$
 2\pi\alpha T^9\int_0^1\sqrt{1-z}\,zF(z) W'(\alpha T^4z^2)\,dz .
$$
Integration by parts cancels the outer term exactly. The net pair coefficient is $-\pi T^5\int_0^1 G(z)W(\alpha T^4z^2)\,dz$ with $G=(\sqrt{1-z}F)'$. Use the curvature normalization $-2B1$, whose pair multiplier is $-8/\sqrt6$ in these units. The sharp past depth L gives
$$
 K(L)=\frac{2\pi L^6}{\sqrt6}\int_0^1G(z)e^{-Y}\frac{2-10Y+4Y^2}{3}dz,\qquad
 Y=\alpha L^4z^2.
$$
Differentiating in L verifies the primitive. The mean over a slab of duration L is $L^{-1}\int_0^L K(x)dx$, incorporating the triangular weight of all pairs.

Put $s=L^2z$. The zeroth and first moments of $e^{-\alpha s^2}(2-10\alpha s^2+4\alpha^2s^4)/3$ vanish by the Gaussian integral recurrence. Its second moment is $\Gamma(3/2)/(3\alpha^{3/2})$. On $z\le1/2$, $G=G_0+G_1 z+z^2/16+O(z^3)$ with bounded remainder coefficient. The other half has an integrable endpoint singularity times exponential suppression. Consequently
$$
 K(L)=\frac{2\pi}{16\sqrt6}\frac{\Gamma(3/2)}{3\alpha^{3/2}}+O(L^{-2})
 =1+O(L^{-2}).
$$
The slab average also tends to one. At fixed depth a slowly varying scalar profile multiplying D can first be Taylor expanded about each midpoint. Its constant part is removable, so the leading quadratic term is precisely the squared time derivative times this coefficient. The large-depth limit here is **after** the derivative expansion. Interchanging these limits needs a separate uniform estimate. There is no certified mass spectrum or dispersion relation in this test.

## Checks and scope

The JavaScript computation uses the nonsingular substitution $x=L^2(1-\sqrt{1-z})$, with x truncated at 24 when necessary. In the omitted region $Y\ge24^2\pi/24$. Calculations at 64 and 96 nodes per panel agree within $10^{-5}$. These are floating-point checks of an analytical result. Both estimates first pass the 1% gate at depth 32 on the tested grid. At depth 2 they are −.15847 and −.35974. At 128 they are 1.00023 and .99977. The short-window result cautions against interpreting the leading unweighted pair count as a kinetic term. The finite shear test on de Sitter uses different histories and finite amplitudes.

Replay with **node tensor.js** and compare to tensor.log. The JavaScript evaluator ran under V8 after loss of the original execution environment. The integral reduction and limit are analytical. The normalization, patch and clock are supplied. Equal-record metric alternatives remain possible.
