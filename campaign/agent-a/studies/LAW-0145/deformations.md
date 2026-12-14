# Candidate local obstruction from the normal sequence

This is a proposed classical calculation at **fixed** X. Its sharp dimension count conflicts with a published singlet count. See [review](review.md) before using the strongest conclusion. A weaker rank bound survives without the disputed primitive determinant or the local completeness argument.

## 1. The coupling to compute

Use the cover, then take invariant singlets and the Wilson projection. Write $V=TX$, $E=(T_S\boxplus T_T)|_X$ for the direct sum of pulled-back tangents and $N=\mathcal O_X(A+B)$. Let $j=(d_S F,d_T F)$ along X. There is an exact sequence
$$0\to V\stackrel{i}{\longrightarrow} E\stackrel j\longrightarrow N\to0.$$

At leading large radius the holomorphic condition on the bundle is $\bar\partial_V^2=0$. Its variation on a charged zero mode z is $\bar\partial_V\delta z=-\eta z$ for a singlet $\eta\in H^1(\mathrm{End}\,V)$. Thus the mass obstruction is cup product $H^1(V)\to H^2(V)$ followed by Serre pairing with $H^1(V^*)$. Equivalently the mixed cubic in the holomorphic Chern–Simons functional has entries proportional to
$$\int_X\Omega\wedge \bar z_j\wedge\eta\, z_i.$$
Here the bar denotes the conjugate **representation**, an independent chiral field. This determines holomorphic zeros and ranks, up to invertible basis changes and common normalization. It does not supply physical mass eigenvalues.

For a bundle P on $S\times T$, use $0\to P(-A-B)\xrightarrow{F}P\to P|_X\to0$ and Künneth throughout. Write $U_S=H^1(T_S)$ (dimension 4) and $P_S=H^1(\Omega_S)$ (dimension 7), similarly for T. Surface facts used below include $T_S(-A)=\Omega_S$, $H^0(T_S)=H^2(T_S)=0$, $H^0(\Omega_S)=H^2(\Omega_S)=0$ and the vanishing of higher cohomology of the positive hyperplane bundle. It follows that
$$H^1(E)=U_S\oplus U_T,\quad H^2(E)=P_S\oplus P_T,\quad H^0(E)=0.$$
For example the extra degree-two term for the first summand is $H^1(\Omega_S)\otimes H^2(K_T)$. The section space of N has dimension $4^2-1=15$ with no higher cohomology. Consequently
$$0\to H^0(N)\to H^1(V)\to U_S\oplus U_T\to0,\qquad H^2(V)\simeq H^2(E).$$

## 2. Why the bilinear deformations cannot all acquire masses

Consider $\rho:\mathrm{Ext}^1(E,E)\to\mathrm{Ext}^1(E,N)$ by postcomposition with j. It is surjective for invertible bilinear F. Here is the argument separately for the S summand.

* Tensor the surface normal sequence by $\Omega_S$. The map $H^1(\mathrm{End}\,T_S)\to H^1(\Omega_S\otimes T_{\mathbb P^3}|_S)$ is onto because $H^1(\Omega_S(3A))=0$. The last vanishing follows from the twisted conormal sequence $0\to\mathcal O_S\to\Omega_{\mathbb P^3}(3)|_S\to\Omega_S(3A)\to0$ and the Euler sequence, using surjectivity of multiplication of quadratics by coordinates.
* By Euler the target is the cokernel of $P_S\to U_S^{\oplus4}$ given by multiplication by the coordinates. By restriction the corresponding summand of $H^1(E^*N)$ is the cokernel of $P_S\to U_S\otimes H^0(T,B)$ with F in place of the coordinate vector. The two cokernels are identified by the coefficient matrix of F. Indeed $d_S F$ on projective tangent lifts contracts the Euler middle term with the four coefficients of the x coordinates. The Euler radial vector maps to F, zero on X. The argument for T interchanges the factors.

By Calabi–Yau Serre duality the transpose $\mathrm{Ext}^2(N,E)\to\mathrm{Ext}^2(E,E)$ is injective. The exact sequence applying $\mathrm{Hom}(-,E)$ now implies every $i_*\eta\in\mathrm{Ext}^1(V,E)$ lifts to a class of $\mathrm{Ext}^1(E,E)$. Natural composition of extensions makes the mass map factor through $H^1(E)$. The 15 bilinear directions are killed. Invariant singlets can only connect matching characters. This proves the **coarser linear ceilings (4,2,2)**. Even those leave at least six bifundamental pairs at cubic order. This step does not assert a bound on arbitrary higher operators.

## 3. A sharper computation on the Fermat locus

For the Fermat cubic let $R=\mathbb C[x_0,\ldots,x_3]/(x_i^2)$ be its graded Jacobian ring. Twisting the tangent normal sequence by −A gives
$$0\to R_2\to P_S\to\mathbb C\to0,\qquad U_S=R_3.$$
Indeed constant ambient vector derivatives remove the four squares from the quadratics. The final dimension comes from $H^1(T_{\mathbb P^3}(-1)|_S)=\mathbb C$. Untwisted, cubic deformations are taken modulo linear multiples of the squares. Multiplication by a coordinate induces ordinary multiplication $R_2\to R_3$. It annihilates the class A since a local derivative of that coordinate gives a coboundary for its product with the logarithmic transition cocycle. No common kernel remains in $R_2$, as each nonzero square-free quadratic has a multiplier with a nonzero cubic coefficient. Thus $P_S=R_2\oplus\langle A\rangle$ as vector spaces. Apply the same construction to T.

The diagonal $H^1$ terms of End E pull back from the surfaces. The possible extra term would contain $H^0(\mathrm{End}\,T_S\otimes K_S)=H^0(\Omega_S\otimes\Omega_S)=0$ on a rational surface. They send $U_S$ to $H^2(T_S)=0$, and similarly for T. The cross group from S to T instead is
$$H^1_X(\Omega_S\boxtimes T_T|_X)=
\ker\big[U_S^*\otimes P_T\xrightarrow{F}P_S\otimes U_T\big].$$
The source is the degree-two cohomology of the twisted ambient bundle, by Serre duality on S. The untwisted ambient $H^1$ is zero. Acting on $U_S$ contracts the first factor by surface Serre pairing, via naturality of the Koszul boundary. The subspace $U_S^*\otimes\langle B\rangle$ always survives.

On the remaining 24 columns, dualize multiplication on S. The perfect complement pairing $R_i\otimes R_{4-i}\to R_4$ identifies the relevant dual factors with $R_1$ and $R_2$. The core map is
$$R_1(S)\otimes R_2(T)\xrightarrow{\ \sum f_i x_i y_i\ }R_2(S)\otimes R_3(T).$$
For unit weights the twelve columns $x_i y_j y_k$ with i distinct from both j,k have one remaining index and form a permutation block. For i among j,k fix the unmatched y index. The three choices for i map to the three unordered pairs containing i, with each column incident on two pairs. This gives four triangle-incidence blocks with determinant magnitude two. Scaling the coordinates, or taking the symbolic determinant, gives
$$|\det|=16\left|\prod_i f_i\right|^6.$$
This is a **commutative** square-free quotient. Replacing multiplication by exterior products would change the ranks. [Exact calculation](primitive.py) compares complement and transpose bases, resolves the three character blocks and tests off-diagonal matrices. At $(1,1,1,0)$ the rank is 18, so we do not extrapolate through rank loss. The swapped cross term uses the transposed bilinear.

The invariant cross maps therefore have form $(U_S^*)^G\otimes B$ and $(U_T^*)^G\otimes A$, of dimension two each. The two outputs carry trivial character. This gives linear rank ceilings **(2,0,0)** and a holomorphic mixed coupling in suitable bases
$$W_{\rm mix}\sim \bar L_B(s_1 L_{S1}+s_2 L_{S2})+\bar L_A(s_3 L_{T1}+s_4 L_{T2}).$$
Gauge indices are contracted within each conjugate pair. The two bar labels mean duals to the two output lines. No physical normalization equality is implied by absorbing factors into the four singlet coordinates.

## 4. Counting the proposed local directions

The same sequences give an upper bound, needed before making any finite-neighborhood statement.

* $H^0(\Omega_S\otimes T_{\mathbb P^3}|_S)$ is one-dimensional by Euler and the common kernel computed above. Hence $T_S$ is simple. Serre duality and rationality give $h^2(\mathrm{End}\,T_S)=0$. Riemann–Roch gives $\chi=4+A^2-4c_2(S)=4+3-36=-29$, so $h^1=30$. The three fixed points each have tangent weights $\omega,\omega^2$. The endomorphism trace is one and the Lefschetz denominator three. The alternating trace is one, hence trace zero on $H^1$, giving ten invariants.
* Per side $H^0(E^*N)$ has dimension one and $H^1$ has dimension $16-6=10$ by the same kernel/cokernel. Its invariant dimension in degree one is $6-2=4$. Higher groups vanish. Thus $H^0(E^*N)$ consists of the two differential components. Also $H^0(\mathrm{End}\,E)=\mathbb C^2$ since the cross summands have no sections (restrict by Koszul).
* $H^0(E(-N))=H^1(E(-N))=0$ by duality. Applying $\mathrm{Hom}(-,E)$ and $\mathrm{Hom}(-,N)$ to the normal sequence, using $H^{1,2}(\mathcal O_X)=0$, identifies $\mathrm{Ext}^1(V,E)$ and $\mathrm{Ext}^1(V,N)$ with the respective source and target of ρ. The map $\mathrm{Hom}(V,E)\to\mathrm{Hom}(V,N)$ is onto since the two scalar endomorphisms supply both differential components modulo the common one. Applying $\mathrm{Hom}(V,-)$ now identifies $\mathrm{Ext}^1(V,V)$ with $\ker\rho$.

Hence the candidate count upstairs is $2(30+4-10)=48$, with **$2(10+2-4)=16$ invariants**. The polynomial directions account for 12 of these. The other four are the cross couplings. The [finite family](flatness.md) tests attainment and local completeness. The discrepancy with the historical count of 20 remains an open challenge.
