# Why four ports? A conditional choice with an open range

## Stated hypotheses

At the seed, try an integer number m of channels. Each carries one complex amplitude. Give the local unitary scatterer a two-dimensional sector at eigenvalue +1 and a common phase $e^{i\delta}$ on the complement. Write $C=P+e^{i\delta}(I-P)$ with rank-two orthogonal projector P and $m\ge2$. The opening law is the involution $\delta=\pi$. Calling a sector slow means slow relative to the update at zero momentum. No absolute frequency has been measured.

The doublet is a candidate for the smallest complex carrier of a nontrivial spin rotation compatible with [0430](../LAW-0430/cone.md). A complex line has trivial projective dynamics. Choosing complex amplitudes, exactly one doublet, one complementary phase and the matching of entry to exit are **physical postulates**. The previous result does not force them. A dimension-selecting number remains in the input.

We price a port reused immediately because a channel might need a cycle to clear. This hypothesis is specified before computing the spectrum. Define

$$
R=\frac1m\sum_i |C_{ii}|^2,\qquad F=R+\lambda m .
$$

R is the probability of continuing in the same channel with uniform inputs. λ is dimensionless cost relative to one repeat. This is a proposed selection law, with no thermodynamic energy unit. Assume the seed can vary m by one and rebalance its scatterer before growth. This is adaptation of the seed. The graph then propagates its arity by incidence. Growing an arbitrary disordered graph into this one is a different test.

## Exact first decision

Set $c=\sin^2(\delta/2)$ and $p_i=P_{ii}$. Since $\sum p_i=2$,

$$
R=1-c+\frac{c}{m}\sum_i(2p_i-1)^2
\ \ge\ 1-c+c(4/m-1)^2.
$$

Equality holds with equal diagonal, realized by the first two columns of a unitary discrete Fourier matrix. For $0<9\lambda<c$ the unique optimum in arity is **four**. Three costs $c/9-\lambda$ more, two costs $c-2\lambda$ more and every m above four costs more in both terms. The balanced cost decreases from two to three to four and increases thereafter. Greedy one-port steps converge in $|m-4|$ accepted steps from any allowed start. [1,560 starts](price.log) confirm this over phases, costs and arities. The open interval is exact. No statistical error or catalogue fit enters. At the boundary three ties. With a closed phase gap the price alone prefers two.

The arity conclusion survives a range of the chosen scalar parameters. The cost rule itself is a choice. At rank q the balance term becomes $(2q/m-1)^2$ and sufficiently small positive prices select $m=2q$. Ranks one, two and three can therefore give layer dimensions one, three and five. At rank two, $\delta=\pi$ and $\lambda=1/8$ the winner is three ports. **Capacity and irreversibility alone do not select dimension.**

## Equal cost can conceal one-dimensional motion

For real a,b,c with $a^2+b^2+c^2=1$ (here c denotes a matrix entry) take

$$
C=\begin{pmatrix}
0&a&b&c\\
a&0&ic&-ib\\
b&-ic&0&ia\\
c&ib&-ia&0
\end{pmatrix}.
$$

This matrix is Hermitian with $C^2=I$, trace zero and no repeats. The three first-order speeds are $(|a|,|b|,|c|)/\sqrt3$ in the symmetric embedding. The choice $(1,0,0)$ has the same primary cost as the isotropic matrix but only one nonzero speed. The graph dimension and the dimension seen by matter are independent tests.

## Additional collision rule

After finding the degeneracy we [recorded](data-plan.md) a second hypothesis. For two independent uses of a given input define the probability of contending for the same output, averaged over inputs, as $H=m^{-1}\sum_{ij}|C_{ij}|^4$. Minimize $F+hH$ at the reflection phase. Use independent calibration trials, without boson exchange interference.

* At four ports, for each column of repeat probability r the sum of squared probabilities is at least $r^2+(1-r)^2/3$. Thus $R+hH\ge h/3+(1-2h/3)R$ with an additional nonnegative quadratic term. For $0<h<3/2$ a zero diagonal and equal off-diagonal moduli uniquely minimize the probability pattern. The matrix above attains it with $a=b=c=1/\sqrt3$.
* A sufficient open region selecting that pattern globally is $0<\lambda<1/9$ and $0<h<\min(3/2,3\lambda,3(1/9-\lambda))$. Drop the nonnegative collision cost for competing arities and compare with the exact first decision. At $(\lambda,h)=(.04,.02)$ the winner costs $1/6$ and the margin over other arities is at least $1/30$. This is an optimum claim. The first greedy descent proof applies to the primary cost alone.
* Rephase ports so the first row off the diagonal is real positive. Orthogonality with that row makes each of the other two nonzero entries in a lower row opposite. Hermiticity then forces them to be imaginary. Only the two conjugate orientations remain, up to relabeling. The relative phases chosen consistently between events determine the physical walk.

For this extra rule, let V be an isometry onto the + sector. The four effects $E_i=V^\dagger |i\rangle\langle i|V$ have trace 1/2 and pair overlaps $|P_{ij}|^2=1/12$. Writing $E_i=(I+n_i\cdot\sigma)/4$ gives unit Bloch vectors with $n_i\cdot n_j=-1/3$. Their tetrahedral frame supplies a Euclidean embedding of the same four abstract transfers. This is established qubit measurement geometry. Extending the same device over the graph needs a coherent frame, not required for anonymous growth.

At an interior node, the outgoing child that lacks another co-parent via a particular incoming parent is uniquely the continuation of that incoming type. This follows by subtracting the incoming unit and testing a different outgoing unit. Frames can be transported consistently on the ideal lattice. We assume that alignment, orientation and phase matching for transport. A distorted or independently scrambled material medium need not have the stated dispersion.
