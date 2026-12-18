# Does a sprinkled fermion double?

[Replacement protocol](fermion-plan.md) · [Transforms and controls](poles.py) · [Values](poles.log) · [Lean](Fermion.lean) · [Disorder and positivity](positivity.md)

## One cone in a particular mean

Use signature +−…−, c=ℏ=1. Supply a flat time orientation and spin basis. A Poisson process of intensity ρ per spacetime volume supplies the order. Evaluate a retarded hop between two planted points. This is the ensemble retarded Green function per unit source. Translation invariance belongs to the mean in infinite volume. On a single finite causal order a strictly retarded matrix is nilpotent. Its eigenvalues cannot be interpreted as momentum poles. Averaging a propagator and inverting an averaged kinetic operator differ.

**1+1.** Write $u=t+x,v=t-x,\tau^2=uv,\lambda=\rho/2$. Use a right and a left channel, with entries $\lambda u$ and $\lambda v$ on a cover and zero otherwise. The factor $1/\rho$ enters a discrete integral over sources. This adopts the retarded hop principle of [Johnston](https://arxiv.org/abs/0806.3083), with our own spin weights. It uses more than the incidence matrix. The probability of a cover is $e^{-\lambda uv}$ by Poisson void probability. Applying the two chiral derivatives $2\partial_v,2\partial_u$ to the following scalar gives both mean entries exactly, without a cone delta since the primitive vanishes there.

$$R_2=\tfrac12\theta(u)\theta(v)(1-e^{-\lambda uv}).$$

With Laplace variables s,t for u,v and volume element du dv/2 the first channel integrates to $H_2(st/\lambda)/(2s)$, the second to $H_2(st/\lambda)/(2t)$. Indeed integrating over v first gives $(\lambda/2)\int_0^\infty u e^{-su}/(t+\lambda u)\,du$. There is no lattice period.

**3+1.** This extension is a marked continuum kernel evaluated on a sprinkling. Supply the displacement, spin frame and orientation. Put $\lambda=\sqrt{\pi\rho/24}$, $a=\lambda\tau^2$. Choose

$$R_4=\theta_{\rm future}\frac{\lambda}{2\pi}a e^{-a},\qquad
\partial_\mu R_4=\theta_{\rm future}\frac{\lambda^2}{\pi}x_\mu(1-a)e^{-a}.$$

Contract with fixed Dirac matrices, with the conventional overall factor of i and conversion to the dagger form as required. Here the scalar is smooth inside the cone. It is **not** the Poisson cover probability $e^{-a^2}$. The length scale and functional form are chosen. There is no derivation from the gravitational action.

To verify the transform, subtract from the massless retarded scalar a continuum of free massive scalars of mass squared $4\lambda x$, with density $w_d(x)$. In two dimensions the inside-cone kernel of each is $J_0(2\sqrt{a x})/2$ (the radial Klein–Gordon equation with value 1/2 at the cone). Integrating its series against $e^{-x}$ gives $e^{-a}/2$, and against $(2-x)e^{-x}$ gives $(1+a)e^{-a}/2$ since the moments are $(1-j)j!$. Absolute integration follows by comparison with a polynomial times the exponential series in a. Raising spatial dimension by two is $\partial_{\tau^2}/\pi$ on these radial retarded kernels, from radial Fourier inversion or differentiation of the Bessel series including the cone delta. Applying it to the second subtraction yields exactly $R_4$. Both mass densities integrate to one, so the cone delta cancels.

## Count on the physical sheet

Write $Q=\mathbf k^2-(\omega+i0)^2$, $z=Q/(4\lambda)$ and take the physical slit plane $\mathbb C\setminus(-\infty,0]$. Apart from the spin numerator the mean is $H_d(z)/Q$, where

$$H_d(z)=1-z\int_0^\infty\frac{w_d(x)}{x+z}\,dx,\qquad
w_2=e^{-x},\quad w_4=(2-x)e^{-x}.$$

With $J=e^z E_1(z)$ this gives $H_2=1-zJ$ and $H_4=1+z-z(2+z)J$. The spectral integrals converge normally on compact subsets away from the slit. There are no finite interior poles. The decisive zero test is

$$H_2=\int_0^\infty\frac{x e^{-x}}{x+z}dx,\qquad
(z+2)H_4=\int_0^\infty\frac{x(2-x)^2e^{-x}}{x+z}dx.$$

The second identity follows by subtracting the zero moment of $x(2-x)$. Each right side has strict imaginary sign opposite to Im z off the real line and is positive at real z>0. Thus neither H vanishes anywhere on the sheet. The lip imaginary part is nonzero except at the endpoint and, for d=4, at −2 where the explicit formula gives −1. At zero $H\to1$. This is a massless pole term **at the endpoint of a cut**, not an isolated meromorphic pole. There is no second zero-energy cone at large real spatial momentum. Spin degeneracy and the two signs of energy count as one Dirac species. These statements do not count other logarithmic sheets.

The argument is analytic. [Lean](Fermion.lean) checks the nonzero implication from the strict signs, integrand positivity, algebraic rearrangement, inverse determinant zero and branch equations. It does not formalize integration or analytic continuation. [Exact arithmetic](poles.py) checks the rearrangement and moments. Numerical off-cut windings on four contours at 512 and 2048 samples each, at ρ=1,16,256 in both dimensions, are zero. Those contours alone would not certify the count. Independent quadrature checks the spectral expression against Arb values at four positive momenta per dimension.

## Lattice controls at the same density

Set spacing $b=\rho^{-1/d}$. With continuous time and one periodic spatial momentum, naive $E^2=\sin^2(kb)/b^2$ gives zeros at 0 and π/b modulo period. Wilson with coefficient one adds $(1-\cos(kb))^2/b^2$, leaving only zero. In three spatial dimensions the corresponding counts are eight and one. With Euclidean time also discretized there are four and one spacetime zeros in two dimensions, sixteen and one in four. Each component of the naive sine must vanish and every nonnegative Wilson summand must vanish too. This control breaks exact chiral symmetry.

For complex Euclidean time momentum at fixed real spatial momentum in 1+1, write $w=e^{ibp_0}$, $c=(w+w^{-1})/2$, $k=\cos(bp_1)$. Naive determinant zeros have $c=\pm\sqrt{2-k^2}$, four roots in nonzero w counting multiplicities. Wilson gives $6-4k-(4-2k)c=0$, two reciprocal roots. The inverse matrices have no determinant zeros in the punctured finite w plane away from poles. At a coincident root count simple spinor singularities rather than doubling a determinant multiplicity. The temporal comparison is per period. It does not equate a lattice period with a physical cutoff on the sprinkling.

## Positivity at long wavelengths

The vector spectral measure in units of the massless residue is $\delta_0-w_d(x)\,dx$. A positive free spinor with this numerator would require a nonnegative vector measure. The negative weight starts arbitrarily close to zero in both cases. No positive invariant bandwidth containing the pole fixes the problem exactly. At mass cutoff $1/L$ write $X=1/(4\lambda L^2)\le1$. Absolute negative weight below that cutoff is

$$1-e^{-X}\le X\quad(d=2),\qquad 1+(X-1)e^{-X}\le2X\quad(d=4).$$

At spacelike $0<z\le1$, $0<1-H_d(z)\le(d/2)z(1+\log(1/z))$. For d=4 integrate by parts to obtain $H_4=\int x^2e^{-x}/(x+z)^2\,dx$. For the upper bound use $w_d\le(d/2)e^{-x}$ and split J at one. The tail is at most $e^{-1}-e^{-2}/2$ by splitting again at two. The two corrections therefore shrink at different rates. A vanishing integrated defect is weaker than positivity on every test function. Any positive spectral extension with a unit pole and no contact subtractions would have $H(z)\ge1$ at z>0. Both proposed responses are suppressed there.

## Orientation and order-only data

Reflection through a spatial plane preserves the order point by point under the induced correspondence. The Poisson law in a reflection-symmetric region is invariant under the same reflection. For any integrable scalar statistic of the abstract order times a reflection-odd target, changing variables by reflection leaves the former unchanged and negates the latter. Its expectation is zero. A predictor of a fair, nonzero geometric handedness has success 1/2, including randomized predictors with independent seeds. [Fermion.parityLaw](Fermion.lean) checks this expectation argument given invariant averaging. A hard-coded left sign or spontaneously selected sector can break symmetry. Neither recovers the physical handedness of the embedding from the order alone. A causal order gives a future direction and, under continuum hypotheses, conformal information. A spinor still requires a spin lift where one exists, a choice of orientation for chirality and spin transport. A tetrad is a representation of that extra geometry, with local Lorentz gauge freedom. The supplied flat spin frames do not address anomaly matching.

In 1+1 an ordered pair of linear extensions realizing the order supplies the null axes. They need not be uniquely given by the partial order. Swapping them interchanges both calculated channels on every sampled order. Conditional on their ranks in a uniform square, the mean coordinate gap is rank difference divided by N+1. The calibrated rank estimator in [the scaling test](positivity.md) uses this fact. Alternatively plant a past anchor with null displacement (−A,0) relative to a fixed source, and count random predecessors of the target above the anchor and incomparable with the source. This strip is disjoint from the open source interval. Its count divided by A, multiplied by the cover flag, has expectation $\lambda v e^{-\lambda uv}$. A second anchor supplies the other component. Calibration and aligned directions enter by hand.

### A 3+1 construction with external anchors

For an intrinsic statistic of one interval with finite absolute mean, conditional order probabilities at fixed interior count n are independent of volume. Its mean $e^{-\mu}\sum b_n\mu^n/n!$ is analytic at zero if integrable at any positive μ. With $\mu=\lambda^2\tau^4$ the desired scalar factor $\sqrt\mu e^{-\sqrt\mu}$ fails this test. A link flag or a reweighting of the interior counts alone cannot give it.

The mathematical reviewer proposed a signed exterior-count solution. For source 0, target q, $\sigma=q^2$, $\kappa=\lambda^2$, plant 21 points $-sL A_i$ with s=1,2,3 and $A_i=e_0,(5/4,\pm3e_j/4)$ for j=1,2,3. Let $I_{is}$ indicate random points in the anchor-to-target interval incomparable with 0. Remove planted endpoints. Their expected numbers are

$$m_s=\kappa[4sL\sigma(A_i\cdot q)+s^2L^2(2\sigma+4(A_i\cdot q)^2)+4s^3L^3(A_i\cdot q)].$$

This follows by subtracting two subdiamond volumes. On s take coefficient rows $b=(-5/2,2,-1/2)$ and $d=(1/2,-1/2,1/6)$ selecting the quadratic and cubic terms. Let $c_0=28/3$ and the other six $c_i=-8/9$. Then $\sum c_i=4$ and $\sum c_i A_i A_i^T=\mathrm{diag}(1,-1,-1,-1)$. [Exact check](poles.log). Define point weights $h=\sum c_i b_s I_{is}/(12\kappa L^2)$ and $k_i=\sum_s d_s I_{is}/(4\kappa L^3)$. Their intensity integrals are σ and $A_i\cdot q$. For $P_i(\alpha,t)=\prod_y(1-\alpha h(y)+t k_i(y))$, conditioning on Poisson count gives $E P_i=\exp(-\alpha\sigma+t A_i\cdot q)$. Apply $(1+\alpha\partial_\alpha)\partial_t$ at $(\lambda,0)$, then invert the frame components to obtain the required vector factor. This uses only memberships and anchor labels during evaluation. It requires prepared geometry for each source. The relative variance of the undifferentiated product is $\exp(\lambda^2\int h^2 d\mu)-1$ with μ now the intensity measure. It need not shrink under refinement. This is an unbiased mean construction with no quantum positivity guarantee.
