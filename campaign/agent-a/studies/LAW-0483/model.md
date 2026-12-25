# What can an observer reconstruct?

## A local rule without an assigned number of ports

Take reversible moves labelled by a finite generating set of a group $\Gamma$ acting regularly on repeat sites. There is no embedding, dot product or unit of length. The assumption of repeatability is strong. A generic finite graph need not have these moves. Use an infinite cover for differentiation, or a controllable continuous family of twisted boundary conditions. The identity component of its one-dimensional characters has tangent space $K$, dimension $D$ unknown. A character sees only the free part of the abelianization. Its phases add around composed moves. Keep track separately of where a word actually ends.

A cell holds $n$ complex modes with positive Hilbert norm, $n$ also unknown. In a homogeneous patch use a finite-range self-adjoint hopping generator with onsite matrix $C$ and forward hop $L_s$ paired with its adjoint. Restricted to character tests its frequency matrix is

$$
H(k)=C+\sum_s (L_s e^{ik(s)}+L_s^\dagger e^{-ik(s)}),\qquad
h=H-I\,\mathrm{tr}(H)/n.
$$

This is the character evaluation of a group-algebra element. On nonabelian groups it is only partial spectroscopy. Use $\hbar=1$ and an externally calibrated evolution parameter. Norm and mean energy are conserved for a closed static generator. Reverse links carry the opposite probability current by Hermiticity. Changing a defect costs work $\int\langle\partial_t H\rangle dt$. Lattice momentum is a phase conserved modulo reciprocal periods where translations apply. The apparatus and any defect can take recoil. A chiral particle, a vacuum, an isolated continuum pole and a universal light cone have yet to be shown.

At a full crossing choose $k=0$ and write $h(k)=A k+o(|k|)$. Centering removes a measurable frequency offset and possibly a direction-dependent drift. Returning to laboratory velocities requires adding the measured drift. Impose the following.

1. **No silent linear phase.** $A$ is injective and nonzero.
2. **Rotation and transport agree.** At neighboring patches, carry small kicks by a linear bijection $T_e$ and the internal modes by a unitary $U_e$, both calibrated independently. Require
   $$A_y T_e=\mathrm{Ad}_{U_e} A_x.$$
   The actions of actual based returns by conjugation on traceless Hermitian matrices have no proper nonzero common real invariant subspace. This is stronger than irreducibility on states. Basis changes do not count as returns.
3. **One centered speed.** All modes at a given kick have the same absolute linear frequency. Equivalently $(Ak)^2=q(k)I$. This forbids a stationary third mode coexisting with moving ones. It assumes neither equal frequencies in different directions nor nondegenerate eigenvalues.

The first two imply the image at a base point is the entire traceless Hermitian space. This is where transport does work. A falsifiable alternative or additional check on that implication is **defect relocation**. Require that each small centered onsite defect $tB$ can be canceled by *moving* the full crossing by $k_t=O(t)$. Then $A(-k_t/t)\to B$. A finite-dimensional linear image is closed, so even a spanning set suffices. Conversely, with injectivity, surjectivity and a continuously differentiable symbol the inverse function theorem gives this local response. This second route does not need the assumption on returns. It does need access to all defect directions, including those breaking a material symmetry.

Now $D=n^2-1$. For every $n\ge3$, some kick would give $\mathrm{diag}(1,-1,0,\ldots)$, whose square is not scalar. Nonzero response excludes one mode. Therefore

$$n=2,\qquad D=3.$$

A two-by-two traceless Hermitian matrix has diagonal $z,-z$ and off-diagonal $x\pm iy$. Its square is $(x^2+y^2+z^2)I$. This supplies existence as well as exclusion. An example on the cubic translation group has $h=\sum_i\sigma_i\sin k_i$, with two independently implemented right-angle relabelings and corresponding spin conjugations. They need not be gravitational paths. The point is that the hypotheses can hold together.

**What pays for three?** Complex amplitudes, a regular crossing, complete mixing and the speed premise. Real symmetric traceless two-by-two responses span two dimensions. Dropping the speed premise admits all eight traceless generators for three modes. Removing completeness admits a two-dimensional plane of Pauli responses, or the five-direction Clifford example in the [mathematical audit](math-audit.md). Adding an invisible linear direction allows a fourth coordinate entering quadratically. Thus commutation alone fails. No dimension was set by specifying a doublet in advance.

## Angles, ruler, and a comparison that can fail

Write $A k=\sigma\cdot Vk$ after choosing a basis. The observer measures $q(k)$ as the squared half-splitting slope. For nonzero kicks,

$$
G=V^TV,\quad G_{ij}=\tfrac12\mathrm{tr}(A_iA_j),\qquad
\cos\theta=\frac{q(k+l)-q(k)-q(l)}{2\sqrt{q(k)q(l)}} .
$$

The difference between the product of the squared norms and the squared dot product is the sum of three squared minors, proving the cosine bound. The matrices obey $T_e^T G_y T_e=G_x$. With irreducible returns even two proposed invariant positive forms at a base differ only by scale. The relative self-adjoint map has invariant eigenspaces. Changing an internal basis leaves all these tests invariant. Central signs of spin lifts, including the sign of a full turn in LAW-0482, disappear under conjugation.

A displacement $u$ is dual to phase, with observable pairing $k(u)$. The linear packet travel norm is

$$
d_G(u)=\sup_{q(k)\le1}k(u)=\sqrt{u^T G^{-1}u}.
$$

Apply Cauchy–Schwarz to $Vk,V^{-T}u$, attaining equality with parallel vectors. The centered group velocity $Gk/\sqrt{q(k)}$ has unit dual norm. For example slopes $2,3,6$ on orthogonal calibrated generators with vanishing mixed terms give equal travel times for displacements $(2,0,0),(0,3,0),(0,0,6)$. A rigid background assigning equal lengths to primitive steps with a universal isotropic speed fails this comparison. An anisotropic medium in fixed space predicts the same travel times. Multiplying all rates by $a$ divides travel times by $a$. Embedding identical tuned couplers at spacings $b$ and $2b$ preserves the whole abstract experiment. A physical metre still costs a length standard. Stitching local dual norms into a manifold requires a consistent displacement assignment, connectivity, and a continuum limit.

**Return test.** Use two vertices and three distinct paths between them. Gauge the tree edge to identity on both sides. Compare the other two based returns. If the kick returns are $X,Y$ (right-handed quarter turns around orthogonal axes), their individual traces are 1 and their product has trace 0. The rival internal pair $X,X$ matches both individual conjugacy classes and the tree calibration, but its product has trace $-1$. No choice of relative frames fixes that. For an internal spin lift $u$ read $\mathrm{tr}(\mathrm{Ad}_u)=|\mathrm{tr}\,u|^2-1$ by tomography. The rival matches individual traces only. Complete simultaneous tomography would already expose it. A two-connection rival with exactly conjugate returns copies every record.

The test also has a finite margin. For a missing line or plane with unit normal $r=(x,y,z)$ use projector $P=rr^T$ or its complement. Then

$$
\sum_{R=X,Y}\|RPR^T-P\|_F^2=4-2(x^4+y^4)\ge2 .
$$

Indeed $r^TXr=x^2$, $r^TYr=y^2$. If both independently reconstructed internal rotations are within operator norm $\epsilon$ of the targets in a common basis, the combined root defect for a line can fall by at most $2\sqrt2\,\epsilon$ via the triangle inequality. The complementary plane has the same defect. This protects the irreducibility check for $\epsilon<1/2$. It gives no lower bound on the least response to an unmeasured kick.

## A curvature obstruction

Strengthen tangent agreement to additive bijections on **entire** primitive phase tori. Lifting to their covering spaces forces integer unimodular matrices. The positive form bounds all columns of a return, so only finitely many exist. Adjoint transport preserves orientation. Its trace $1+2\cos\theta$ is integral. The possible angles in $[0,\pi]$ are $0,60,90,120,180$ degrees. The 60 degree endpoint is attained by a hexagonal plane plus a fixed axis. A differentiable connection on a continuum admitting arbitrarily small contractible loops would then have identity return on every sufficiently small loop and zero smooth curvature. Singular defects and open paths escape. Real tangent transport drops the integral restriction, but also drops this novel prediction. See [measurements](data.md).

## Three phase directions can hide nine-dimensional growth

Here is a stronger, exploratory test of physical interpretation. Restrict repeat groups to finitely generated torsion-free nilpotent groups, and require that the irreducible rotations on phases lift to automorphisms of the moves. Write $V_i=(\Gamma_i/\Gamma_{i+1})\otimes\mathbb R$ for the lower central layers. Then $\dim V_1=3$. Commutation gives an equivariant surjection

$$
\bigwedge^2 V_1\longrightarrow V_2 .
$$

Modulo the next layer the commutator is bilinear, alternating, and generates that quotient. The invariant metric and orientation identify the domain with the irreducible vector representation. So the second layer vanishes or has all three directions. Further layers are generated by brackets with $V_1$. By the [Bass–Guivarc'h formula](https://www.maths.ox.ac.uk/drutu/tcc3/LectureJanuary27.pdf) the word-ball exponent satisfies

$$
Q=\sum_i i\dim V_i\quad\Longrightarrow\quad Q=3\quad\text{or}\quad Q\ge9.
$$

The gap depends on rotations acting on the group itself. For example a Heisenberg group times a line has $Q=5$ and a preferred plane. No such gap is claimed for generic graphs.

For an exact witness use integer triples $x$ and three central counters $a_{ij}$, $i<j$, with product $(x,a)(y,b)=(x+y,a+b+(x_i y_j)_{i<j})$. Associativity follows by bilinearity. It is the free step-two nilpotent group on three generators. Signed permutations lift by permuting or inverting generators. All character phases, the centered symbol, the linear velocities in that sector, and the two return tests agree with the ordinary lattice. In the extension a rectangular commutator leaves $x=0$ and advances one counter. It is an actual distinct endpoint. The dual norm is only a pseudometric on these sites. The horizontal radius is order $R$ and the central range order $R^2$ in each plane, giving $Q=9$. Direct enumeration gives 833 versus 128,841 sites through eight moves. These finite counts are checks, not estimates of asymptotic exponents.

This example uses character-sector agreement. Localized wave packets and the regular representation can distinguish it. It would be circular to assume all displacement records were characters and then claim to have derived ordinary space. The decisive experiment reads endpoint identity after a commutator **in addition to** phase and spin. No angular-momentum recoupling theorem supplies that reading.
