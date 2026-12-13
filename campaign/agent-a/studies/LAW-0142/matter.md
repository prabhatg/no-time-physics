# Can matter share both gravity branches?

This is an exploratory extension of [the dynamical gravity test](gravity.md). It asks whether adding more fields can leave exactly the same two characteristic shifts. It applies to physical polarizations of a five-dimensional massless theory with one chosen leading null direction. It makes no assumption about a D3-brane realization.

## A representation obstruction

**Claim.** Suppose the real bosonic polarization space is finite, has positive canonical norm and carries transverse $SO(3)$ rotations. Let the first change to its degenerate principal matrix be self-adjoint, linear and rotation-covariant in an arbitrary traceless symmetric three-dimensional tidal tensor T. Assume no other anisotropic background. If this matrix has exactly two distinct eigenvalues for every nonzero T, a spin-zero polarization requires a spin-three polarization somewhere in the same system. In particular with only spin zero, one and two allowed, the system must be copies of paired spin one and two with **no scalar**.

Here spin labels the massless little-group rotations. The statement is about a common pair for the entire physical space. Requiring only a common pair for a sub-block is a weaker hypothesis.

1. The trace is an invariant linear functional on the irreducible spin-two input, hence zero. On the unit four-sphere of tides the ordered multiplicities are locally constant because the eigenvalues are separated. Connectedness makes them constant. Reversing T interchanges them, so they are equal. Self-adjointness and the unique invariant quadratic norm now give $M(T)^2=b^2\mathrm{tr}(T^2)I$, $b\ne0$. A universal **single** branch linear in this tide could only be zero, by the same trace argument.
2. Normalize five orthogonal input directions and polarize this identity. The resulting matrices obey the Euclidean Clifford relations. Complexify the polarization space. To see the module structure explicitly, pair the first four generators into $(\Gamma_1+i\Gamma_2)/2$ and $(\Gamma_3+i\Gamma_4)/2$ and their adjoints. These are two fermion oscillators. Each vacuum generates a four-dimensional module. The fifth generator is the occupation parity times a commuting involution, giving two possible sectors. The product of all five generators is invariant under proper rotations, so rotations preserve these sectors.
3. Lift the transverse rotations to $SU(2)$. The action on the five inputs is spin two. About one axis it turns two real planes by angles $\phi$ and $2\phi$ and leaves the last direction fixed. The Clifford implementation is the product of exponentials of the two corresponding bivectors with half these angles. Its four weights are $\pm1/2\pm1$, precisely spin 3/2. Any other implementation of the same rotation differs by an operator commuting with every generator. Thus within each sector the space is spin 3/2 tensored with an ordinary multiplicity representation of $SU(2)$.
4. Decompose that representation into spins j. Integer total spin requires half-odd-integer j. The spins present run from $|3/2-j|$ through $3/2+j$. A scalar requires $j=3/2$, giving spins 0,1,2,3 together. With maximum spin two only $j=1/2$ remains. It gives 1 and 2. Additional copies cannot cancel a positive multiplicity.

The two-branch gravity result is the smallest bosonic case with a spin-two mode and maximum spin two. This is a restriction on attempts to unify by common propagation alone. It does not exclude a single action with several physical characteristics. Relaxing the dimension, allowing additional background tensors, dispersion, a nonlocal response, separate zero modes or a non-linear dependence on T changes the problem. No consistent interacting spin-three completion is inferred.

## An explicit scalar coupled to curvature

As a bosonic rival add $-(\nabla\chi)^2/2+\alpha\gamma\chi\,\mathrm{GB}$ inside the same gravitational normalization. This is an explicit change to the action. No supersymmetric completion is assumed. The same wave with $\chi=0$ solves the background equations since GB vanishes there. For a constant scalar background the free scalar has a dynamical metric coupling, even at $\gamma=0$.

At zero coupling the scalar adds a third branch at zero shift. At nonzero coupling the bilinear term is $2\alpha\gamma\,\chi R\cdot\delta R$. With the basis of [gravity.py](gravity.py) the enlarged matrix has upper-left block M, scalar diagonal zero and off-diagonal column $\gamma v$, where the photon entries vanish and $v_H=-\mathrm{tr}(TH)$ for each unit tensor polarization H. In particular

$$v^Tv=3\tau^2,\qquad v^TMv=4\,\mathrm{tr}(T^3).$$

Taking the Schur complement and then continuing the polynomial to $\lambda=\pm\tau$ gives

$$\det(\lambda I-M_9)=(\lambda^2-\tau^2)^3
\left[\lambda^3-(1+3\gamma^2)\tau^2\lambda-4\gamma^2\mathrm{tr}(T^3)\right].$$

This predicts a dependence on the *shape* of the tide at fixed norm. For $(1,-1,0)$ the extra shifts are $0,\pm\tau\sqrt{1+3\gamma^2}$. For $(-1,-1,2)$ they are $-2,1\pm\sqrt{1+12\gamma^2}$ in the given units. Rescale both to the same norm before comparing. After calibrating the magnitude of $\gamma$ with the first shape the second uses no further coefficient. Reversing T reverses all signed shifts. A vanishing cubic moment alone cannot distinguish the sign of the coupling.

[Direct contraction and characteristic polynomials](matter.py) · [Results](matter.log) · [Formal subset](Gravity.lean). The representation argument is analytic. The code checks the two generic contractions, four characteristic polynomials and sample weight decompositions. Lean checks the reduced weight and spin implications, not Clifford module classification.

### A sharper falsifier for generic tides

For three distinct tidal eigenvalues, $9\tau^6-16(\mathrm{tr}T^3)^2=\tfrac{16}3\prod_{i<j}(t_i-t_j)^2>0$. For nonzero scalar coupling the cubic is positive at $-\tau$ and negative at $+\tau$. One root lies below both original shifts, one lies between them and one lies above. The enlarged model therefore predicts **exactly five distinct shifts** in a generic tide. This is a count after mixing, with all nine modes retained. Two of the shifts have multiplicity three each. The axisymmetric degeneracy is a useful null test of the strict condition.

**Why the all-tides assumption matters.** An adversarial bosonic matrix replaces the photon block T by −T and the mixing block X by $\sqrt3 X$ with its reciprocal transpose. Keep the gravity block fixed and take $\gamma^2=2/3$. A rotated or scaled copy of $(-1,-1,2)$ gives only two shifts, proportional to −2 (six modes) and 4 (three modes). A $(1,-1,0)$ tide resolves more. A single axially symmetric source would miss this rival if only the number of branches were measured. It already fails the fourfold multiplicities and signed ratios of the minimal model.

### One generic tidal shape is enough

The model must admit all input orientations and shapes, but the spectral test only needs **one shape with three distinct eigenvalues**. For a nonzero covariant linear response on d modes let $s_j=\mathrm{tr}(M^j)$. Rotation invariance makes $s_2,s_3,s_4$ proportional respectively to $\mathrm{tr}(T^2),\mathrm{tr}(T^3),(\mathrm{tr}(T^2))^2$. Indeed a real symmetric T can be diagonalized by a proper rotation and all permutations can be implemented by proper rotations with sign flips. At trace zero the symmetric polynomials of degrees two, three and four have only those generators. The coefficient of $s_2$ in terms of the tidal norm is strictly positive.

Subtracting the projections of $M^2$ on I and M gives the squared residual

$$s_4-s_2^2/d-s_3^2/s_2\ge0.$$

It vanishes exactly when M has at most two eigenvalues. At fixed norm the first two terms are constant. By the discriminant identity above $|\mathrm{tr}(T^3)|$ is strictly larger at an axial tide than at any nonaxial one. If the residual vanishes at even one nonaxial tide, it would become negative at an axial tide unless $s_3$ vanishes identically. Therefore $M^2=(s_2/d)I$ for all shapes. This establishes the same obstruction without a survey over all tidal shapes. Resolving two peaks experimentally is insufficient without ruling out hidden modes and finite resolution.
