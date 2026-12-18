# One transfer operator

**Assumptions.** Project the 24 roots ±eᵢ±eⱼ of D4 after identifying the fourth coordinate modulo two. Its parity on the even lattice is determined by the spatial site. Take a cubic periodic quotient in the projected coordinates, L ≥ 5, with V=L³ vertices. Equivalently use the following graph directly, including for odd L where a spatial period lifts with a fourth-coordinate parity shift. Each site starts two copies of each positive axial edge and one each of eᵢ±eⱼ for spatial i<j. This supplies an orientation and a flat embedding. Only three force components survive. The copy convention is fixed globally. This construction changes the four-dimensional star of LAW-0286.

Let m be a signed integer on each unoriented link in [−4,4]. At x impose

$$F_x=\sum_{b\ni x} r_{xb} m_b=0,\qquad
P_x=(-1)^{n_x+\sum_{b\ni x}m_b}=1.$$

Here r points out of x along the incident segment, using a local periodic lift. The first condition generates link phases by the difference of vector gauge parameters at the endpoints dotted with the link vector (orientation sign by convention). In a smooth field the resulting phase is proportional to the symmetric derivative contracted with rr. The second uses a center sign shared with matter. They are imposed commuting constraints. Neither the constraint nor a spacetime diffeomorphism symmetry has been derived from the fermion action of #606.

For an integer move w write S(w)|m⟩=|m+w⟩ within the cutoff and zero otherwise. Then S(w)†=S(−w). This is a partial shift. Its parity changes by w mod 2. It is **not** a unitary Spin(4) holonomy. The only spin information kept here is the central sign. Let

$$ H(\theta)=\frac{J}{2}\sum_b m_b^2
 - h\sum_{\text{vacuum }w}\big[S(2w)+S(-2w)\big]
 - h\sum_{\text{positive moves }d,\ \epsilon=\pm1}
 \big[e^{i\theta j_d} B_d S(\epsilon w_d)+{\rm h.c.}\big]. $$

Use J,h>0 and ℏ=1 throughout. The gauge and strain experiments use the same h and J. Unit charge, the equality of kinetic coefficients, cutoff, allowed moves and phase standard are supplied. Different particle-number sectors are separate preparations.

**Vacuum generators.** Use all translations of the following nine moves per site. The [edge audit](stress.py) constructs them explicitly.

1. Six squares, one for each coordinate plane and common axial copy. Each of the four sides has weight +1 and each diagonal −1. Every corner has force zero and odd incident sum.
2. Three shears, one for each plane ij with remaining normal k. Use a unit square with corner signs s,t=±1 about its center at each of the three levels u=−1,0,1. Each in-plane diagonal has weight st times 1,−2,1 at those levels, counted once. For each outer corner connect to the middle directly on both axial copies with weight st each and also to the two middle corners obtained by flipping s or t singly, each with weight −st. The horizontal components cancel against the diagonal. The two inclines cancel the vertical pair at the outside, and opposite layers cancel vertically in the middle.

Both are doubled in the vacuum Hamiltonian. The empty sector consequently conserves every link parity. As an exploratory variant add both signs of the shift (+1,−1) on parallel copies with the same h. This fluctuates link parities, has zero observable stress and never changes diagonal links. It preserves the bounds below. It has no direct effect on the leading stress coefficients. It could affect later dynamics.

**Matter moves.** Four distinguishable center-odd fermionic orbitals a,b,c,d, either empty or one particle of each flavor globally. Different flavors may share a site. Pair a,b and pair c,d separately. Each ordered pair occupies the two ends of a unit axial edge and can translate by a signed unit step perpendicular to its separation. This restriction is on the hopping term. B is the product of the two ordinary number-conserving hopping bilinears on parallel rails, ordered by species, with amplitude one. Count each directed positive translation once and use its adjoint for the reverse. Use the first-copy square w on the swept face. Exactly its four odd corners change occupation parity. Only a has electric charge one. The signed electric crossings of the external x seam give j. No dynamical photon or electric Gauss law is assumed.

In the four-particle experiment take both ordered pairs separated by +y between layers 0 and 1. This invariant subspace includes the initial configuration with the two pairs coincident and m=0. In a basis ordered by species each bilinear has positive matrix element on its one-particle space. Operators of different species here are even. At zero phase every off-diagonal entry of H is nonpositive. At arbitrary real phase H is Hermitian and respects both constraints including at the cutoff. Real-time evolution conserves energy for a fixed seam. A changing seam requires external work.

**Positive transfer, analytical.** For δ>0 the finite operator exp(−δH) is strictly positive by spectral resolution. At a reflection cut reverse the order of insertions and take adjoints. A boundary preparation then gives the Gram of the half-history state vectors, or a Hilbert–Schmidt Gram for the thermal circle. This supplies a positive reconstruction for this canonical model. The sign failures of the old Euclidean tensor probes remain. A positive Hilbert space supplies neither a causal order nor Lorentz invariance.

**Context.** [Pretko, 1604.05329](https://arxiv.org/abs/1604.05329) and [1606.08857](https://arxiv.org/abs/1606.08857) develop restricted mobility from higher-rank gauge laws. [Xu and Hořava, 1003.0009](https://arxiv.org/abs/1003.0009) describe lattice gravity at Lifshitz points. Those examples motivate testing the actual spectral weights. Their phases, exponents and particle assignments are not imported here.
