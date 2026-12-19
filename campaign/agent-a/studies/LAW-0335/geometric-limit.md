# Analytic shear limit for the unit slab

After scoring [the direct shape calculation](geometric.md), the measured approach to one suggested a boundary expansion. The following derivation uses no fitted constants. Keep the conventions and the linear-in-time shear profile of that calculation. Put $k=π/24$, $z=kρ(T^2-r^2)^2$ and $P=7T^4-28T^2r^2+5r^4$.

The integrand in the spatial integral obeys

$$
4πρr^2\overline V_2F'(z)=\frac{π}{90}rP\,\partial_r F(z).
$$

At r=T the integrated endpoint is $-8π T^5/45$, exactly canceling the explicit moving-boundary term. At r=0 the endpoint is zero. Differentiating rP leaves $7T^4-84T^2r^2+25r^4$. Change variables to $y=T^2-r^2$ and interchange the integrals. The ε² coefficient becomes

$$
\mathcal A_{2,\rm shear}=\frac{4πρ^{3/2}}{90\sqrt6}\int_0^1 H(y)F(kρ y^2)\,dy,
$$

$$
H(y)=\int_{\sqrt y}^1
\frac{(1-T)(-52T^4+34T^2y+25y^2)}{2\sqrt{T^2-y}}\,dT
=\sqrt{1-y}\left(-\frac{13}{10}+\frac{y}{60}-\frac{299y^2}{30}\right)
+\frac{45y^2}{4}\operatorname{arcosh}(1/\sqrt y).
$$

For example, the moments $I_n=\int_{\sqrt y}^1 T^n/\sqrt{T^2-y}\,dT$ satisfy $nI_n=\sqrt{1-y}+(n-1)y I_{n-2}$ for n≥2. Expanding H at zero gives

$$
-\frac{13}{10}+\frac{2y}{3}+y^2\left(-\frac{45}{8}\log y-\frac{157}{16}+\frac{45}{4}\log2\right)+\frac94y^3+O(y^4).
$$

The Mellin moment of F is $M(p)=\int_0^∞ z^{p-1}F(z)dz=-Γ(p)(p-1)(2p-3)(2p-1)/3$ for p>0. Thus

$$
\int_0^∞ y^n F(kρy^2)dy=\frac{M((n+1)/2)}{2(kρ)^{(n+1)/2}}.
$$

The n=0,1,2 powers vanish. Differentiation at n=2 evaluates the log term with $M'(3/2)=-2Γ(3/2)/3$. The cubic uses $M(2)=-1$. The exponential tail beyond any fixed positive y is negligible, and the integrated fourth-order remainder has magnitude $O(ρ^{-5/2})$ before the prefactor, by absolute integrability of the fourth moment. Consequently

$$
\boxed{\mathcal A_{2,\rm shear}=1-\frac{144}{5\sqrt6\,π\sqrtρ}+O(ρ^{-1}) .}
$$

This is the mean-action coefficient for one homogeneous profile with fixed proper density on a slab. Its limiting normalization agrees with the bulk Einstein–Hilbert coefficient by direct calculation. The leading correction involves the slab scale. Treating it as a universal momentum-dependent graviton form factor would require additional dynamical and boundary arguments.
