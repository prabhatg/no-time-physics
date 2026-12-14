# Can the bulk and anomaly select three families?

**No, even at the level of admissible leading supersymmetric bundle data.** The standard embedding is doing essential work. Two attacks separate the geometry from the bundle choice. The first fixes the proposed three-generation space and even its visible cohomological source. The second tests stable irreducible bundles at the same visible gauge algebra on another smooth space.

## Same Tian–Yau quotient and boundary classes

Take the [two-orbit realization](geometry.md). On either cubic surface in the L,E,F basis set

$$U_1=(-2,2,0),\quad U_2=(-2,0,2),\quad U_3=(4,-2,-2).$$

Each is orthogonal to the anticanonical vector under $Q=\mathrm{diag}(1,-3,-3)$. Their Gram matrix has diagonal −8 and off-diagonal 4. Place both copies on the visible side, $D_i=(U_i,U_i)$, and take $V_1=\bigoplus_i\mathcal O(D_i)$, $V_2$ trivial and W empty. Choose the last linearization as the inverse of the first two in product so $\det V_1$ is trivial downstairs. For any $X=xA+yB$ in the positive cone all slopes $C(D_i,X,X)$ vanish. The direct sum is polystable at that locus, admitting a zero-slope Hermitian Yang–Mills connection. This is a locus of marginal stability. It gives no claim of stability against arbitrary moduli perturbations.

For any $J=(J_1,J_2)$ put $u=A\cdot J_1,\ v=B\cdot J_2$. Each square pairs to $-8(u+v)/3$ because cross terms are killed by primitivity. Therefore

$$c_2(V_1)J=-\tfrac12\sum_i C(D_i,D_i,J)=4(u+v)=c_2(TY)J.$$

There is no missing torsion class in this example. Weak Lefschetz identifies the simply connected cover's second homology with that of the product. In each factor the cyclic action fixes the line and permutes two triples of exceptional classes. Coinvariants are free of rank three per factor. In the Cartan–Leray homology sequence for the free quotient the other total-degree-two terms vanish since the cover has $H_1=0$ and $H_2(\mathbb Z_3,\mathbb Z)=0$. The only remaining possible incoming differential is from a quotient of $H_3(\mathbb Z_3,\mathbb Z)=\mathbb Z_3$ to a free group, hence zero. Thus $H_2(Y,\mathbb Z)=\mathbb Z^6$ and by duality $H^4$ has no torsion.

Every $C(D_i,D_j,D_k)$ is zero, as is $c(D_i)$. Hence every line has zero holomorphic index and $\int c_3(V_1)=0$. The net $E_6$ index is **zero**. [Exact verification](geometry.log). The visible gauge algebra has additional Abelian generators before possible axion masses. The example is sufficient to defeat an inference from bulk and anomaly alone. It does not match the entire boundary theory. In particular the standard-embedding Yukawa calculation cannot be applied to this different bundle.

A separate consistency check uses the hypersurface Koszul sequence. On the surface, $U_i$ and $U_i-A$ have only $H^1$ of dimension three. For instance ampleness excludes sections of nonzero primitive classes and Serre duality excludes their corresponding degree-two classes. Surface Riemann–Roch gives −3 in both cases. Thus on the cover the charged $H^1,H^2$ of each line are a kernel and cokernel between two nine-dimensional spaces. Net zero does not by itself count vectorlike pairs. We leave their ranks open.

## Stable quintic counterexamples

Let H be the hyperplane on the smooth Fermat quintic. Then $H^3=5$ and $c_2(T)=10H^2$. Use a generic map in
$$0\to V\to\bigoplus_i\mathcal O(b_i)\to\bigoplus_j\mathcal O(d_j)\to0.$$

These are positive rank-three kernels. All rows below have $\sum b_i=\sum d_j$ and $\sum d_j^2-\sum b_i^2=20$. Thus $c_1=0$, $c_2(V)=10H^2$, hidden trivial, no five-branes, visible source $5H^2$ throughout. The net is $5(\sum d_j^3-\sum b_i^3)/6$.

| b | d | Net 27s | Conjugates |
|---|---|---:|---:|
| 1,1,1,3,3 | 4,5 | 110 | 0 |
| 1,1,2,2,2 | 3,5 | 105 | 0 |
| 1,1,2,2,3,3 | 4,4,4 | 100 | 0 |
| 1,2,2,2,2,2 | 3,4,4 | 95 | 0 |
| eight 2s | 3,3,3,3,4 | 90 | 0 |

The 105 and 90 rows are also tabulated in [Anderson, He and Lukas, Table 4](https://arxiv.org/pdf/hep-th/0702210), which uses additional search filters. No priority claim is made for the other examples. We check existence independently for each row.

* All entry degrees are positive. Evaluation at any point spans the full rectangular matrix space. The rank-drop condition has codimension four, exceeding the threefold dimension. The incidence variety therefore projects to a proper closed subset of parameter space. A generic map is everywhere onto.
* A nonzero full column minor on sections proves injectivity on a nonempty open set. [The calculation](monads.py) chooses deterministic integer coefficients, reduces by $x_4^5=-\sum_{i<4}x_i^5$ and finds full column rank modulo the prime 1009 for each matrix. The same minor is nonzero in characteristic zero. The open sets intersect by irreducibility. This proves generic existence without asserting the specific rank witness is everywhere onto.
* Hence $H^0(V)=0$. The dual sequence and vanishing of $H^1(\mathcal O(-d))$ give $H^0(V^*)=0$ and similarly $H^1(V^*)=0$ via $H^2(\mathcal O(-d))=0$. These line vanishings follow from Serre duality and Kodaira vanishing. Picard rank one and $\wedge^2V=V^*$ exclude any nonnegative-slope rank-one or rank-two destabilizer by taking its determinant and multiplying by a section of the resulting nonnegative twist.
* Thus the kernels are stable. On a simply connected quintic the connected irreducible rank-three special unitary holonomy could reduce to the real three-dimensional representation, but self-duality would force zero third Chern number. The nonzero indices exclude this. The visible commutant is $E_6$. As a further check, the dimension difference of the section spaces equals each tabulated net. [Certificates](monads.log)

This attack changes the family count while preserving the gravitational and gauge topological inputs and the visible gauge algebra. It is a counterexample within the leading compactification framework. Neither attack supplies a complete stabilized quantum vacuum.
