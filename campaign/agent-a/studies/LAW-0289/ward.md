# A necessary source test, from one particle to a collision

## What sourcing changes

In a flat patch, take the linearized equations of LAW-0288 with the **whole** stress tensor. In the normalization of that study $ZG_{00}=T_{00}$ and $ZG_{0i}=T_{0i}$, with the same coefficient on both. Equivalently a matter momentum density enters the vector constraint. These mixed terms were available in the parent external-source calculation. They were absent from the unsourced force-balance argument. That distinction matters for dynamical matter.

For an isolated system in flat space, with no boundary flux, symmetry and conservation imply $\dot D_i=c^2P_i$ for $D_i=\int x_i T^{00}$, and $\dot P_i=0$. The conserved boost is D−tc²P. Use $\dot D=i[H,D]$ and ℏ=1, so $[H,D]=-ic^2P$ in this convention. This is an inertial-frame statement. It is not a generic global charge on an expanding universe.

For $X=i\partial_k$ and midpoint $D=\{X,H\}/2$, the rate is $\partial_k(H^2)/2$. On a straight ray k=s n with |n|=1, imposing P=k on that sector gives

$$H(sn)^2=H(0)^2+c^2s^2 I.$$

[Boost.square_root](Boost.lean) proves the entrywise implication using a uniform quadratic Taylor remainder on the line (real and imaginary entries separately). Repeated bisection bounds n times any residual increment by the original quadratic budget for every n, so the residual is constant. Smooth finite-range Bloch symbols meet the regularity bound. One can instead restrict the argument to any interval containing the two endpoints. The Fourier representation of D is an analytical input. In a general density convention $D=D_{\rm mid}+B(k)$ the matrix equation gains $i[H,B]$. Taking traces after multiplication by powers of $H^2-c^2|k|^2I$ removes the commutator. This fixes its eigenvalues, not a constant eigenbasis. Setting the rate to zero as in the parent gives flat bands. The momentum term is exactly the missing first-order contribution.

This result assumes the same c, the translation generator and a symmetric conserved source. Mobility alone does not imply any of them. A periodic smooth band cannot equal a nonconstant continuum quadratic globally. The boost ratio and what it measures are tested in [records](records.md).

## Free local control

On the cubic lattice use unit spacing and $P_i=\sin k_i$ as the conserved free charge. It is **different from crystal momentum**. A three-dimensional nearest-neighbor Hermitian example is

$$H=m\Gamma_7+\sum_{i=1}^3[\Gamma_{2i-1}\sin k_i+\Gamma_{2i}(1-\cos k_i)].$$

Use seven anticommuting Hermitian matrices of size eight. [Exact arithmetic](boost.log) checks 49 anticommutators, $H^2=m^2+2\sum_i(1-\cos k_i)$ times the identity and all three currents $\frac12\partial_iH^2=\sin k_i I$. Independent Wilson matrices remove the cross terms at a cost in internal states. This holds for m=1 and m=2 and any real m. With a shared Wilson mass matrix instead, the x current is $(m+3-\cos k_y-\cos k_z)\sin k_x$. In one dimension it is $(m+1)\sin k$. A nonrelativistic $H=k^2/(2m)$ gives $k^3/(2m^2)$. The staggered free Maxwell curl satisfies $C^TC=tI-dd^T$ for $d_i=2\sin(k_i/2)$ and t=d². Its transverse modes and the bare tensor of LAW-0288 have the same free symbol. These free equalities do not supply an interacting generator.

## Local obstruction

Give each scalar site energy $e_x=\pi_x^2/2+V(\phi_x)$ plus one quarter of each incident squared difference. Use forward difference d and endpoint average A. For $V=m^2\phi^2/2+\lambda\phi^4/24$ the exact current is $j_i=-(A_i\pi)d_i\phi$. Energy is conserved locally. Use the symmetric spatial stresses
$T_{ij}=(A_jd_i\phi)(A_id_j\phi)$ on faces for i≠j, and on sites

$$T_{ii}=\pi^2/2-V+\tfrac12(d_i\phi)_x(d_i\phi)_{x-i}
 -\tfrac14\sum_{j\ne i}[(d_j\phi)_x^2+(d_j\phi)_{x-j}^2].$$

For adjacent field values x,y the residual in $\dot j_i+\operatorname{div}T_{i\cdot}$ is exactly

$$\tfrac12[V'(x)+V'(y)](y-x)-[V(y)-V(x)]
 =\lambda(x+y)(y-x)^3/24.$$

[ward.py](ward.py) verifies all axes. With spacing ℓ the right side is divided by ℓ, hence an order ℓ² error for smooth fields. In the quantum current use symmetric ordering. Normal ordering the contact changes only quadratic and constant terms for this test.

For two lapse smearings the Poisson bracket of the site Hamiltonians is the sum over oriented links x→y of $(N_x M_y-M_x N_y)(\pi_x+\pi_y)(\phi_y-\phi_x)/2$. This holds also for the Weyl commutator divided by i because there are no higher cross contractions. The edge result alone does not close the algebra. The integrated physical current fails to commute with H. [boost.py](boost.py) checks a five-site ring, including a residual −λ/2. Even the commutator of two centered transport matrices has range two with coefficient $(N_i M_{i+1}-M_i N_{i+1})/4$ in unit spacing. The corresponding approximation to the continuum vector bracket differs at O(ℓ²) on smooth data. No full gravitational lattice algebra is claimed.

## Why another analytic local stress cannot generally repair it

A one-particle energy insertion with diagonal E has current E∇E by expanding local conservation at small continuous momentum transfer with unit derivative normalization. Symmetry identifies that current with the charge of spatial translations in the source law. For a finite periodic box use the explicit integrated free current $-\sum_x\pi_x(\phi_{x+i}-\phi_{x-i})/2=\sum_k\sin k_i\, n_k$. A local divergence improvement changes the integrated current by a total time derivative, up to a separately postulated harmonic current. Its commutator matrix elements vanish inside each degenerate free eigenspace. A conserved improved free current cannot have off-block elements either.

Take u=2π/L. The two-particle momenta

$$(2u,u,0),(0,u,0)\quad\longrightarrow\quad(u,2u,0),(u,0,0)$$

conserve energy and crystal momentum exactly. Their total x current changes by $2\sin u-\sin(2u)=u^3+O(u^5)$ and the y current changes oppositely. For the normalized real scalar contact $\sum:\phi^4:/24$ the matrix element is $1/(4L^3 E_1 E_2)$ from 24 ordered contributions. At L=8, m=1 the current discrepancy is 0.414213562373 and the absolute commutator element per λ is 0.0000848163936624. The improved difference d+d³/24 delays the defect to $27u^5/32+O(u^7)$. [Intervals for seven boxes](boxes.log) and [series](ward.log) agree.

Inside the degenerate block $[H_0,Q_1]_{fi}=0$ whereas $[V,Q_0]_{fi}\ne0$. Even a continuous conserved deformation would require $[V,Q_\lambda]_{fi}=0$ at each nonzero λ, contradicting its limit. Assume the relevant matrix elements against the free states and V acting on those states are continuous. State-dependent nonlocal dressings, independent harmonic currents, singular limits, or additional carriers are outside this statement. A canonical transformation of the free theory can look nonlinear but have zero on-shell transition.

## Open-patch theorem

**Analytical proof with finite Lean and Z3 lemmas.** Let F=E² be real analytic, periodic and cubic invariant on a connected momentum torus in three dimensions. Suppose an isolated species scatters elastically on a regular open patch with nonzero amplitude and additive charge ∇F/2. Require distinct incoming velocities and distinct outgoing velocities, with an open neighborhood on the energy and momentum shell. This is stronger than a single allowed process.

Hold the outgoing pair fixed and vary the incoming momenta p,q oppositely. All tangents perpendicular to v(p)−v(q) are allowed by the implicit function theorem. Conservation of the vector charge forces the Hessian difference H(p)−H(q) of F to kill that plane. All its two-by-two minors vanish. Unequal outgoing velocities make projection of the patch onto incoming pairs open, so analytic continuation makes these identities global. For a signed permutation g, H(p)−H(gp) is real symmetric, traceless and rank at most one. It vanishes by the sum-of-squares lemma in [Recoil.lean](Recoil.lean). Consequently every H commutes with the cubic group, hence is scalar. Two distinct scalar matrices differ by rank three, so H is constant. Periodicity forces F constant. This contradicts the regular collision hypothesis.

The separate swap-only proof needs nonzero amplitudes on swaps. Put f=Jₓ−Jᵧ. Reference swaps make f depend only on x−y, and cyclic summation makes this function additive. A periodic continuous additive function is zero. Reflections then force the velocities to vanish. [Z3](gates.log) checks unrestricted tables at L=3,4,5 and the reduced recurrence through L=64. A finite table alone does not fix an interpolating dispersion. An anisotropic band depending on x alone evades cubic irreducibility. A smooth nonanalytic periodic continuation can agree with the continuum on a restricted patch at the cost of longer-range couplings. The open-patch proof uses no product-rule assumption. Compare the different [lattice Leibniz obstruction](https://arxiv.org/abs/0810.2360) and [scalar translation Ward tests](https://arxiv.org/abs/1612.07721).
