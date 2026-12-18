# A local Spin(10) gap with physical hopping

[Prediction](yuk-plan.md) · [Clifford and Casimir checks](yuk.py) · [Arithmetic](yuk.log)

**Analytical result.** On a graph of degree at most six, take one spin doublet of a chiral 16 at each vertex. Write the 32 annihilators after a particle-hole change as $d=(b_\uparrow,b_\downarrow^\dagger)$. Set

$$H_0=-g\sum_{x,a}J_{xa}^2,\qquad J_a=d^\dagger\Gamma_a d/2,\qquad
\Gamma_a=\begin{pmatrix}0&M_a\\ M_a^\dagger&0\end{pmatrix}.$$

Here $M_a$ are symmetric chiral blocks of charge conjugation times Euclidean Clifford generators, as built in the script (zero-based odd matrices carry i). These real Hermitian pair observables transform as a vector 10. Indeed the commutators of $\Gamma_a\Gamma_b/2$ with the ten matrices give the defining rotations. The two chiral blocks are conjugate and the symmetric pair uses the antisymmetric spin tensor. In the original variables the squares contain a four-creation term and its adjoint as well as number-preserving pieces and their normal-ordering terms. Keep all of them. The continuous number symmetry is broken to order four. No scalar expectation value is put in.

## Atomic spectrum

The ten Hermitian generators and the 45 Hermitian commutators $[\Gamma_a,\Gamma_b]/(4i)$ generate Spin(11) on one-particle states and by exterior lift on Fock space. Thus $\sum J_a^2=C_{11}-C_{10}$. Use the standard orthogonal-group branching rule in highest-weight coordinates. For doubled weights $w$ the quantity $4C_n$ is $\sum_j w_j(w_j+2(n-2j))$. Allowed doubled Spin(10) weights interlace, $w_1\ge u_1\ge w_2\ge\ldots\ge w_5\ge |u_5|$, with common parity r. The maximal Casimir difference at fixed w uses $u=(w_2,w_3,w_4,w_5,r)$ up to sign of the last entry. Four times the difference is then
$$w_1(w_1+18)-2\sum_{j=2}^5 w_j-r^2.$$

The one-particle spinor has 16 weights of each sign in coordinate one, all of magnitude 1/2. Filling all positive and no negative ones saturates $w_1=16$ uniquely with all other entries zero. Its weight is dominant and highest since the subspace at that first coordinate is one dimensional and the remaining rotations preserve it. This single irrep branches multiplicity-free to ordinary Spin(10) symmetric traceless ranks j from 0 to 8. Their energies in units g are $-136+j(j+8)$. All remaining highest weights give a difference at most $486/4$ by integer enumeration over a superset. The ground is a unique singlet, the first gap **9g**, and all odd states cost at least **14.5g**. A single fermion or hole on the singlet reaches precisely 14.5g when nonzero. Tensoring the top irrep with the minuscule spinor shifts each coordinate by ±1/2. The first coordinate 8.5 cannot occur, leaving $(7.5,.5,.5,.5,.5)$ and the Spin(10) spinor. Combined addition and removal have weight one. Reversing the sign gives a degenerate minimum including the d vacuum and filled shell, both annihilated by all generators.

## Uniform stability estimate

In g units add even self-adjoint edge terms $V_e$ of norm at most $32/1024$. This includes physical flavor-diagonal hopping $-t\sum_{i=1}^{32}(b_{xi}^\dagger b_{yi}+{\rm h.c.})$ at $|t|/g\le1/1024$, or exchange within the same total edge budget. Use tensor products graded by fermion parity. Each local vacuum below means the even atomic singlet with its energy shifted to zero. Write $\Omega$ for the product. The additive energy operator D on the subspace with excitations at exactly the nonempty set M obeys $D_M\ge9|M|$.

For a vector $s_M$ in that subspace, the pure creator $S_M$ replaces the local product vacuum on M by $s_M$ and kills any input excited there. Use even vectors only. These creators commute, with overlapping products zero. Set $S=\sum S_M$, $\eta=\max_i\sum_{M\ni i}|M|\|s_M\|$. Then $e^{-S}De^S=D+[D,S]$ with pure creations $D_M s_M$. Expand each $e^{-S}V_e e^S$ into nested commutators. Since the creators commute, each marked M must touch the original edge e, whatever the order. In each left/right monomial the support outside e consists of disjoint newly created excitations, or the monomial vanishes. Its operator norm is bounded by $\|V_e\|\prod\|s_M\|$ before the factorial. There are $2^n$ choices at order n.

For each site i sum these bounds over all monomials whose union of supports contains i. Edges containing i cost at most $6(32/1024)e^{4\eta}$. Otherwise mark a creator containing i. At most $6|M|$ edges touch that creator. The n marking choices cancel the last factorial factor, costing an additional factor at most $2\eta$. Hence on the ball $\eta\le.1$ the sum is bounded by
$$K=6(32/1024)e^{.4}(1+.2)<27/80.$$

On vacuum each monomial splits into at most four orthogonal excitation patterns according to its two endpoints. The sum of vector norms is at most twice the monomial bound. Choose the map $s'_M=-D_M^{-1}(\sum_e e^{-S}V_e e^S\Omega)_M$ on nonempty sets. Its weighted norm is at most $2K/9<.1$. Finite-dimensional Brouwer gives a fixed point and hence an eigenvector $e^S\Omega$.

For each monomial subtract the pure creators reproducing its vacuum output, including the scalar identity for the empty pattern. The subtractions sum exactly to the canceled creators and the eigenvalue. Each residual kills inputs with no excitation on its support by even locality. In the norm summing Hilbert norms over excitation sets its output on a single input set costs at most four times the monomial bound, two for the original endpoint split and two for the subtractions. Thus on the quotient by the vacuum, each input column M costs at most $4K|M|$. For $\Re z<9-4K$ the resolvent expansion converges because $\max_M 4K|M|/(9|M|-\Re z)<1$. Similarity preserves the real spectrum. This proves simplicity and **gap at least $153g/20$ in every finite volume**, including the thermodynamic lower limit of these gaps. The estimate is conservative. The proof uses no translation symmetry. Only its scalar budgets and representation arithmetic are machine checked.

Coupling this system to an already gapless target invalidates $D_M\ge9|M|$. This is a gapped symmetric interacting lattice system. Whether replacing the determinant by these squares removes the wrong Weyl species while keeping the desired spectrum is open. A massive local fermion on this graph need not be confined.
