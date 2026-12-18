# A neutral reflection test after integrating the gauge field

**Result.** The standard site-reflected norm fails on a particular finite D4 quotient for the compact triangle action coupled to one massless vectorlike overlap field at $r=3/2$, $\rho=1/10$. The failure holds at sufficiently large finite inverse gauge coupling β, with an observable that selects rare gauge histories. The proof combines an analytical localization argument with an interval calculation of the remaining holonomy integral. It does not establish failure on every volume, under a plaquette admissibility restriction, at every coupling or in a continuum limit. The [free result](spectrum.md) remains positive at these parameters.

## Lattice, reflection and pure-gauge control

Take $n=e_0+e_1$, $t=n\cdot x$ and $\gamma_N=(\gamma_0+\gamma_1)/\sqrt2$. Divide D4 by its full tangent translation lattice and take twelve layers with antiperiodic temporal fermions, periodic gauge variables and periodic spatial identification. There is one site per layer. Keep distinct inherited links, including self-loops and parallel edges. Count elementary triangles with their inherited multiplicities. There are three spatial loops per layer with representative steps $e_0-e_1,e_2+e_3,e_2-e_3$, eight forward tilts $e_i+s$ with $i=0,1$ and $s\in\{\pm e_2,\pm e_3\}$, and one forward normal link n spanning two layers. The site reflection swaps and negates the first two coordinates. Its planes on this quotient are $t=0,6$, with open positive half $t=1,\ldots,5$.

Use normalized Haar measure and action $\beta\sum_\triangle(1-\operatorname{Re}U_\triangle)$. For the pure gauge theory, each link crossing a plane directly connects reflected sites and has step n up to orientation. These crossing links are disjoint. For gauge-invariant observables fix their phases to unity by gauge transformations. Each triangle touching both open halves has one such edge and a third vertex in the plane. Its remaining factors are a reflected pair. The Boltzmann kernel $\exp[\beta\cos(\phi_+-\phi_-)]$ has nonnegative Fourier coefficients $I_j(\beta)$ for $\beta\ge0$. All other terms split into reflected halves and a positive plane measure. Expanding the crossing kernels gives sums of absolute squares after integrating the halves. This proves gauge site positivity.

A complex scalar with positive nearest hopping and a stable real site potential passes the same test. A crossing factor after this gauge fixing is $\exp[\kappa(\phi_+^*\phi_-+\phi_-^*\phi_+)]$ with $\kappa\ge0$. Its power series pairs monomials with their reflections and has nonnegative coefficients. For the Gaussian kernel $1-\kappa\sum_r T_r$, $24\kappa<1$ suffices for integrability. Neither control supplies a sign theorem for an overlap determinant and its propagator.

## Fix the test before the holonomy integral

Follow the [pulse challenge](pulse-plan.md) and [holonomy plan](holonomy-plan.md). In the positive half select the internal gauge orbit with all tilts and normal links +1 and with all three spatial loops −1 on layers 2, 3, 4 and +1 on layers 1, 5. Internal means both ends in the half. The negative half receives the reflected orbit. These are centers of localization tubes. No boundary link or winding holonomy is selected by the test.

Choose one fixed tilted spanning path along layers 1 through 5. Transport each spinor along it to a common site, and each row by the inverse transport. The positive-half operator is the product of a smeared spin + column component and a smeared spin − row component, times a real nonnegative gauge-invariant function localized on the selected internal orbit. The spin labels are fixed orthonormal eigenvectors of $\gamma_N$ of opposite eigenvalues. The two real profiles in increasing layer order are

$$v=(-12,-11,97,-11,-12)/100,\qquad u=(1,0,0,0,1).$$

Thus the product is gauge neutral even away from the central orbit. Its reflection reverses the Grassmann order and applies the normal gamma, with the fermionic boundary convention. Each transported component in a half has the same base-site gauge factor. Their product cancels it. Use the normalization in which the fermion matrix is $D/\rho$. Rescaling back to D gives only positive constants.

## Why localization leaves precisely a uniform holonomy

For a fixed β, first shrink the two half tubes in the **pure gauge measure**. Gauge-fixing a tilted spanning tree in each open half leaves internal loop coordinates with Haar measure. Continuous bumps in those coordinates centered at the target values give a reflected product of two allowed half factors. Normalize the integral by the pure gauge weight of that product. Its sign is the sign of the unnormalized integral. This construction makes sense even when the pulse costs a large action.

At the selected orbits work in a representative with each internal tilted and normal link +1. Interior action terms are then constants. Every remaining triangle can be made flat at once. No triangle involving a negative spatial loop is left to vary. A triangle containing a spatial edge spans at most one layer interval since no normal edge can share a triangle with a spatial edge. Triangles spanning two layers consist of a normal and two tilts. Their third vertex is in the middle layer.

To see that the minimizing set has no further circulating flux, consider a single tilted interval adjacent to a plane. The endpoint in the open half has all spatial loops +1. Two tilts differing by a spatial root must have equal phases by flatness of the triangle based at this endpoint. The eight tilts are connected under these differences. At fixed i the four s form a four-cycle, and at fixed s there is an edge between the two i values. Thus all tilted phases coincide on that interval. Triangles based at the other endpoint now fix the plane loops to +1. The two-tilt triangles fix every remaining normal to the product of its adjacent interval phases. This includes normals spanning either plane. Gauge transformations leave just the temporal product $e^{i\theta}$ around the circle.

The residual holonomy is uniform **before the fermion weight**. Multiplying all tilts on any one boundary interval by $e^{i\varphi}$ and the normals using that interval by the same factor preserves every triangle, Haar measure and the internal tests. It shifts the product by an arbitrary phase. This symmetry also holds away from a minimum. After half localization and normalization, compactness and the positive action gap outside any neighborhood of the boundary minimizers imply concentration on that set as $\beta\to\infty$. Its pushforward to the remaining circle is Haar. The reflected Grassmann insertion with determinant is evaluated against this measure. Its own weight is not uniform.

The limiting steps are justified at the level of the Grassmann integral. On a finite lattice the integral with insertions is polynomial in the entries of $D/\rho$ and in the parallel transports. It is uniformly bounded wherever the unitary polar factor exists, including near zeros of D. At the fixed half orbits the Wilson input determinant is a Laurent polynomial in boundary links, nonzero at the minimizers by the gap below. Its exceptional zero set therefore has boundary Haar measure zero. Dominated convergence allows the tubes to shrink first at fixed β. The integrand is continuous in a neighborhood of the minimizing set where the Wilson input has a uniform gap. This justifies the subsequent concentration limit without assuming uniform convergence on singular configurations.

## Exact spin reduction at the minimizers

Put the holonomy on the seam $11\to0$ and take $S_{j,j+1}=1$ away from it, $S_{11,0}=-e^{i\theta}$. The minus sign is the antiperiodic seam. Define $X=(S+S^\dagger)/2$ and $b=(0,0,3,3,3,0,0,0,3,3,3,0)$. The spatial sine terms vanish, and each negative spatial loop increases the Wilson input by $r/3=1/2$. Summing the remaining roots gives the spin + block and its partner

$$
K=\tfrac12(5I-X^2-4X+\operatorname{diag} b)-I/10
 +\tfrac{\sqrt2}6(S-S^\dagger)(X+2I),\qquad K_-=K^\dagger.
$$

Each block occurs twice. Write $Q=K(K^\dagger K)^{-1/2}$, $R=(I+Q)/2$, $M=R^{-1}$. The spin − inverse is $M^\dagger$. The determinant is $w=|\det R|^4$. The reflected time matrix in the seam convention has entries $G_{ij}=-M_{i,12-j}$ for $1\le i,j\le5$. Any common seam phase multiplying G cancels. The positive-half insertion orders the spin + column before the spin − row. The normal gamma contributes one minus sign in its reflection. Interchanging Wick contractions contributes a second minus. Same-half contractions vanish at these backgrounds by spin diagonality. The reflected integrand including the determinant therefore has real part

$$
A(\theta)=w(\theta)\operatorname{Re}\left[(v^T G v)\overline{(u^T G u)}\right].
$$

Opposite holonomies give conjugate integrands. The ratio $\int A\,d\theta/\int w\,d\theta$ is the limiting **conditional** normalized test. The unconstrained partition function is positive. Indeed the vectorlike overlap has conjugate-paired eigenvalues and nonnegative real eigenvalues, and the pulse has nonzero determinant on an open neighborhood. Thus the sign of the conditional test is enough to decide the sign of the full reflected norm with the two half factors. Its magnitude is not the unconditional expectation of the unsmeared fermion bilinear.

## Uniform certificate for the holonomy integral

[The replay](pulse.py) uses exact leading minors and complex Arb balls. The Hermitian part of K is bounded below by $2(I-X)+\operatorname{diag}(b)/2-I/10$ since $I-X^2\succeq0$. In the quadratic form, replacing each component by its modulus bounds this last operator below by the minimum of the untwisted periodic matrix L with diagonal $1.9+b_j/2$ and off-diagonal −1 at cyclic neighbors. All leading minors of $3(L-I/4)$ are positive. Thus $\sigma_{\min}(K)\ge1/4$ for every real phase. A polar eigenvector with eigenvalue λ has $\langle K\rangle=\lambda\langle |K|\rangle$, so $\operatorname{Re}\lambda>0$. This gives $\sigma_{\min}(I+Q)\ge\sqrt2$.

At each real sample Newton polar iteration $Q\mapsto(Q+(Q^{-1})^\dagger)/2$ starts at K. In exact arithmetic the polar factor stays fixed and singular values after the first step are at least one. Thus the sum of absolute entries of the residual $Q^\dagger Q-I$ bounds the operator distance to the true polar factor. Inflating each entry by that bound before inversion and determinant evaluation encloses the exact answer. The program uses ten iterations and 224-bit working precision.

For the quadrature remainder, distribute the twist by diagonal similarity along the circle. In the strip $|\operatorname{Im}\theta|\le\epsilon=.08$ the transformed shift differs from that at $\operatorname{Re}\theta$ by at most $h=e^{\epsilon/12}-1$ in operator norm, as does its inverse. The diagonal similarity to and from the seam convention has condition number at most $e^\epsilon$. Extend adjoints analytically by $K^\sharp(\theta)=K(\bar\theta)^\dagger$ in the distributed convention. Direct products bound both kernel changes by

$$d=(6h+h^2)/2+(\sqrt2/3)[3h+(1+h)h]<.034.$$

Apply the matrix sign to the block matrix with off-diagonal blocks K and $K^\sharp$ and zero diagonal. The upper right block is the analytic extension of Q. On the real line the block matrix is Hermitian with gap $g=1/4$. Its imaginary-axis resolvent at $iy$ has norm at most $(g^2+y^2)^{-1/2}$. The resolvent identity and Neumann bound for the perturbation give a difference bounded by $d/[(1-d/g)(g^2+y^2)]$. Integrating over y with factor $1/\pi$ bounds the change in the matrix sign, hence Q, by $\delta=d/(g-d)<.16$. This also excludes imaginary-axis spectrum in the strip.

Consequently the analytic extension of the determinant weight, using reflected conjugates, has modulus at most $(1+\delta/2)^{48}<41$. The inverse R has norm at most $2/(\sqrt2-\delta)<1.6$ before undoing the similarity. Since $\|v\|^2=.9939$ and $\|u\|^2=2$, both the determinant and the analytic extension of A are bounded by 300 in the seam convention. For the real part and conjugations on the real axis use the corresponding averages and products with reflected holomorphic functions. Periodicity follows from the original seam representation. Summing the Fourier modes at nonzero multiples of N bounds the normalized trapezoid error by $600/(e^{\epsilon N}-1)$.

## Result and scope

The [512-point log](pulse.log) gives error below $9.76\times10^{-16}$ for each mean. The determinant-weighted numerator is $-1.99152114\times10^{-6}$ within $2.91\times10^{-15}$ and the determinant mean is 0.42903825857883 within $5.28\times10^{-15}$. The ratio is **$-4.64182646\times10^{-6}$** within $4.40\times10^{-15}$. At zero holonomy the free control gives both profile norms positive. The pulse reverses the first sign. An independent floating-point check assembled all 24 hops in the full 48-dimensional spin and layer space and reproduced the ratio at 96 phases.

Strict negativity of the iterated limit implies that at sufficiently large finite β a sufficiently narrow but finite tube yields a negative gauge-invariant reflected norm. Continuous half factors may be approximated by polynomials in the finite set of internal loop phases while retaining strict negativity. No numerical β threshold is inferred. The full-measure obstruction concerns this compact action on this quotient and these overlap parameters. It does not turn the pulse into a typical weak-coupling process. The free and spatially uniform static tests can remain positive. The time dependence of the selected links is essential to this particular counterexample.
