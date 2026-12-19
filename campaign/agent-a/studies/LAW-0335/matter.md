# What electrical data can predict about gravity

[Original forecasts](plan.md) · [Heat kernel calculation](determinant.py) · [Results](determinant.log) · [Independent spectral completion](pencil.md) · [Mass-change forecast](response-plan.md)

## One field and one regulator

Let $M=m^2$. For a unit-charge **complex** scalar, use the Euclidean operator $-D^2+M+\xi R$ and effective action $-\int_{\Lambda^{-2}}^\infty dt\,{\rm Tr}\exp(-t\mathcal D)/t$. Take the connection and metric as sources. Integrating over them later requires a new dynamical assumption, gauge fixing, and a stationary background. We cancel the volume tadpole. In particular there is no unsourced flat-space solution assumed in the presence of the bare vacuum loop. We set independent kinetic terms to zero in the primary calculation. See [Visser on induced gravity](https://arxiv.org/abs/gr-qc/0204062) and [Codello and Zanusso on nonlocal form factors](https://arxiv.org/abs/1203.2034).

Use $x=q_E^2$, $w=u(1-u)$, brackets for the uniform integral from 0 to 1 and
$I_j(M)=\int_{\Lambda^{-2}}^\infty dt\,e^{-Mt}t^{-j}$, $J_j=\langle I_j(M+wx)\rangle$. Bare I has argument M. The tensor, photon and local Einstein coefficients are

$$
\frac{K_2(x)}x=\frac{(I_3-J_3)/x-\xi I_2}{32π^2},\qquad
 B(x)=\frac{\langle(1-2u)^2 I_1(M+wx)\rangle}{16π^2},\qquad
 c=\frac{(1/6-\xi) I_2}{32π^2}=\frac1{32π G_{\rm ind}} .
$$

The transverse photon Hessian is $xB$. The metric vertex is $T/2$ with polarization norm one. The second variation of the proper-time trace contains a negative two-vertex term and a local second-variation term. In a half-density basis the transverse first vertex is $-p_i e_{ij}p_j + (\xi-1/4)x\,{\rm tr}\,e$. Gaussian contractions with variance $1/(2t)$ give $1/(2t^2)$ for traceless e. For the transverse trace $e_{ij}=\delta_{ij}/\sqrt3$ they give $(5/4-3bz+3b^2z^2)/t^2$, $b=\xi-1/4,\ z=tx$. For the connection, the transverse momentum vertex has squared average $2/t$. The local terms have at most two derivatives. The constant cancels by stationarity and gauge invariance. The linear curvature coefficient follows by integrating the heat trace term $t(1/6-\xi)R$. Indeed $x(aP_2+b_0P_0)$ contains $(2a+b_0)q_\mu q_\nu q_\rho q_\sigma/(3x)$, so analyticity of the transverse kernel forces $b_0=-2a$. It does not determine a. The trace result is

$$\frac{K_0(x)}x=-2c-\frac{\frac54(J_3-I_3)/x-3bJ_2+3b^2xJ_1-(-5/24-3b)I_2}{16π^2}.$$

Integrating $\partial_u[(1-2u)I_2(M+wx)]$ shows $16π^2 B=2(I_2-J_2)/x$. Since $\partial_M I_j=-I_{j-1}$ this yields

$$\boxed{-4\partial_M[K_2(x)/x]=B(x)-6\xi B(0)}.$$

Subtract the same equation at a second momentum to remove improvement. A mass-independent Einstein term survives in c but cancels in the derivative. An added $.002Mx$ in $K_2$ shifts the one-point test by −.008 and cancels from the two-point version. A term proportional to $Mx^2$ would survive that subtraction. No claim of uniqueness follows. At Λ=8 both mass grids pass the centered-difference and real-quadrature checks. Arb enclosures control integration arithmetic on the stated half-plane. The finite differences check implementation, leaving the derivative proof analytic.

## Stability of the candidate inverse

$(I_3-J_3)/x$ is strictly decreasing from $I_2/6$ to zero by the proper-time integrand $(1-e^{-twx})/x$. Thus a positive c can coexist with a spacelike zero. At $x=\Lambda^2$ the critical ξ is .127933771760574 for M=1 and .132455055950737 for M=4. At ξ=.15 the tensor zeros are 21.23876 and 26.55047, **inside** the window. At 1/12 the extrapolated zeros exceed 230. At 1/6 the induced Einstein slope vanishes, and at 1/5 it is negative. Gauge spectra are unchanged across all these choices. The vacuum contribution $-I_3/(16π^2)$ equals −12.57993 and −11.53623 in the same units, requiring separate tuning. This is an effective response calculation without a proof of high-energy stability.

For a timelike pair with $v=\sqrt{1-4M/s}$, the rest-frame current is $\sqrt s\,v\,n_i$ and the stress is $s[v^2n_i n_j+(4\xi-1)\delta_{ij}]/2$ up to overall sign. The isotropic fourth moment of n and the weight $v/(16π^2)$ yield

$$ρ_2=\frac{s^2v^5}{1920π^2},\quad
ρ_0=\frac{v[(1-6\xi)s+2M]^2}{192π^2},\quad
ρ_J=\frac{sv^3}{48π^2}.$$

Consequently $40ρ_2=(s-4M)ρ_J$ and $-4\partial_Mρ_2=ρ_J$. In the [hard-cut alternative](pencil.md) all three cuts are positive. The inverse depends on an independent local coefficient. An unstable choice passes the low-window filter despite a pole at 35.92378. A second improvement gives the same current, shear and first dispersive trace reading but changes the next trace coefficient by 12.99%. Even two trace readings allow a rival with a local curvature term and 3.23% discrepancy at a third scale. Two discretized spectral edges failed the original quadrature refinement test. The hard cut and proper time are different completions, with no matching imposed between their local coefficients.

## The most restrictive test here

For a minimally coupled complex field with a planar cut in this proper-time scheme, $\eta=S/A=I_2/(24π)=1/(4G_{\rm ind})$. This equals twice the real-scalar heat-kernel result. For nonzero ξ the gravitational coefficient instead has a factor $1-6\xi$, a [contact-term issue](https://arxiv.org/abs/1502.03758). These statements neither select the entropy of a finite diamond nor prove that its regulator is the same. Test that very identification in units $\ell=\rho_0^{-1/4}$, $\Lambda\ell=1$:

$$\boxed{\Delta(\eta\ell^2)=-2π\int_0^{1/16} B(0,M)\,d(M\ell^2)=-.00267438404.}$$

This difference eliminates any fixed bare area coefficient. The integrable endpoint diverges logarithmically in B. The number is obtained independently from the photon integral and the proper-time endpoint difference. It is a **continuum calibration transferred to the order**, without a photon measurement on that order.

[Massless analysis](ar.md) fixes the eight host orders and rank functions. In [response.py](response.py) use $K_0=\sqrt{\rho/6}\,L/(2π)$ for the retarded link matrix L and $K_M=(I+M K_0/\rho)^{-1}K_0$. This K is the matter propagation matrix, distinct from the metric Hessians above. [Forward and backward substitution](response.cpp) check residuals against direct sparse action. The first driver stopped on a missing reporting field for the parent link count, now explicitly carried along. Each mass gets its own commutator and positive spectral part, deleting no host. Independently charged real components mean two equal real entropies in the free zero-field limit. No gauge-edge entropy is included. [All trials](response.dat) · [Paired differences](shift.log)

|Interior n|Rank rule|Mean change|95% Student half-width|Forecast contained|
|---|---|---:|---:|---|
|16,28,48|A|+.004549|.003450|No|
|16,28,48|B|+.001160|.001201|No|
|80,128,224|A|+.001272|.001196|No|
|80,128,224|B|+.001935|.000713|No|

**Decision.** Both primary intervals exclude the predicted decrease. B still includes zero. Samples are paired over eight hosts, with no correction for scanning windows. This rules out this literal finite-resolution transfer under the registered gate. It does not refute the continuum identity. The cutoff changes the observable subspace as the mass changes. Finite-size entropy, algebra variation, source normalization and true dynamics are still confounded. A fixed measured algebra independent of the mass, and a direct gauge insertion on those same links, would test them separately.
