# Independent charged-sector review · When does changing labels change the physics?

[Main protocol](gate.md) · [Directional follow-up](direction-gate.md) · [Evaluator](spin.py) · [Results](spin.log)

I received the exchange rule and expected light and heavy mode count. I tested changes of variables on arbitrary compact links and the sign of the transfer on a gauge-invariant operator. I then checked the directional extension after the direct-sum objection. The following spectral statements concern the free uniform background unless explicitly qualified.

## Where the four tastes in LAW-0505 came from

On a staggered charged field use $S_i f(x)=(-1)^{\sum_{j>i}x_j}f(x+\hat i)$, translating the links with the field. Then $S_i^2$ translates two steps and $S_iS_j=-S_jS_i$ for distinct directions. At fixed blocked momentum divide by the one-step Bloch phases. The four involutions generate the complex Clifford algebra $M_4(\mathbb C)$. Every finite-dimensional module has dimension a multiple of four. At zero offset the 16 corners separately carry the kinetic matrices with signs from the **lower** bits. Those anticommute among themselves and commute with all four shifts. Their 16 products times the 16 shift products form 256 mutually orthogonal operators. Hence near a free crossing there are four Dirac components times four independent tastes. An invariant constant mass commuting with the shift algebra is scalar on this taste index.

Dressing a charged operator with a translated Wilson path to a compensating boundary preserves the sign at the matter end if the far endpoint carries no compensating staggered sign. This requires a covariant dressing and an allowed electric flux sector. A gauge transformation by −1 acts trivially on strictly gauge-invariant neutral records. A meson with two matter ends acquires both signs, and the shifts commute on it. On a closed torus a lone net electric charge violates Gauss' law. The algebra on undressed fields alone therefore gives no proof of four isolated charged particle poles in a strongly coupled vacuum. Nor does it prove that selecting a single external channel removes the other tastes from loops.

[Staggered shift symmetries](https://arxiv.org/abs/2405.03037) give this multiplicity in the continuum. [Adams](https://arxiv.org/abs/1008.2833) and [Hoelbling](https://arxiv.org/abs/1009.5362) change the mass operator. [Later symmetry tests](https://arxiv.org/abs/2411.07780) and [the 2026 Hamiltonian study](https://arxiv.org/abs/2604.02078) illustrate the importance of the remaining discrete symmetries. [Overlap fermions](https://doi.org/10.1103/PhysRevD.82.114503) have a different kernel and a free reflection-positivity result. That result does not transfer automatically to this compact measure. Switching to Wilson spinors replaces the staggered kinematics and supplies a four-component spin representation. The three heavy labels below are new fields.

## A rival identical on every link configuration

Let $A=4+m$, $m>0$, and $H=\sum_i(P_i^- U_i+P_i^+ U_i^\dagger)$, where $U_i$ includes the shift and $P_i^\pm=(1\pm\gamma_i)/2$. Each directional summand is unitary. Thus $\|H\|\le4$. The operator $AI-T\otimes H$ with $T=(J-I)/3$ is a singlet $AI-H$ and three copies of $AI+H/3$. On even extents the unitary $\epsilon(x)=(-1)^{\sum_i x_i}$ conjugates H to −H for every gauge field. Consequently, with V sites and $D_W(M)=(4+M)I-H$,

$$
 \det D=3^{-12V}\det D_W(m)\det D_W(8+3m)^3 .
$$

Every determinant here is positive by gamma-five Hermiticity and strict positivity of the Hermitian part. All correlators map to the conventional model when sources transform too, including the factor $\sqrt3\epsilon$ per heavy endpoint. Both models have the same compact measure without any bare Maxwell term. Every record likelihood agrees. More labels with identical off-diagonal mixing simply give $n-1$ copies of mass $(n-1)(4+m)-4$ for $n\ge2$.

For Wilson mass M define $a=1+M+\sum_j(1-\cos p_j)$ with j spatial. The positive free pole satisfies
$$\cosh E=(1+a^2+\sum_j\sin^2 p_j)/(2a).$$
A corner with j spatial π components gives $E=\log(1+M+2j)$. The light branch has a single zero at vanishing m and momentum. The three heavy branches start at $\log(9+3m)$ in the transformed basis. In the original basis these modes are shifted by π on every axis. A bare singlet gap does not guarantee a renormalized gap. The Wilson term breaks the naive chiral symmetry and allows additive mass renormalization.

## One-layer reflection sign

Ordinary link reflection of the original labels has a negative test even after integrating the gauge field. Let l be the singlet and h one negative-hopping flavor. Take $F=\bar l_y\gamma_5 h_y$ on the first positive time layer, multiplied by the fully saturating scalar Grassmann monomial for every other site of the positive half. Use the conventional Wilson adjoint so reflection contributes $-\bar h_x\gamma_5 l_x$ on the adjacent negative layer. A saturated site has no remaining hops and its monomial can be normalized by the top power of the scalar mass insertion. Reflection leaves those even monomials invariant. Only the pair x,y survives. Take all extents at least four to avoid a second direct connection.

On these sites $H_{xy}=P^- U$, $H_{yx}=P^+ U^*$, hence $H^2=0$. The propagator for hopping coefficient t is $I/A+tH/A^2$. Fermion contraction cancels the adjoint minus sign. Using $\gamma_5P^+\gamma_5=P^-$, the reflection form divided by positive determinant and spectator factors is
$$
 \frac{2t_l t_h}{A^4}=-\frac{2}{3A^4}.
$$
The link phase cancels. This gauge-invariant algebraic test is not a proposed practical preparation.

In the rephased variables the same Wilson calculation gives the positive sign. The original reflection exchanges opposite site parities, so pulling the Wilson reflection back adds the heavy-sector sign. A site-reflection plane preserves parity. The rephased hopping parameters $1/[2(4+M)]$ are below $1/6$, within the ordinary Wilson transfer condition. See [Lüscher](https://bib-pubdb1.desy.de/record/396349) and [Menotti and Pelissetto](https://doi.org/10.1016/0920-5632(88)90171-5). At zero plaquette coupling use the nonnegative limit and allow null states. Equivalently, a one-layer translation in the original basis combines ordinary evolution with heavy parity, whose square disappears after two layers. A choice of adjoint and charged sources matters. The alternating sign supplies no real-time clock.

## Directional extension · how many heavy branches?

Take the proposed $T_i=P+v_i v_i^T$, with P projecting onto the uniform singlet and $v_i$ the four unit tetrahedral vectors in its orthogonal complement. Singlet transfer remains exactly Wilson. Triplet projectors $Q_i=v_iv_i^T$ obey $\sum Q_i=4I/3$. All crossing matrices are positive semidefinite. They admit square-root factorization in the usual Wilson link-reflection argument. In particular, on the triplet the negative mixed pair witness above is gone. One may regularize all $T_i$ by $(1-\delta)T_i+\delta I$, normalize the temporal matrix by congruence, and use the positive spatial Wilson block, bounded below before congruence by $A-3$. The zero-plaquette, zero-regularization limit need only be semidefinite. This permits auxiliary fields.

For any chosen temporal cut 0, only one triplet combination can hop through it. Write the free triplet spatial block as
$$
 D_s=A I-\sum_{j\ne0} Q_j\otimes(\cos p_j-i\gamma_j\sin p_j).
$$
Its Hermitian part is at least $(A-4/3)I$. Eliminate the two directions orthogonal to $v_0$ via Schur complement. The remaining spin matrix R inherits the lower bound by evaluating $D_s$ on the vector with its eliminated components set to their stationary solution. Its form is $R=aI+i\mathbf b\cdot\boldsymbol\gamma$ with real coefficients. Indeed the convergent spatial resolvent expansion has real symmetric flavor matrices. Reversing any word preserves its flavor contraction between the two $v_0$ endpoints, while reversing its spin product changes sign for Clifford grades two and three. These grades cancel. Only grades zero and one remain.

Thus the same pole equation holds with $\sum_j\sin^2 p_j$ replaced by $|\mathbf b|^2$ and $a\ge A-4/3>1$. The free triplet contains **one propagating heavy Dirac branch per choice of cut**. The other two combinations are auxiliary and have no extra finite temporal poles. The branch obeys $E\ge\log(8/3+m)$ and at zero spatial momentum $E=\log(11/3+m)$. The zero-momentum auxiliary inverse block is $(8/3+m)I$. No fixed-flavor diagonalization makes all four projectors commute. This can change gauge loop weights without generating a light internal oscillator.

The singlet and heavy sectors have separately conserved vector number in both proposals. A pure electromagnetic vertex cannot convert one into the other. A relative phase readout would need a new mixing source, corresponding charge and energy accounting, and a time reference or conditional detector. In particular the near-zero electron gap cannot be combined with the cutoff partner as a freely accessible low-energy clock. A neutral electron–positron pair is a different candidate.

The [tests](spin.log) include the complete corner algebra, determinant equivalence for twelve random compact fields, 312 two-site reflection tests, and 243 directional Schur checks. They do not prove a deconfined phase or the interacting spectrum.
