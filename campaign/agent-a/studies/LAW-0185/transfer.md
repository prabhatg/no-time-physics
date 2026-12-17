# A Euclidean repair and a polarization obstruction

[Prediction](better.md) · [Numerics](improve.py) · [Dispersion table](improve.log) · [Algebra](Frame.lean) · [Real arithmetic](guard.py) · [Running comparison](response.log)

## Leading speed and the first directional term

Start with a single charged scalar on the same nearest-neighbor lattice and a Wilson photon. Here we study the quadratic action at trivial connection. Choose a transfer axis. Set the spacing a to one in computations, $x_\mu=4\sin^2(p_\mu/2)$. The transverse and scalar free kernels, after subtracting the scalar mass and dividing by their independent normalizations, are both $\sum x_\mu$. In physical units the correction is $-a^2\sum p_\mu^4/12$. At fixed spatial norm the spatial part differs between an axis and a body diagonal by $-a^2|\mathbf p|^4/18$. Signed permutations, an invariant phase and an analytic isolated single-field sector explain the common quadratic term. They do not fix the quartic coefficients.

Under continuation $x_0=-4\sinh^2(E/2)$ the free massless speed ratio is one. With mass .1 and hopping .25, $E_0=2\operatorname{asinh}(.1)$. At spatial norm .03125 the axis photon has E/p=.9999186 and the scalar gap-subtracted $\sqrt{E^2-E_0^2}/E_\gamma=.996688$. The small-momentum limit at fixed mass is $\sqrt{E_0/\sinh E_0}$, distinct from the principal speed. This is a cutoff effect. There is no claim of a measured interacting photon and charged pole at β=1.

## Can directional error be reduced without losing positive transfer?

Consider the following **new free** stencil. The extra coefficients are chosen to improve cutoff errors. The leading speed protection does not use those choices.

* Scalar kinetic symbol $6[1-\prod_\mu(1-x_\mu/6)]$. At fixed spatial momentum the coefficient of $x_0$ is at least 1/27 and the constant part is nonnegative.
* Gauge action $\sum_{\mu<\nu} w(x_\rho,x_\sigma)|F_{\mu\nu}|^2$ with complementary axes ρ,σ, $w(u,v)=1-(u+v)/12+buv$, $b=1/48$, and $F_{\mu\nu}=q_\mu A_\nu-q_\nu A_\mu$, $q_\mu=2\sin(p_\mu/2)$ in midpoint convention. This is a finite-range quadratic action for real links.

The scalar symbol is $p^2-(p^2)^2/12+O(p^6)$. For the photon compare with the factorized choice $b=1/144$. Writing $f_i=1-x_i/12$, factor out $\prod f_i$ and replace q and A by $q_i/\sqrt{f_i},A_i/\sqrt{f_i}$. The pole then obeys $\sum x_i/f_i=0$, which is $p^2+O(p^6)=0$. Changing b changes the kernel only at sixth order. Both massless dispersions therefore lose the order-$a^2$ on-shell directional error.

Temporal gauge gives the spatial matrix $V+x_0 A$ with V a sum of squares weighted by $1-x_k/12$ and

$$
a^\dagger A a=\sum_i w(x_j,x_k)|a_i|^2-\sum_{i<j}(1/12-bx_k)|q_i a_j-q_j a_i|^2.
$$

Here i,j,k are complementary spatial indices. V has only the static gradient kernel away from zero momentum. At b=1/48 the negative terms have nonnegative prefactors. By Cauchy, each square is at most $(x_i+x_j)(|a_i|^2+|a_j|^2)$. For x,y,z the three spatial x values, 48 times the remaining diagonal lower bound is

$$
M=48-4(y+z)+yz-(x+y)(4-z)-(x+z)(4-y).
$$

At x=0 it is $3(4-y)(4-z)+4(y+z)$ and at x=4 it is $(4-y)(4-z)+2yz$. Linear interpolation proves $A\succeq0$ on the entire zone. This allows zero temporal couplings, as on the transverse branch at (π,π,0). For a real Gaussian between adjacent slices the cross kernel $\exp(a^\top A a')$ is positive by its tensor-power series. Single-slice factors preserve that property. Remove gauge and global zero modes, or regulate the latter, before taking traces. For propagating modes $V v=\lambda A v$ yields $E=2\operatorname{asinh}(\sqrt{\lambda}/2)$. This transfer test concerns free quadratic fields. It supplies neither interacting reflection positivity nor the physical initial state.

### Why exact polarization matching fails in this family

This follow-up came from the mixed-ray result. On spatial $x_i=(u,u,0)$ with $0<u<4$, the in-plane antisymmetric and out-of-plane modes have

$$
\lambda_-=\frac{2u}{1-u/4},\qquad
\lambda_z=\frac{2u(1-u/12)}{1-u/3+3bu^2}.
$$

Equality at even one such nonzero u requires $144b=1$. Yet at (π,π,π) transverse temporal stiffness is $64b-2/3$, requiring $144b\ge3/2$. The factorized candidate gives −2/9. Its negative modes are real, with 1,016 negative eigenvalues on the 17³ scan in x. The repaired choice gives zero negative and three zero eigenvalues. This excludes exact matching only in the complementary-axis family above.

| Spatial direction at norm .4 | Nearest E/p−1 | New scalar | New photon low | New photon high |
|---|---:|---:|---:|---:|
| (1,0,0) | −.013074 | −.000000677 | −.000000677 | −.000000677 |
| (1,1,0) | −.009815 | +.00001740 | −.00009371 | +.00003963 |
| (1,1,1) | −.008727 | +.00002072 | −.00003196 | −.00003196 |
| (1,2,3) | −.009814 | +.00001645 | −.00006442 | +.00001310 |

The (1,1,0) polarization difference is .00013333 at .4 and .0000083333 at .2. The factor near 16 distinguishes a fourth-order residual from a dimension-four speed split. Interactions can regenerate lower-order lattice artifacts. The staggered graviton retains its own nearest-neighbor error.

## Does observed running select the order?

[OPAL, sections on interpretation and conclusions](https://arxiv.org/pdf/hep-ex/0505072) measured the difference of spacelike Δα between −6.07 and −1.81 GeV². Use units $10^{-5}$. The measurement is 440 with errors 58,43,30. Their reference is 460±8, of which 202 is leptonic and 258 hadronic. The actual leptonic masses matter. With rounded masses in GeV the independent one-loop check uses

$$
\frac{2\alpha}{\pi}\int_0^1 x(1-x)\log\frac{m^2+6.07x(1-x)}{m^2+1.81x(1-x)}\,dx
$$

and gives 93.69, 91.77 and 16.59 from e, μ, τ. Use the published hadronic contribution instead of counting free quarks. Treat the four errors as independent Gaussians for this sensitivity exercise. Residual −20±78.59 gives an illustrative one-sided upper excess −20+1.645×78.59=109.29, or **ε=.23758**. A common normalization error largely cancels in the interval. The quoted bound assumes the same experimental response, thresholds and leading logarithmic slope modification throughout. It is not a global fit or an exclusion of real particle speeds.

For a known positive screening fraction f of the reference, the [LAW-0184 bound](../LAW-0184/symmetry/README.md) gives $(r-1)^2/(3r)\le\epsilon/f$, where $r\ge1$ is the larger of a principal speed ratio and its reciprocal. Thus $r\le1+(z+\sqrt{z^2+4z})/2$, $z=3\epsilon/f$. Assigning the entire reference to that orbit gives 2.273. Assigning just the lepton share gives 3.322, one massless Dirac unit gives 5.311. These hypothetical replacements illustrate dilution. The observed species are not known to be permuted copies. There is no finite universal bound when f is unknown.

For **additional** light complex unit-charge scalars the isotropic contribution counts against the budget too. A scalar gives one quarter of 93.69 at leading order. A quartet with principal speed parameter r contributes $2(r+1/r)$ scalar units. Its conditional upper r is **1.767**. Five new isotropic scalar units already give 117.11 and B's P example gives 119.45. Under these assumptions both exceed the illustrative 109.29 allowance. Their difference of 2.34 is invisible at this precision. Heavy thresholds, fractional charges, changes in Bhabha scattering or a different spectrum change the inference.

An exactly Lorentz invariant state with the stated species would have no anisotropy excess. Neither the Euclidean order nor Poisson kinematics fixes the spectrum, thresholds or state. Adding an ordinary isotropic light species also increases running. The slope alone does not decide between orders.
