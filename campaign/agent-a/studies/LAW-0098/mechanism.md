# The proposed six-dimensional source of stiffness

## Degrees of freedom and conventions

Use ℏ=c=1, signature (−+++++), unit coordinate periods for u,v, S the inverse square root of the reference area, and Mp the reduced 4D Planck mass. A model action is

$$
I=\int d^6X\sqrt{-G}\left[
\frac{M_6^4}{2}R_6-\Lambda_6-\frac{F_{AB} F^{AB}}{4g_6^2}
-\frac12\sum_i f_i^4 (\partial\theta_i)^2
+{\cal L}_{\rm neutral}+{\cal L}_{\rm gauge}+{\cal L}_{\rm probe}
\right].
$$

Take M₆⁴=Mp²S². The neutral sector comprises free complex scalars with operators −□+m² and Dirac fields with the usual first-order kinetic operator and constant 6D masses. Internal phases shift the Fourier indices on each cycle. The gauge sector supplies independent visible currents and a homogeneous SU(2) test background. The magnetic flux U(1) supplies the family wave functions. Assigning the compact vector directly to electric charge failed in [LAW-0097](../LAW-0097/README.md). We retain the independent electric current. Fermion boundary twists are internal phases with a common spin structure.

Let x=exp(p), τ=L(z+i exp(s)), L=2.6204687982390857, and

$$
ds_6^2=x\,ds_4^2+\frac{|du+\tau dv|^2}{S^2 x\operatorname{Im}\tau}.
$$

The determinant of the internal unit-area matrix h is one. The two lengths at zero shear are 1/(S√(x Im τ)) and √(Im τ/x)/S. The Einstein reduction gives the kinetic bracket (∂p)²+Tr[(h⁻¹∂h)²]/4 inside the Mp²/2 convention. Substituting h gives the positive target metric diag(1,1/2,exp(−2s)/2). Canonical displacements at the target are Mp times (p,s/√2,z/√2). We retain all three curvatures and evolve the reflection plane plus a linear shear perturbation.

Use Fᵤᵥ=2π×3 for unit internal charge, g₄=g₆S=1, and θ₁=2πu, θ₂=2πv. Both angles have period 2π. The determinant yields x/S² and the internal inverse metric yields S²x times h⁻¹. Therefore in units S⁴

$$
V=a x+x^2[w_1(e^s+z^2e^{-s})+w_2e^{-s}]+c x^3+D,
$$

where a=Λ₆/S⁶, w₁=2π²L(f₁/S)⁴, w₂=2π²(f₂/S)⁴/L, c=18π². Actual vacuum energy is S⁴V. Winding gradients and flux are homogeneous. Probe-induced local distortions of those fields have been neglected. The calculation tests the averaged equations of the reduction. Massive Fourier modes, localized stresses and Wilson-line dynamics could invalidate that truncation.

## Nonlocal quantum stress

A real boson contributes one half the trace of a logarithm. Write it as a proper-time integral, integrate over four Euclidean momenta, and Poisson resum the remaining momentum pair. The zero winding term is a local bulk term subtracted in the chosen prescription. The finite coefficient at x=1 follows from −1/[2(4π)³] times the area and the integral of t⁻⁴ exp(−m²t−d²/(4t)). At m=0 the integral is 128/d⁶. Restoring x and using a dimensionless mass μ=m/S gives, per physical determinant degree,

$$
D_\pm=\pm\frac{x^4}{\pi^3}\sum_{n\ne 0}
\frac{\cos(2\pi n\cdot\theta)}{d_n^6}
F\left(\mu d_n/\sqrt{x}\right),\quad
d_n^2=\frac{|n_1+\tau n_2|^2}{\operatorname{Im}\tau},\quad
F(t)=t^3 K_3(t)/8.
$$

The plus sign is fermionic. θ here denotes boundary twists in cycles. A complete set of k equally spaced short-cycle twists projects the sum to k dividing n₁. Long-cycle twists 0 and 1/2 preserve reflection. A 6D Dirac field counts eight and a complex scalar two. These free determinants use no magnetic coupling. Adding charged determinants requires a Landau spectrum. See the related [six-dimensional Casimir calculation](https://arxiv.org/abs/0902.4512).

The search differentiates F analytically. With B=tF′=−t⁴K₂/8 and C=tB′=2B+t⁵K₁/8, the per-term p and pp coefficients are 4F−B/2 and 16F−4B+C/4. Shape derivatives act on d². The [independent evaluator](proper.py) uses the full twist characters and the integral F(t)=½∫u² exp(−u−t²/(4u)) du. Centered differences and Richardson extrapolation estimate the Hessian in canonical coordinates. Both methods share the effective potential.

## Existence and exclusion

Evaluate at p=s=z=0. Denote derivatives by subscripts and write w=w₁+w₂. Zero energy and stationarity yield

$$
w=D-D_p-2c,\quad a=c+D_p-2D,\qquad
w_1=(w-D_s)/2,\quad w_2=(w+D_s)/2.
$$

Both axions have positive kinetic energy exactly when w>|Dₛ|. Reflection gives zero shear gradient. The canonical dimensionless Hessian has a two by two block and one shear entry

$$
H_{11}=2c+2D-3D_p+D_{pp},\quad H_{12}=\sqrt2(D_{ps}-2D_s),\quad
H_{22}=2(w+D_{ss}),\quad H_{33}=2(2w_1+D_{zz}).
$$

For any scale-free correction D=x⁴d(s,z), H₁₁=−2(w+c). A stationary zero-energy solution with positive flux and nonnegative winding is unstable even before shape is examined. The mass thresholds in F evade this obstruction. A different scaling law can also evade it. The Z3 polynomial witness is −x/3+x²+x³−11x⁴/3+2x⁵, with positive curvature 4 at one. This identity alone provides no field origin for x⁵.

## Spectrum, conditioning and missing stresses

The first grid selects 98,304 scalar and 393,216 spinor determinant weights with k=3, no long twist and masses .3S and 3S. These are 49,152 complex scalars and 49,152 Dirac fields. The common count of fields is an outcome of the discrete selection. There is no demonstrated symmetry enforcing it. In particular it does not cancel the local vacuum energy. The fitted (a,w₁,w₂) are (−17.0488771,101.4251912,38.4188875). The canonical block has entries 1016.093, −1208.205, 1651.442 and shear 229.508. The smallest eigenvector is a mixture of area and aspect. The shape test eliminates 117 of the 127 area candidates.

The post-selection optimization permits mixtures of all the registered tower types. Positivity of the shifted two by two block is imposed by cutting planes from its negative eigenvectors. The numerical continuous relaxation gives 55,161.64 weights. Rounding up along the solution ray gives a feasible example with 18,072 scalar weights at (.3,1,0), 20,432 fermionic at (2,1,0), and 17,056 fermionic at (2,4,0). Their minimum curvature is 1.30736 at cutoffs 64 and 128. No global integer optimum is claimed.

A 128-cut stationary solve at the original coefficients shifts (p,s) by roughly (3.29,3.64)×10⁻⁹. The residual vacuum density is −2.52×10⁻⁸ in S⁴ units. Moving only the fermion mass down or up one percent changes V at the target to +8.68 or −8.43. The area-only path shows a barrier of about 20, but allowing shape to move leads to a saddle near (−.02212,−.02460) at .01043 with one negative in-plane curvature. A second in-plane minimum near (−.865,−.968) has V≈−36.09. No check of the latter's full fluctuation spectrum or instanton rate is implied.

An additional positive periodic massless stress with continuous coefficient g is a diagnostic of missing loop terms. With the same three fitted coefficients the simultaneous equations Vp=Vs=det(Hplane)=0 give g=.08829835 at (−.01115,−.01234). Finite-difference steps 2×10⁻⁵ and 10⁻⁵ agree. A nearby minimization follows the branch at g=.05 and fails to locate it at .1. This is numerical evidence of a fold along that continuation. It is neither a fractional particle nor a global exclusion of other minima. The opposite sign of one scalar moves the stationary point to (.02883,.03132) and V≈−1.35. The direction, scale and sign of real omitted stresses must be computed.
