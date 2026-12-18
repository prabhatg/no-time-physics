# Which symmetry protects a measurable energy?

## The exact point group

Use the even-sum sublattice of integer four-space, with roots $(\pm1,\pm1,0,0)$ and permutations. Its signed permutations generate the 384-element hypercubic subgroup. Include the half-Hadamard reflection used in [B #629](https://github.com/prabhatg/no-time-physics/pull/629). There are 384 signed permutation matrices and 768 orthogonal half-sign matrices. In the latter choose the first sign row in 16 ways, second in 6 ways, third in 4 and last in 2. All preserve the roots. These exhaust the possibilities because an axis is half the sum of two orthogonal roots, so its image is an axis or a half-sign vector. These two kinds cannot be orthogonal to one another. Signed permutations on the left and the half-Hadamard with or without a first-column flip produce all 768. [Exact group check](group.py) generates the matrices as doubled integers and verifies preservation and closure. Lean and Z3 check the arithmetic count. The full enumeration is in Python.

For the four-vector V let $h_j(g)$ denote the trace on its jth symmetric power. Extract it as the coefficient of $t^j$ in $1/\det(I-tg)$. The group average projects onto the invariant space. [Exact counts](group.log) use integers and rationals.

| Symmetry | Scalar degrees 2,4,6,8 | Vector degrees 1,3,5 | Symmetric transverse matrix degrees 2,4,6 |
|---|---|---|---|
| Hypercubic | 1,2,3,5 | 1,2,4 | 1,2,5 |
| D4 point group | 1,1,2,3 | 1,1,2 | 1,1,2 |

The vector count averages $h_1 h_j$. For a symmetric matrix polynomial K of degree j satisfying $Kp=0$ average $h_2 h_j-h_1 h_{j+1}$. Contraction onto degree j+1 vector polynomials is surjective. For v homogeneous of degree j+1 take
$K_{ik}=(\partial_i v_k+\partial_k v_i)/j-\partial_i\partial_k(p\cdot v)/(j(j+1))$.
Euler's identity gives $Kp=v$. This also works equivariantly.

Use continuum linear gauge coordinates near zero, for example an edge midpoint amplitude along r from a vector A via $(r\cdot A)\operatorname{sinc}(p\cdot r/2)$. A gauge increment proportional to p then gives the exact lattice difference. Complete with the orthogonal optical subspace and eliminate its invertible block. The Schur complement transforms in V and obeys the stated Ward constraint. This step matters because the twelve link variables do not themselves form a four-vector.

## One-loop on-shell quartic

Write $q=p^2$. The only allowed transverse quartic on D4 is $q(qI-pp^T)$. The odd fermion vector at cubic order is proportional to $p q$ and the even scalar quartic to $q^2$. More generally one may take the normalized spin trace of the first-order inverse insertion between the tree numerators. A spin splitting requires checking the spin representation. For the ordinary parity- and charge-conjugation-invariant Wilson kernel, inversion makes even Clifford grades even in p and odd grades odd. Charge conjugation reverses grades one and two and preserves zero, three and four, excluding grades two and three. A pseudoscalar requires an alternating polynomial under signed permutations, absent at these degrees. The remaining scalar and vector give zero on-shell quartic at the critical mass.

In the projection of [LAW-0295](../LAW-0295/loop.md), differentiate at zero at fixed positive IR mass and continue the external momentum to the tree shell. For a gauge kernel use an invariant gauge-fixed internal regulator and retain the transverse Ward identity, or restore it before taking the projection. In the vector insertion keep the full group orbit of each denominator, including the optical modes. Adding a scalar mass squared to equivalent denominators preserves this symmetry. A gauge-breaking photon mass applied without the Ward subtraction would not suffice. The D4 tree shell has $q=O(|p|^6)$, so all these projected fourth-order coefficients vanish **at every regulator value**. This computes the violating coefficient by the exact zero-dimensional space of allowed tensors modulo the isotropic term. No isotropic off-shell renormalization constants are calculated.

| On-shell axial log in units $e^2\ln(1/\mu)/(8\pi^2)$ | Matter | Photon | Split |
|---|---:|---:|---:|
| Hypercubic field of LAW-0295 | 2/3 | −4/15 | 14/15 |
| D4 Wilson spinor and triangle photon | 0 | 0 | 0 |

This is a local analytic statement to all perturbative orders preserving the symmetry, Ward identities and representation. It does not assert that the D4 fermion with its failed positivity test is physical. The first tree split is $[1-\sum n_i^6]/16$ in squared energy at order $a^4 P^6$. At degree six the two transverse structures can be chosen as $q^2(qI-pp^T)$ and
$F I+q\,\operatorname{Hess}F/30-(p\otimes\nabla F+\nabla F\otimes p)/6$
for $F=\sum_r(p\cdot r)^6$. Euler's identity checks transversality. On a null transverse state only the term F survives. A polarization split in the [finite-momentum scalar loop](gaugeodd.md) must involve higher terms. The full one-loop spinor sextic has not been calculated.

## Kinematics conditional on the tree poles

Put $B=(1-\sum n_i^6)/240$ with photon squared-energy shift $+Ba^4P^6$ and fermion coefficient $16B$. For pair conversion the massless daughter sum has factor $16[x^5+(1-x)^5]\ge1$. Even at equality the mass term prevents conversion at this order. For emission the threshold function with outgoing charged fraction y is

$$ B y[16(1+y+y^2+y^3+y^4)-(1-y)^4].$$

Its supremum is $80B$ at the soft photon endpoint. Thus $P_{\rm th}=[m_{\rm phys}^2/(80Ba^4)]^{1/6}$ off axis. [Arb values](threshold.log) are $5.3381\times10^{11}$ GeV along a face diagonal and $5.1891\times10^{11}$ GeV along a body diagonal with the stated reference inputs. The axis coefficient is zero. These are **formal** thresholds of a rejected fermion action. Positive photon curvature permits excess energy for splitting into lower-momentum massless quanta. Selection rules still apply, including charge conjugation for the three-photon vertex. Exact matching alone only suffices in the appropriate concave kinematic class.

## A strictly causal competitor

Choose a spatial layer. Its D3 lattice has 12 nearest neighbors, six opposite pairs v. A walk with a separate time index differs from a walk on a four-dimensional **spatial** graph. Apply the [direct-link argument](../LAW-0295/transfer.md) to $U=B_0+\sum B_v T_v$ with fixed matrices and arbitrary independent spatial links. Two-edge monomials enforce orthogonal ranges. Each root is exposed by its own linear functional, so the extreme Fourier coefficient of each vanishing minor of $U+U^\dagger-2c(k)I$ along v isolates the corresponding minor of $B_v+B_{-v}^\dagger-2c_v I$. If the target cosine has nonzero coefficients on every pair and h target phases throughout the torus, the rank sum per pair is at least h. Thus $6h\le N$ on the spatial layer. Using all 24 as spatial neighbors with a separate fifth time variable would give $12h\le N$. The earlier 1/3 was for six spatial neighbors.

Here is a saturating free spectrum. Use $w^2=\frac12\sum_{\rm pairs}(1-\cos k\cdot v)$, with $\sum vv^T=4I$. At $\tau^2=1/3$ take
$c=1-\tau^2(m^2+w^2)/2=u+\sum\cos(k\cdot v)/12$, $u=1/2-m^2/6$, $0\le m<\sqrt6$.
Choose angles with $\cos(\alpha-\beta)=u+1/2$, $\cos(\alpha+\beta)=u-1/2$. Use six involutions with diagonal $(\cos\alpha,-\cos\alpha)$ and off-diagonal $\sin\alpha\,T_v$ and its adjoint. For their direct sum S set J equal to six copies of $(\cos(\beta/2),\sin(\beta/2))/\sqrt6$. Then $U=S(2JJ^\dagger-I)$ is unitary even with independent links and has strict one-link support. In vacuum $J^\dagger SJ=c$. The span of J and SJ gives the two target phases with ten remaining flat modes at generic k. [Numerical checks](records.log) cover three masses.

The phase distance is spherical, using six complex coordinates of modulus $1/\sqrt{12}$ with phases $k\cdot v$ and a seventh of modulus $1/\sqrt2$ with phase $\eta=\arccos(1-m^2/3)$. The [parent triangle argument](../LAW-0294/lattice.md) applies verbatim to the dispersive modes with mass increments $(\eta,-\eta)$ or $(\eta,0)$. Equality away from zero is excluded by the fixed-modulus coordinate shared by two of the three points on a shorter great circle. This controls ordinary positive quasi-energy sums on these bands. There is no assertion of stability against transitions to flat modes, driven gauge fields or general quasi-energy resonances. The walk imposes a time step and loses the Euclidean symmetry.
