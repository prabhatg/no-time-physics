# What the positive Gaussian transfer actually propagates

## Infinite-volume reference problem

Use the [positive center rule](../../LAW-0186/cells/README.md) at trivial connection and the independent quadratic fine Wilson field. Take infinite Euclidean time and space before any speed limit. This is a Gaussian reference for the shared discretization. It does not replace either interacting simulation. Set coarse spacing to one, use the positive transfer logarithm for continuous Hamiltonian time, and denote a normalized Brillouin integral by ∫dk. Put

$$
A=1+2m^2/3,\qquad b_i=(2+\cos k_i)/3,\qquad B=\prod_i b_i .
$$

With h=1/4 the [face inverse](../../LAW-0187/pairs/README.md) is (B/2)(cosh E−cos ω), where

$$
\cosh E=3A/B-2,\qquad
Z=\frac{2}{B\sinh E}=\frac{2}{\sqrt{(3A-B)(3A-3B)}} .
$$

Integrating over ω gives Z exp(−E|τ|). Positive spectral weight fixes the vacuum Wightman continuation W(t,x)=∫dk Z exp(i k·x−iEt). For the normalized Hermitian flavor exchange (φ₂†φ₁+φ₁†φ₂)/√2 the local response to a conjugate impulse is

$$
R_P(t,x)=-2\theta(t)\operatorname{Im}\,[W(t,x)^2].
$$

Independence of the two equally charged flavors removes annihilation. At total momentum P the spectral measure has weight Z(k) Z(P−k) dk at E(k)+E(P−k). These weights are positive, and the matrix for several orbitals is an integral of positive outer products. There is generally no isolated pair pole. Near zero the minimizing partition is equal by strict local convexity and the isolated single-particle minimum. The threshold is 2E(P/2). For M=acosh(3A−2) its squared-energy curvature gives c²=MA/sinh M, also the single-line value. This curvature takes no account of support at large momentum.

For the fine Gaussian photon, use fine momentum κ, Ω=acosh(1+Σ(1−cos κ_i)) and physical energy 2Ω. Its physical momentum is 2κ. Up to midpoint phases the magnetic curl has tensor

$$
Q_{ij}=|\widehat k|^2\delta_{ij}-\widehat k_i\widehat k_j,
\qquad \widehat k_i=2\sin(\kappa_i/2).
$$

The Ward contraction vanishes and the two transverse weights are equal and positive for nonzero momentum. In canonical units absorbing β, Wightman weight is Q/(2 sinh Ω). The response R_B is again −2θ Im of the transformed measure, with phase i2κ·x−i2Ωt. The zero mode of the curl carries no weight. At the free level both responses deliver nonnegative work for a conjugate real drive since each positive-frequency transition contributes a nonnegative weight times frequency times squared pulse transform.

## There is no strictly finite causal support

Fix integer R>0 along axis one. The pair right derivative at t=0 is four times the product of the Rth Fourier coefficients of Z and ZE after transverse averaging. Z has strictly positive coefficients by expanding its two inverse square roots in powers of B, which itself has nonnegative coefficients and reaches every separation in sufficiently high powers. For the other factor the substitution tanh(u/2) gives

$$
ZE=2\int_0^\infty\frac{du}{3A+B(\cosh u-2)} .
$$

At fixed u and transverse momenta the integrand is proportional to (d+f cos k₁)⁻¹ with d>|f|. Its Fourier coefficient at R is

$$
\frac1{\sqrt{d^2-f^2}}\left(\frac{-f}{d+\sqrt{d^2-f^2}}\right)^R ,
$$

from the geometric series. Every even R gives a strictly positive integrated coefficient. Therefore the commutator responds at arbitrarily early positive times at unbounded separations.

The same obstruction holds for the local magnetic component B₁ on the fine grid at separation 2R. Its slope is the axial coefficient of 2Q₁₁ Ω/sinh Ω. Use Ω/sinh Ω=∫₀^∞du/(cosh Ω+cosh u). Here f=−1, d=1+Σ_{i=2,3}(1−cos κ_i)+cosh u and Q₁₁ is independent of κ₁. The coefficient is strictly positive. The field component is local, with its weight transverse to each momentum. Its axis label does not denote a longitudinal excitation. The result concerns the continuous logarithm of the Euclidean transfer. A strictly retarded update on a causal order has a different support requirement.

## Ballistic speed

Define the outer ballistic speed of this vacuum response as the infimum of v such that for every ε>0 the response at |x|≥(v+ε)t decays faster than every inverse power of t as t→∞. This speed does not measure the largest amplitude in a detector, an operator-norm bound, or strict support. A peak depends on the driving and receiving wave packets. The group velocity supremum gives a sharp value here as explained below.

For the massive pair each line has

$$
|\nabla E|^2=\frac{A^2\sum_i\sin^2 k_i}{9A^2-12AB+3B^2}.
$$

At fixed B the numerator is largest at equal b_i. Indeed sin² k_i=f(b_i)=−9b_i²+12b_i−3, and the second derivative of f in log b is 12b−36b²≤0 on [1/3,1]. With b=B^(1/3), the exact squared maximum is therefore the maximum on that interval of

$$
V(b)=\frac{A^2 f(b)}{3A^2-4Ab^3+b^6}.
$$

[Root isolation](velocity.py) counts every stationary point using rational polynomials and bounds the value by rational endpoints. In each tested massive case there is one simple interior maximizer b>2/3. Both endpoints give zero. The corresponding momenta lie on body diagonals. For m=.1 the speed is between .93806933118 and .93806933119. This also bounds every mixed-direction channel in this reference. A narrow packet around a different momentum need not attain it.

**Why the pair commutator reaches this speed.** For rays faster than the maximum, repeated integration by parts on the torus gives arbitrary inverse powers for each W, uniformly outside a fixed enlargement of the cone. For the converse choose the positive body diagonal and speeds just below the maximum. The only stationary momenta for a single W lie near that unique maximizing point with positive components, by compactness and equality in the preceding bound. Equal components of velocity there force equal k_i because each is below π/2 and ∂ᵢE is a common positive multiple of sin k_i. The simple maximum gives two nearby solutions k₋ and k₊ with nonzero derivative of velocity along the diagonal. In transverse directions the Hessian eigenvalue is the positive common multiple times cos k_i. Thus each stationary point is nondegenerate.

The three positive-frequency stationary sums for W² have distinct total momenta 2k₋, k₋+k₊ and 2k₊ modulo the lattice. A smooth Fourier window in total momentum and frequency supported around the first and excluding negative frequency selects one nonzero stationary contribution of order t⁻³. This is a diagnostic of the original commutator. The inverse window decays faster than any polynomial, so convolution with it preserves rapid decay strictly outside any enlarged cone for a bounded response. One may apply it to the two-sided commutator, which equals the retarded response at positive times. Taking diagonal lattice sites and continuous times along the selected ray proves that no smaller ballistic speed works. The two lines must travel to the **same** point. Their energies add but their ray velocities agree.

For photons, set x_i=1−cos κ_i. The physical velocity squared is Σ sin² κ_i divided by 2Σx_i+(Σx_i)². The denominator exceeds the numerator by (Σx_i)²+Σx_i² away from zero. The supremum is one and is approached at small momentum. A small nonzero axial wave vector has nondegenerate Hessian, with a negative longitudinal curvature and positive transverse curvatures. A band selecting that momentum in either transverse polarization proves the lower bound by the same argument, now with power t^(−3/2).

For the upper bound one must handle the massless origin. The sine commutator sin(2tΩ)/sinh Ω is regular at Ω=0. Shift κ in the direction of x by iη with small |η|. In Ω=2 asinh √Σ sin²(κ_i/2), the imaginary part of the square root has magnitude bounded by the norm of the imaginary components of the sine vector. This follows by squaring the root and applying Cauchy to the real and imaginary vectors. Since |Im sinh(a+ib)|=cosh a |sin b|,

$$
|\operatorname{Im}\Omega|\le 2\arcsin\sqrt{\sum_i\sinh^2(\eta_i/2)}
\le |\eta|+O(|\eta|^3).
$$

Choose the branch continuous from the real integral, with the removable square-root sign immaterial in the sine ratio. For the chosen small shift no other zero of sinh Ω is encountered. The shifted integral is bounded by a constant times (1+t)exp(−2|η||x|+2t sup|Im Ω|). This gives exponential suppression outside any strictly wider cone.

## Closing the gap

At m=0 and b<1 the ratio V is strictly below one and tends to one as b→1. The denominator after division by A² increases with A. Thus the supremum for positive mass tends to one from below. More precisely put b=1−my. On any fixed positive compact y interval,

$$
(1-V)/m=2y+2/(9y)+O(m).
$$

The leading minimum at y=1/3 is nondegenerate. To see that no endpoint regime competes, write u=1−b. Near this corner the denominator of V is comparable to u+m², while its excess over the numerator is comparable to u²+m² by Taylor expansion with positive leading coefficients. A deficit O(m) then requires u comparable to m. Away from the corner there is a fixed deficit. The rational expansion is uniform through two y derivatives on that compact interval. Its leading minimum is unique, with strictly positive second derivative. For sufficiently small m the maximizer is therefore simple and near b=1, so the stationary-phase argument applies. Hence v=1−2m/3+O(m²). This limit is available without a velocity fit in the free family. It does not establish a scaling trajectory at nonzero renormalized charge.
