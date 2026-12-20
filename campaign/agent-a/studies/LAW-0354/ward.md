# How fast must vacuum stress noise fall?

[Exact finite checks](ward.py) · [Results](ward.log) · [Stress spectral decomposition, Karateev, Eqs. 3.49–3.50](https://arxiv.org/pdf/2012.08538#page=22)

## Conditions and the null cone

This independent audit tests the scale claim for the **source**, before gravitational propagation. Use four flat dimensions, signature +−−−, a translation-invariant state, and a Hermitian symmetric conserved local tensor. Assume that its connected Wightman covariance is a positive tempered matrix measure in Fourier space, Lorentz covariant with the forward spectrum condition and no atom at zero four-momentum. Use the real part for symmetrized readings. Positivity is required for the full tensor, including mixed components. A positive scalar noise spectrum for energy alone would be insufficient.

Write $p=(E,\mathbf k)$, $k=|\mathbf k|$, $s=E^2-k^2$. On every positive-mass orbit the rest-frame Ward identities remove the time components. Rotational invariance splits the spatial symmetric tensor into its trace and traceless parts with nonnegative weights. Boosting, the spatial projector becomes $Q^{\mu\nu}=p^\mu p^\nu/s-\eta^{\mu\nu}$. Its 00 entry is $k^2/s$. The two orthogonal projector entries 0000 are respectively $k^4/(3s^2)$ and $2k^4/(3s^2)$. Absorb their coefficients apart from $k^4$ into a positive measure $d\mu(s)$.

At $s=0$, division by s is invalid. Fix a nonzero null p. Transversality puts each covariance column in the symmetric square of the span of $p,e_1,e_2$, with transverse unit spatial vectors $e_i$. Null rotations send $e_i\mapsto e_i+a_i p$. Invariance $D W D^\dagger=W$ of a positive matrix W forces D on its range to be similar to a unitary operator, by conjugating with the square root of W restricted to that range. These rotations act by unipotent matrices, so must act as identity there. The only symmetric tensor fixed by both shears is proportional to $p\otimes p$. Thus the null contribution also has the $k^4$ factor and can be included as an atom at $s=0$. The Lorentz-invariant shell measure is $d^3k/(2E)$, up to normalization. Local finiteness on a compact annulus away from $k=0$ excludes a divergent effective measure near the cone.

## An inequality for two independent windows

Take Gaussian averages of unit integral at one center in the same rest frame. Let a be the time standard deviation and b the spatial standard deviation in each direction, $x=a^2$, $y=b^2$. With an overall positive convention C,

$$
V(x,y)=C\int d\mu(s)\int_0^\infty
\frac{k^6 e^{-sx-(x+y)k^2}}{\sqrt{k^2+s}}\,dk .
$$

Introduce the positive Laplace integral for $1/\sqrt{k^2+s}$, perform the k integral and put the Laplace parameter equal to $(x+y)u$. This gives

$$
H(x,y)=(x+y)^3 V(x,y)
=\frac{C\Gamma(7/2)}{2\sqrt\pi}
\int d\mu(s)\int_0^\infty
\frac{e^{-s[x+(x+y)u]}}{\sqrt{u}(1+u)^{7/2}}\,du .
$$

Every mixed derivative of order n has sign $(-1)^n$ or vanishes. If the support starts at $s_0$, then for $t=L^2$, $\lambda>1$,

$$
\frac{\sqrt{V(\lambda^2t,\lambda^2t)}}{\sqrt{V(t,t)}}
\le \lambda^{-3} e^{-s_0(\lambda^2-1)t/2},\qquad
V(4t,t)\le e^{-3s_0 t} V(t,4t)
\le e^{-3s_0 t}\frac{8}{125}V(t,t).
$$

The covariance at two width pairs equals V evaluated at the midpoint of their **squared** widths. Cauchy–Schwarz in the Laplace representation bounds H at that midpoint by its endpoint geometric mean. Hence

$$
0\le {\rm corr}_{12}\le
\left[\frac{2\sqrt{(x_1+y_1)(x_2+y_2)}}{x_1+y_1+x_2+y_2}\right]^3.
$$

This assumes finite nonzero variances. A linear improvement $A(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\phi$ of a free massless field saturates the scale bounds in the covariance class. A pure improvement carries no total energy for decaying data. Adding the ordinary scalar stress restores a translation generator and adds faster-decaying vacuum noise. No interacting matter spectrum is assumed to attain equality.

## An exact rival and its price

Drop boost invariance of the state. Expand a canonical massless scalar about a constant gradient $\Phi=v\,u\cdot X+\phi$, with unit timelike u and spacetime coordinate X. The linear stress is
$v(u_\mu\partial_\nu+u_\nu\partial_\mu-\eta_{\mu\nu}u\cdot\partial)\phi$.
Its divergence is $v u_\nu\Box\phi=0$. Its covariance is positive and has null support. In the preferred rest frame the energy fluctuation is $v\partial_0\phi$. Integrating $v^2 k^2$ against $d^3k/[(2\pi)^3 2k]$ gives $V_{\rm lin}=v^2/[8\pi^2(x+y)^2]$. The full free-field answer adds the quadratic vacuum variance, scaling as $L^{-8}$ at equal widths. In the Gaussian state the mixed odd moment vanishes.

|Source normalized at $a=b=L$|RMS at both widths doubled|Correlation with doubled widths|Variance at time doubled|Variance at space doubled|
|---|---:|---:|---:|---:|
|Lorentz-invariant null improvement|1/8|64/125|8/125|8/125|
|Preferred gradient, linear term|1/4|16/25|4/25|4/25|
|Four-dimensional scalar white noise|1/4|16/25|1/2|1/8|

After matching one amplitude the latter two have identical covariance for **all** concentric isotropic Gaussian windows. Independently varying the time and spatial widths breaks the degeneracy. White scalar noise is a statistical comparator and has no conserved tensor completion assumed here.

The gradient carries stiff background density and pressure $\rho=p=v^2/2$. If this energy alone cannot exceed $3 M_{\rm red}^2 H_*^2$, then formally inserting $a=b=1/H_*$ bounds its linear RMS divided by that critical density by $H_*/(4\sqrt3\pi M_{\rm red})$. This is a flat-space scale diagnostic. Extending through a cosmological horizon would require a curved solution and evolving state. A constant counterterm cannot remove the background enthalpy.

**Scope.** A random constant multiplying the metric contributes a zero-momentum atom even after ensemble mean subtraction. It bypasses the bound. A contact distribution supported at coincident points has polynomial Fourier transform and cannot be added independently to the forward-spectrum Wightman measure. Local time-ordered counterterms and retarded response still require their own prescription. The bounds do not address nonsmooth windows, moving centers, sampling along only one worldline, gravitational transfer poles or finite-temperature media. The clock and ruler widths are independent supplied scales. This audit tests covariance shapes and does not derive those scales from an order.
