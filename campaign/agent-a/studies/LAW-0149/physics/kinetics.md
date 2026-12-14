# Physical stress test of moving and fixed branches

An internal adversarial check using the two mixed cubics and pole data in LAW-0147. This calculation tests what the holomorphic information can determine. It assumes the classical singlet superpotential, the moving tangent reference, zero charged fields and no extra sources of mass. No measurement or independently derived Calabi–Yau kinetic metric enters.

## A two-mode consequence of a surviving branch

Write the cubic as $C z_\perp q(s)$ with $C\ne0$, $Q=q''$, $u=dz_\perp$ and $w=(Qa)^T ds$. At a candidate path $s=t a+O(t^2)$, $z=t\nu+O(t^2)$, assume $q(a)=0$ and $w\ne0$. The order-two bundle equation requires $\nu_\perp w=0$. Thus even with the other eight shape velocities present,

$$
 W''= C t (u\otimes w+w\otimes u)+O(t^2).
$$

The leading matrix has rank two. It concerns the full neutral bundle and shape block. It does not count charged pairs. Higher orders may rule out a path altogether. For an actual supersymmetric Minkowski branch, assume a regular positive kinetic metric and no other leading mass or gauging in this sector. Let $r=\|u\|_*\|w\|_*$ and $c=|\langle u,w\rangle_*|$ in the dual metric at the origin. The two leading masses in Planck units are

$$
 m_\pm = e^{K_0/2}|Ct|(r\pm c)+O(|t|^2).
$$

Indeed, canonical normalization gives the singular values of the symmetric mass matrix [as follows from the supergravity equations (2.5)–(2.10)](https://arxiv.org/pdf/hep-th/0511042#page=5). A unitary basis and phases reduce the two covectors to $(A,0)$ and $(B,D)$ with $A,D>0$ and $B\ge0$, up to an irrelevant overall phase. The characteristic polynomial on this plane is $(\lambda-c)^2-r^2$. Strict Cauchy–Schwarz gives $r>c$. Equality of the two slopes requires dual orthogonality. A regular metric preserves the count even if mixing splits the slopes. The remaining singular values in this block are $O(|t|^2)$.

**A symmetry test forces equal slopes.** For missing index $j=0$ at 0111 or $j=3$ at 1110, rotate $x_j$ by $\omega$ and $y_j$ by $\omega^{-1}$, with $\omega^3=1$ primitive. This preserves the Fermat equations, residue volume and missing-diagonal monomial and commutes with the free quotient. The normal covector $u$ is invariant. On the other hand, [lifting every invariant End class](phasepair.py) shows that every nonzero row of $Q$ has exponent $1$ or $2$ under this rotation. Thus $w$ has no invariant component, including when it is a sum of distinct characters. If the kinetic metric at the reference point preserves this one phase, averaging the inner product over its three powers gives $c=0$. Invariance at the reference point suffices even if the moving tangent breaks the symmetry. The stronger check using independent rotations of the two coordinates finds no End class of the missing monomial's joint weight $(1,1)$ in either geometry. See the [character counts](phasepair.log).

The equality is a conditional structural relation for moduli. Supersymmetry breaking may split the pair. A nonunit limiting ratio $m_+/m_-$ on such a branch would falsify at least one hypothesis. Finite-amplitude splitting at higher order is allowed. The measurement would need to resolve the neutral block in a regime where other mass sources are subleading.

A pole in the bundle compensation could suggest a finite shape mass. Test the reduced potential $W=h(t x z-t^2x^2/2)$, with $x$ along the pole and $h\ne0$. At $x=z=0$ its Hessian in $(x,z)$ sends $(1/t,1)$ to $(0,h)$. Its determinant is $-h^2t^2$ and trace $-ht^2$. Both singular values tend to zero like $|ht|$ in unit kinetic coordinates. Eliminating $x$ algebraically gives a constant Schur complement even though the purported heavy diagonal entry is smaller than the mixing. This illustrative block only matches the response mechanism.

## A comparison that changes sign

Use unit shape metric and a diagonal bundle metric equal to identity except $G_{25,25}=k>0$ at 0111. This comes from a local quadratic Kähler potential invariant under the phase test above. Changing this entry preserves the lengths of the three displayed bundle tangents, the holomorphic equations and the charged ranks. Compare masses per **bundle displacement** $|t|\sqrt{a^\dagger G a}$ in the chosen frame. Total path length can include shape motion. Strip off the common factor $e^{K_0}|C|^2$ from the squared slope.

| Candidate | Nonzero components of $Qa$ | Squared slope |
|---|---|---:|
| 0111 pure 16 | $-2e_{23}$ | $4$ |
| 0111 balanced 12,13,16,17 | $-2e_{23}+e_{22}$ | $5/4$ |
| 0111 mixed $a_{16}+3a_{21}+a_{24}$, conditional | $e_{15}-2e_{23}+2e_{25}$ | $(5+4/k)/11$ |
| 1110 equal coefficients 12,13,15,16 (asymmetric) | $-2e_{20}-2e_{21}$ | $2$ |

For $k=1$ the mixed slope would be smaller than the balanced 0111 slope. For $k=1/4$ it would be larger. Equality occurs at $k=16/35$. These are two positive local effective metrics compatible with the displayed holomorphic tests. A compactification can impose additional kinetic constraints. No common normalization across geometries has been established. To test a mass ranking one needs at least the dual Gram matrix of the two covectors, the tangent norm and the superpotential normalization. Even a verified ranking would give no potential along a supersymmetric family with identically zero $W$ and F and D terms.

## D terms and anomaly conditions

For an **actual** small holomorphic family of locally free bundles deforming $TX$, fix an invariant relative polarization and assume the fibers remain smooth strict Calabi–Yau threefolds with free action. Irreducible tangent holonomy gives stability at the reference fiber. Openness of stability and Donaldson–Uhlenbeck–Yau then give a local zero-slope Hermitian Yang–Mills solution, including for moving fibers. The semisimple visible D terms vanish at the charged origin. A finite jet gives no such existence statement. Neither this argument nor the charged pair count singles out one geometry.

There is a stronger check than vanishing Wilson curvature. For the specified lift $(\omega I,I,I)$ the color bundle is $L^{\oplus 3}$ for a flat line with $L^{\otimes 3}$ flat-trivial. In integral differential cohomology write $x=\widehat c_1(L)$, so $3x=0$. The [differential Whitney formula (14.2.2)](https://adebray.github.io/papers/diffcoh.pdf#page=148) gives

$$
 \widehat c_2(L^{\oplus 3})=3x^2=(3x)x=0 .
$$

This removes even the fractional degree-four Chern–Simons contribution of that factor, for an integral multiple of the fundamental $SU(3)$ class. For a lifted product of two $SU(3)$ factors the pulled-back integral degree-four class is a sum of such multiples since there is no degree-two class on $BSU(3)$. This assumes an actual product lift. For contrast, exponents $(0,1,2)$ are also determinant one but give $2x^2$. Its coefficient is nonzero modulo three, although $x^2$ itself could vanish. Flatness alone would miss this distinction.

A smooth family also preserves $c_2(E)=c_2(TX)$ under local topological identification. This equality leaves the pointwise Bianchi equation open. For example, in [the convention of equation (3.12)](https://arxiv.org/pdf/1509.08724#page=12), varying $A$ while holding the tangent connection fixed gives $d\delta H=(\alpha'/2)d\,\mathrm{tr}(\delta A\wedge F)$. Exactness does not imply zero. [Andreas and García-Fernández, Theorem 3.1](https://arxiv.org/pdf/1008.1018#page=5) give large-radius existence for individual stable holomorphic bundles under their hypotheses with adjusted geometric data. This does not fix a differential flux sector, hidden sources or effective scalar potential across a family. Applying the full parameter theorem of [Picard and Wu](https://arxiv.org/pdf/2401.05331#page=3) would require smooth bundle deformation space of expected dimension (BG4) and uses fixed complex structure. The known obstructions prevent assuming this at the 0111 origin.

## Reproduction and limits

Run `python kinetics.py` with SymPy and Z3 and `lean Kinetics.lean` with Lean 4.19. Compare [the Python output](kinetics.log) and [the Lean axioms](Kinetics.axioms). Run `python phasepair.py` with the LAW-0146 source directory on `PYTHONPATH` for the ambient character check. The scripts test the transcribed cubic matrices, reduced eigenvalue identity, pole example, metric reversal and Wilson arithmetic. Lean checks integer implications after clearing denominators, finite residues and the additive torsion argument. They do not formalize the geometric theorems or certify that a proposed mixed path exists.
