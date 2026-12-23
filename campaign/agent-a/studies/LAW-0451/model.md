# H14 · What survives when a phase closes on itself?

## Proposed local rule

A defect in the exchange network is a closed material circuit. The local record is a phase $\theta$ defined modulo $2\pi$. Each link pays a tension cost and a quadratic cost for changing phase along it. The same coefficient weights temporal and spatial phase gradients in the locally comoving frame. A dynamical strain $\phi$ increases spatial stiffness and decreases the cost of storing a fixed phase charge. This last identification is the proposed gravitational mechanism. We take the long-wavelength string directly as a hypothesis. No derivation of such defects or a relativistic continuum from an event network is claimed.

In $\hbar=c=1$ units and signature $(-+++)$, use embedding $X^\mu(\sigma^a)$, induced worldsheet metric $\gamma$, tension $\mu>0$, and

$$
S=-\int d^2\sigma\sqrt{-\gamma}
\left(\mu+\tfrac12 K(\phi)\gamma^{ab}\partial_a\theta\partial_b\theta\right)
-\frac{F^2}{2}\int d^4x\,\partial_\mu\phi\,\partial^\mu\phi,
\qquad K=\frac{e^{2\phi}}{2\pi}.
$$

A single dimensionless strain, the exponential, the period, the two-derivative truncation, positive $F^2$, an ambient flat spacetime and a choice of topology are assumptions. No independent Einstein dynamics. A gauge field appears only as a weak external probe in [the particle test](data.md). Time translation gives total conserved energy. With a local regularization, varying the embedding as well as the fields transfers energy and momentum between the loop and the strain. The scalar equation $F^2\Box\phi=\int\sqrt{-\gamma}\,K'(\partial\theta)^2\delta^4(x-X)d^2\sigma/2$ makes the scalar stress divergence cancel the matter force density. A time-varying external bias or a fixed support can instead do work.

There are two separate records. The winding $N=\oint d\theta/(2\pi)$ is an integer unchanged by continuous evolution on an intact loop with a defined phase. The charge $Q$ generates the global phase shift and follows from the Noether current. It is continuous classically and integer in the compact zero-mode quantization used for the sector test. Winding is not electric charge. Neither quantity counts ordinary orbital revolutions. A spatially uniform circulation can be stationary. Reading it requires a phase reference, modulation or a marker.

## Stability and the mass of the entire loop

First hold the strain uniform. In instantaneous arclength $s$ write $w$ for the proper phase rate and $k=\partial_s\theta$. Permit general shapes. In a transverse material gauge the local energy per lab length is the rest density $\mu+K(w^2+k^2)/2$ multiplied by a transverse Lorentz factor. With $Q=\int Kw\,ds$ in that gauge, Cauchy–Schwarz separately bounds both positive quadratic terms. Define $x=Qe^{-\phi}, y=Ne^\phi$, $S_0=x^2+y^2$. Then

$$
E\ge \mu L+\frac{Q^2}{2KL}+\frac{2\pi^2 KN^2}{L}
=\mu L+\frac{\pi S_0}{L}\ge M=2\sqrt{\pi\mu S_0}.
$$

Both inequalities saturate for a stationary loop of uniform densities at $L_*=\sqrt{\pi S_0/\mu}$. The excess of the reduced energy over $M$ is $\mu(L-L_*)^2/L$. The second derivative at equilibrium is $2\mu/L_*>0$. The two terms scale oppositely at fixed charges. This is the precise escape from a Derrick shrinkage argument. We assumed a string and a surviving compact phase. It does not prove that a smooth microscopic three-dimensional field can create the string core. When $Q=N=0$ there is no such minimum.

There is even a bound when $\phi$ varies. Pointwise $K(w^2+k^2)/2\ge |Kw k|$, but integrated $Q$ and $N$ alone do **not** bound the integral of that product by $|QN|/L$ when the two densities segregate. At fixed inhomogeneous $\phi$ the separate minimized costs are $Q^2/(2\int K ds)$ and $(2\pi N)^2/(2\int K^{-1}ds)$. This weaker statement is all we use there. Field gradient cost, thickness and possible phase slips require their own dynamics.

For a circle the energy radius is $R_*=L_*/(2\pi)$, giving

$$
M R_*=S_0\ge2|QN|,\qquad |J|=|QN|.
$$

The angular momentum follows by integrating tangential momentum $Kwk$ times the radius. Restore $\hbar c$ in $M c^2R_*=\hbar cS_0$. This is the radius of the circulation. **Transverse thickness is absent from the action.** There is no mapping to the earlier short-range force grain. The total stress along the equilibrium string vanishes since $K(w^2+k^2)/2=\mu$. It supplies the balancing tension missing in [0448](../LAW-0448/matter.md). In a localized closed solution the integrated stress-energy transforms as a four-vector. Thus $E_{\rm lab}^2=P^2+M^2$ includes all binding, and motion of the center dilates comoving clock periods by the usual boost factor. This is inherited from the assumed Lorentz action. It corrects two defects of [0450](../LAW-0450/model.md) at that cost.

**How stable is it?** The norm in $M$ implies a single sector cannot lower its classical energy by splitting into pieces conserving both additive charges at common $\phi$, ignoring interactions. Parallel charge vectors saturate the triangle inequality, so $(2,2)$ is marginal against two $(1,1)$ loops in this energy comparison. Angular momentum and reconnection rules are extra conditions. Uniform configurations of any shape and the same length can be static at frozen strain. Their angular momenta need not agree. There is no unique radius for arbitrary shapes. A vanishing phase amplitude, an open end, reconnection, radiation or an extra particle carrying charge changes the argument. Full nonlinear and quantum stability remain open.

## Independent check of shape modes

Use $R_*=1$, $\theta=wt+N\sigma+\psi$, and radius $1+\rho$ in the plane. Dots and primes denote time and angle derivatives. The quadratic density divided by $K$, up to total derivatives, is

$$
\tfrac12(w^2+N^2)\dot\rho^2-wN\dot\rho\rho'
-\tfrac12 N^2\rho^2+\rho(w\dot\psi+N\psi')+\tfrac12(\dot\psi^2-\psi'^2).
$$

For $\exp i(m\sigma-\Omega t)$ and $b=2xy/S_0$ the determinant vanishes at zero and at roots of

$$
f(\Omega)=\Omega^3+b m\Omega^2-(m^2+1)\Omega-bm(m^2-1).
$$

For $m\ge1$, $f(-m)=m(1+b)$ and $f(m)=m(b-1)$. Thus the three roots are real for $|b|<1$ and remain real by continuity at the endpoints. The axisymmetric determinant is proportional to $\Omega^2(\Omega^2-1)$. A transverse displacement obeys $2\mu z_{tt}-2Kwk z_{ts}=0$ in local rest coordinates. Its two characteristic speeds are zero and $-b$. This is spectral stability at frozen strain, with possible secular degeneracies. [The replay](loop.log) tests 200 mode triplets. At $Q=1,N=2,\phi=0,m=2$ the three signed frequencies in breathing units are −2.777896, −.851464 and 2.029360. The zero modes are physically important. Winding protects the label more strongly than the shape.
