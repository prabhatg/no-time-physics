# How a proper endpoint window changes the lapse equation

[Plan](clockplan.md) · [Evaluator](clock.py) · [Scores](clock.log) · [Parent notation and stationary assumptions](../LAW-0370/stationary.md)

I received the optical action, the geometric clock proposal and the parent reference calculation. The direct variation, reduced integral and leading sign analysis were obtained before sharing them with the primary evaluator. The primary evaluator suggested testing the exact identity at η=−6 and the balanced window. Both calculations used the same physical ansatz. The second asymptotic coefficient below corrects an unsuccessful prediction.

## Constant lapse and mixed response

Let $G_j(t)=(1-jt)1_{0<t<1}$, with $0\le j\le1$. Multiply the reference optical time $T$ by the symmetric power mean
$$
 M_\eta=\left[\tfrac12(e^{\eta\phi_x}+e^{\eta\phi_y})\right]^{1/\eta}.
$$
At zero exponent take the continuous geometric mean. More generally, any twice differentiable symmetric, degree-one homogeneous rate mean with the same logarithmic quadratic expansion gives the same result. The lapse is $e^\phi$. Both endpoints follow stationary worldlines. A comparison prescription for their proper rates, an optical geometry, a time orientation and a window scale are inputs.

For uniform φ, scale temporal and spatial separations by $e^\phi$. The relative four-volume contributes $e^{-4\phi}$, the endpoint measures $e^{8\phi}$. The proper diamond argument and $G_j$ have their original functional forms at the original density. The spatial curvature term carries two extra separation powers. Consequently
$$
 U(\phi)=e^{4\phi}U(0),\quad F(\phi)=e^{2\phi} f,\quad b=2f .
$$
One proper volume subtraction cancels the homogeneous term. Its absolute magnitude still has to be set. The mixed block gives $\gamma=1$ for a nonsingular dust response. The zero-lapse coefficients $f,H$ retain the parent values for the reference shift path. These are bulk long-wavelength statements at fixed finite window.

## Moving the endpoint boundary

Keep the optical spatial metric flat and the shift zero. Use the spatial midpoint X, separation $r=Tv$, $w=v^2$, unit direction n, $g=\nabla\phi(X)$ and $L=\Delta\phi(X)$. At second derivative order,
$$
 \log M_\eta=\phi+\tfrac18r^2(n^i n^j\partial_i\partial_j\phi+\eta(n\cdot g)^2).
$$
The endpoint measure is $e^{8\phi}[1+r^2 n^i n^j\partial_i\partial_j\phi]$. The conformal factor changes the volume inside the fixed optical diamond. In the diamond rest frame of duration τ, uniform integration gives $\langle t^2\rangle=\tau^2/60$ and $\langle x_i^2\rangle=\tau^2/30$ by integrating balls of radius $\tau/2-|t|$. Boosting the second moment parallel to n and averaging over n gives $\langle x_i x_j\rangle=\delta_{ij}T^2(2-w)/60$. Odd terms vanish by inversion. Therefore, after direction averaging, the relative correction to diamond volume is $T^2(2-w)(2L+8|g|^2)/60$.

Rescale $t=e^\phi T$ at each midpoint. Put $z=\pi\rho t^4(1-w)^2/24$, $W_1=z W'(z)$ and $D=t\partial_t$. After factoring out the pair prefactor, $e^{2\phi} t^5 w\,dt\,dv$, the derivative terms are
$$
 G_j\left[\left(\frac{wW}{3}+\frac{(2-w)W_1}{30}\right)L+
 \frac{2(2-w)W_1}{15}|g|^2\right]+
 (DG_j)\frac{wW}{24}(L+\eta|g|^2).
$$
Integrate L by parts, giving $-2|g|^2$. Move D onto the other factors, taking $DG_j$ to $-(6W+4W_1)$ in place of W under the window integral. This includes the hard upper edge. Using the parent $\mathcal I$,
$$
 c=4\mathcal I\left[-\frac{2+3\eta}{12}w^2 W+
 \left(\frac{2w-w^2}{15}+\frac{(2-\eta)w^2}{6}\right)W_1\right].
$$
With $W_1=-(1-w)\partial_v W/(4v)$ both boundaries vanish on radial integration by parts. Subtracting the parent $3f$ gives
$$
 \boxed{\Delta_c=c-3f=\mathcal I\left[\frac{1-w^2-\eta(w^2+3w)}{6}W\right]}.
$$
In particular $\Delta_c(-6)=\tfrac52(H-f)$ identically for this reference shift. This last relation follows by matching the integrands, so it needs no extrapolation in density.

For a separate direct check the program expands at fixed T before any rescaling. Relative to the parent c integrand the additional two terms are
$$
 4w\left[\frac{(\eta-16)wW}{24}-\frac{(1+2w)W_1}{15}\right]DG_j-
 \frac{w^2W}{6}D^2G_j.
$$
At the upper edge $DG_j=-jt\,1_{t<1}-(1-j)\delta(t-1)$ and $D^2G_j=-jt\,1_{t<1}+\delta(t-1)-(1-j)\delta'(t-1)$ for positive t. Keeping the derivative of the delta is essential.

## Independent numerical check and correction

Putting $y=t^2(1-w)$ and integrating r first yields
$$
 \Delta_c=-\frac{\pi\rho^{3/2}}{3\sqrt6}\int_0^1 W(\pi\rho y^2/24)\sqrt{1-y}\left[
 y\left(1-\frac{j(2+y)}3\right)-\eta(1-y)\left(1-\frac{j(4+y)}5\right)\right]dy .
$$
At densities 1,16,256 the maximum absolute discrepancies with the original 80 by 80 quadrature including edge terms were below $2.0\times10^{-12}$ in $\Delta_c$ and $1.7\times10^{-13}$ in f. Floating discrepancies are platform dependent. The reduced rule uses complex ball quadrature with $h=\sqrt{1-y}$. For $\sqrt{\pi\rho/24}\,y>32$, $|W|<10^{-400}$, and $y\operatorname{atanh} h\le1$ bounds the logarithmic term in f. The omitted upper h strip for f is narrower than $2^{-239}$ and the integrand on it is bounded by $10^6$. The combined score extended the deleted strip precision from 240 to 300 bits after a radius failure on f at 2^80 (about 4.6e−30 before multiplying by density). A 300-bit pass with $10^{-64}$ absolute tolerance missed the scaled radius target at $2^{80}$. Repeating with 420 bits and $10^{-88}$ met the target in every case. The log prints rounded values.

Expand the weight multiplying W near y=0. The coefficient of $y^3$ is $(2j-1)(2+\eta)/16$, that of $y^4$ is $(8j-6)(8+3\eta)/768$. The other end contributes exponentially little as density increases. For $\lambda=\pi\rho/24$ the extended monomial integrals are
$$
 \int_0^\infty y^n W(\lambda y^2)dy=\tfrac12\lambda^{-(n+1)/2}\mathcal M((n+1)/2),
 \qquad \mathcal M(p)=-\tfrac43\Gamma(p)(p-1/2)(p-1)(p-3/2).
$$
The first three moments vanish. The original estimate used $\mathcal M(5/2)=-2\sqrt\pi$ in error. The correct value is $-3\sqrt\pi$. This gives
$$
 \Delta_c=(2+\eta)\frac{(2j-1)\sqrt6}{\pi\sqrt\rho}
 +\frac{3(8+3\eta)(8j-6)}{4\pi\rho}+O(\rho^{-3/2}).
$$
For the hard geometric clock $\Delta_c<0$ at sufficiently large density, violating scalar positivity in the parent pole class. The taper reverses the scalar sign but has $H<f$ then. At η=−2 the first term vanishes and the sign still follows $2j-1$ for j=0,1. The sign tests passed at all 50 high-density settings. The original second coefficient missed the scaled error tolerance in all 30 precision tests. After correction the maximum scaled residual was below .00037 at $2^{36}$ and below $9\times10^{-11}$ at $2^{80}$. This corrected agreement is a convergence check.

By the η=−6 identity a mixture enforcing $H=f$ at large density has $(2j-1)\sqrt6/(\pi\sqrt\rho) =15/(4\pi\rho)+O(\rho^{-3/2})$. It gives $\pi\rho\Delta_c\to-3(6+\eta)/4$. Thus the stationary calculation alone leaves a family of endpoint means with distinct scalar responses. It does not select one from matter dynamics.
