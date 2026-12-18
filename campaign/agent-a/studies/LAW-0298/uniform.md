# A uniform strong-coupling bound through the first possible four-field term

**Analytical result, zero background.** This is a separate asymptotic argument with unspecified constants. Use the hopping and boundary cell of [the forecast](forecast.md), unit hopping, an even periodic spatial torus and N ≥ 1 layers. At any of the seven nonzero corners let a annihilate a normalized projected zero mode on A. Its layer profile is proportional to $1,t,\ldots,t^{N-1}$, with $t=2,4,6$. Take a ground state Ω of the **full** finite-volume Hamiltonian, of energy E. Define the positive addition-plus-removal measure by

$$
\mu_a(I)=\|1_I(H-E)a\Omega\|^2+\|1_I(H-E)a^\dagger\Omega\|^2.
$$

It has total mass 1 by canonical anticommutation. For either cell below there are finite constants $g_*,C_1,C_2$, independent of volume, N, the corner, spin, flavor and ground state, such that for $g\ge g_*$ and $\delta>0$,

$$
\boxed{\quad\sqrt{\mu_a((\delta,\infty))}\ \le\ C_1/g+C_2/(g^3\delta).\quad}
$$

Thus any fixed fraction below one is captured within $M/g^3$ for sufficiently large M and then sufficiently large g. This excludes a lower bound independent of g on the energy of **all** unwanted single-particle spectral weight. A gap shrinking with g or a continuum of many-body states can satisfy the bound. No isolated particle pole, exact gaplessness at fixed g, or spontaneous symmetry assumption enters. Charged insertion spectra need the global-symmetry Hilbert space used here. A dynamical gauge theory with a Gauss constraint needs its own physical operators.

## 1. Inputs and uniform local expansion

Write $H=gD_c+K$ where K is the number-preserving slab hopping and $D_c=\sum_x d_x$ acts on the $B_N$ cells. Let $P_x=|G\rangle\langle G|$, $Q_x=1-P_x$, and $d_x=Q_x+|G_-\rangle\langle G_-|$, where $G_-=(|0\rangle-|F\rangle)/\sqrt2$. Either take $G=(|0\rangle+|F\rangle)/\sqrt2$ or the repaired $G=(|0\rangle+|F\rangle+|q_4\rangle+|\bar q_4\rangle)/2$ with the real scalar quartet and its particle-hole complement. Flattening the energy of $G_-$ to 1 also works. Each odd state costs one unit. In G the normal density is $I/2$, and the anomalous density vanishes. For the repair this follows from spin and Spin(10) invariance, particle-hole symmetry and charge modulo four. Let $P=\prod_x P_x$. The proof only uses finite-volume unitaries and local bounds.

Set $\lambda=1/g$. For a local operator L let $L_m$ be its part obeying $[D_c,L_m]=mL_m$, obtained by grouping matrix elements in the local spectral projections of $D_c$ on its support. Put $\mathcal I L=\sum_{m\ne0} L_m/m$. For Hermitian L this is anti-Hermitian. It preserves support and all symmetries of L that preserve $D_c$, including the antiunitary symmetry, since the denominators are real. Apply these maps term by term.

Choose $S_1=\mathcal I K$. In increasing order j=2,3, take $S_j=\mathcal I$ applied to the coefficient of $\lambda^j$ in

$$
e^{\operatorname{ad}(\sum_{i<j}\lambda^i S_i)}(D_c+\lambda K),
\qquad \operatorname{ad}(S)L=[S,L].
$$

The new commutator $[S_j,D_c]$ cancels the part changing the cap energy. With $U=\exp(\sum_{j=1}^3\lambda^j S_j)$ one has

$$
H'=UHU^\dagger=gD_c+K_0+\lambda W_0+\lambda^2 Y_0+R,
$$

where the three subscripted sums are local terms commuting individually with $D_c$. In particular $W_0=([S_1,K-K_0])_0/2$. Only $K_0$ has contributions arbitrarily far from the cap. The generators have fixed range and bounded strength since only three steps were used, with cap energy differences bounded away from zero when nonzero. There is no assumption about gaps between the many-body spectral bands of H.

**Remainder estimate.** Use the actual spatial cells and internal layers as sites in counting support. Group a fixed set of modes per site. For a seed supported on at most b sites and a generator of maximum term size s with sum of term norms incident to each site at most J, the sum of norms of order-n nested commutators is bounded by

$$
\|\mathrm{seed}\|(2J)^n\prod_{j=0}^{n-1}(b+js).
$$

Indeed each next even term must touch the previous union of supports. Here $J\le C|\lambda|$ for $|\lambda|\le1$. The exponential divides by $n!$, giving a summable geometric majorant times a fixed polynomial for small enough $|\lambda|$. The same bound applies to the absolute coefficient series using the sum of the three generator norms weighted by $|\lambda|^j$. All terms of positive commutator order start from a bounded-depth neighborhood of the cap because the generators are supported there. Per spatial translation there are only boundedly many such seeds independent of N. At order n the spatial radius is at most $C(1+n)$, so any fixed polynomial overlap factors remain summable, even on a torus. After removing powers through degree three in the scaled Hamiltonian and multiplying by g, the remaining sum R per spatial translation is $O(g^{-3})$, also with any fixed polynomial weight in support radius. This argument avoids bounding R by a small total operator norm in a large volume.

## 2. Vacuum block through third order in hopping

By vacuum block we mean the cap expectation extended by the identity on the cap. At leading order it deletes $B_N$, leaving the rectangular slab. The next term is

$$
P W_0 P=-P K(1-P)D_c^{-1}(1-P)K P
$$

with the inverse restricted to excited sectors. It is scalar on all surviving modes. To check this, one cross-hop from $B_N$ to A or back excites one cap. The only returning cross-hop uses the same cap. At that site write the entire cross coupling $S=b^\dagger\eta+\eta^\dagger b$, where b is the 32-component cap field and η is a linear combination of A fields. The odd intermediate energy is 1. Contraction gives $\langle S^2\rangle_G=\sum_j\{\eta_j,\eta_j^\dagger\}/2$, a scalar, since both pair contractions vanish and both normal contractions equal $I/2$. A hopping between two caps excites two sites and contributes only a scalar on returning. Terms acting solely on survivors cannot excite the cap.

At third order $P Y_0 P$ is a scalar plus a quadratic operator on the survivors. To see the degree bound, classify every hopping factor as survivor-only, cross, or cap-only. Cap spectral decomposition does not add survivor fields. Each cross factor adds at most one such field. All terms are nested commutators with possible spectral decompositions. A survivor-only hopping commutes with the cap projections and its adjoint action is a derivation replacing one field by a linear combination of fields, without raising degree. A nontrivial generator must involve a cap. Thus at most three surviving fields can occur at third order, and the cap vacuum is even. The exact number rotation by $i$ forbids the anomalous quadratic terms. Four-field interactions first become possible at fourth order in hopping, of size $g^{-3}$. This bound requires no nonzero coefficient at that order. Section 5 calculates one such coefficient separately.

## 3. Why the third-order quadratic cannot lift the corner

Translations keep momenta separate in the vacuum block. Let $J=i\sigma_y$ on spin, real, and let S act as $+1$ on A and $-1$ on B. Use time reversal $c_x\mapsto J c_x$ with complex conjugation, and unitary particle-hole inversion $c_x\mapsto S J(c_{-x}^\dagger)^T$ in column notation. The first reverses momentum and the second leaves momentum fixed. The bare $\sigma\cdot\sin k$ and real off-diagonal Wilson matrix obey these symmetries. With the particle-hole phase chosen to exchange empty and filled states locally, $G_-$ changes sign while its projector is invariant. The sign of the full-state exchange is consistent since $(-1)^{32\cdot31/2}=1$ and $\det(-J)^{16}=1$. On even states particle-hole squares to one in this convention. The repaired real scalar quartet and its complement are exchanged. Both G projectors are invariant under time reversal and particle-hole inversion. These checks are necessary for the improved exponent.

Let M be the Hermitian one-body matrix in the vacuum block of $K_0+\lambda W_0+\lambda^2Y_0$ at a corner. The symmetries give

$$
M=J^\dagger M^*J,\qquad M=-S J^T M^T J S.
$$

The minus sign comes from reordering the two fermion fields. Since J is real, $M=-SMS$. Its off-diagonal block maps $32(N-1)$ B modes to $32N$ A modes. At $\lambda=0$ the nonzero singular values are at least $t-1\ge1$ by the reverse triangle inequality applied to the two embeddings with coefficients t and −1. The perturbation is $O(\lambda^2)$ in one-body norm by bounded range and bounded row sums. For an original unit A zero vector v, $\|Mv\|=O(\lambda^2)$. The singular gap remains at least $1/2$ for large g, so normalizing the kernel projection of v gives $v'$ on A with $\|v'-v\|=O(\lambda^2)$. If N=1 the block is empty and v is unchanged. Thus the corrected annihilator $a'$ commutes exactly with this truncated vacuum block. The argument only adjusts the mode in an estimate. The reported measure is for the original a.

## 4. Ground-state defects and spectral weight

In $\Omega'=U\Omega$ set $q_x=\langle Q_x\rangle$ and let $\bar q$ be the average over spatial sites. As a variational competitor replace all caps by G while retaining the same reduced state on the surviving modes. This is a valid state on the full Fock space, with the even cap factor ensuring the graded tensor product poses no sign ambiguity. The energy comparison uses the unrestricted ground energy.

For a local term B write $B^v$ for its cap expectation extended by identity and $Q_{\rm loc}=1-\prod_{x\in\operatorname{supp} B} P_x$ on the touched caps. If $[B,D_c]=0$, then $B-B^v=Q_{\rm loc}(B-B^v)Q_{\rm loc}$. Its expectation is bounded in modulus by $2\|B\|\sum_{x\in\operatorname{supp} B} q_x$. For a general term the vacuum-to-vacuum block still vanishes after subtraction, giving the bound $4\|B\|\sqrt{\sum q_x}$ by Cauchy–Schwarz. Apply the first estimate to the three retained sums and the second to R. Translation averaging of the support sums and concavity of the square root give

$$
(g-C)\bar q\le C' g^{-3}\sqrt{\bar q},
\qquad \sqrt{\bar q}=O(g^{-4}).
$$

This is a dressed defect density. The bare density need not be so small.

Use the two-sided norm $\|B\|_{\Omega'}^2=\langle B^\dagger B+B B^\dagger\rangle_{\Omega'}$. For a normalized Fourier sum of translates of a local odd operator, disjoint translates have zero anticommutator. If each translate overlaps at most L others including itself, Cauchy–Schwarz bounds the squared norm by L times the spatial average of the individual squared norms. This applies without translation invariance of the ground state. For range r one may use $L\le C(1+r)^3$. Sums of different local shapes are combined by the triangle inequality.

In $[H',a']$ subtract the vacuum block of each retained term, whose summed commutator vanishes by the preceding kernel argument. The differences commute with cap energy and are supported on defects on both sides. Their commutators with a surviving field retain those two local defect projectors. Thus the retained sums contribute $O(\sqrt{\bar q})$ to the two-sided norm. The contribution of $[R,a']$ is $O(g^{-3})$ by the same Fourier estimate and the radius-weighted expansion bound. Only boundedly many internal layers participate in all these commutators, and each layer coefficient of the normalized vector is bounded by one. Finally $\|UaU^\dagger-a'\|_{\Omega'}=O(1/g)$ by the expansion starting at one commutator for the dressing, and the canonical anticommutator for the change of vector.

The positive spectral second moment of $a'$ in the transformed ground state is $\|[H',a']\|_{\Omega'}^2$. Restrict to energies above δ, divide the norm by δ, and add the dressing error in the direct sum of addition and removal spaces. This proves the displayed bound. Keeping only the first two generators and the scalar second-order vacuum correction gives the weaker $C_1/g+C_2/(g^2\delta)$ without the third-order symmetry argument. No thermodynamic, continuum or magnetic extrapolation was used.

## 5. First interaction that changes the number of surviving fermions

**Exploratory analytical result.** Extend the same local unitary construction by one order. Adding $S_4$ only removes the off-diagonal part of this order. We can extract the part changing the total number of **surviving** fermions by four without expanding all fourth-order terms. Adopt the ordered conventions $|F\rangle=b_1^\dagger\cdots b_{32}^\dagger|0\rangle$ and $|q_4\rangle=\sum_{i<j<k<l}q_{ijkl}b_i^\dagger b_j^\dagger b_k^\dagger b_l^\dagger|0\rangle$ with real coefficients of squared norm one.

Put $\eta_x=3A_{N,x}-\frac12\sum_{j=1}^3(A_{N,x+e_j}+A_{N,x-e_j})$. The terms annihilating four survivors must use $V=\sum_x b_x^\dagger\eta_x$ four times. Every other hopping conserves survivor number or increases it. The cap projections in the expansion commute with survivor number. Each local cap ground projector preserves number modulo four, so the four transfers must occur on one cap. Its three intermediate local number classes modulo four are 1, 2 and 3. Their energies under $d_x$ are all exactly 1. The projector onto $G_-$ affects none of them.

Here is one way to verify the signed coefficient and the absence of contributions from normalization terms. Retain only the component with maximal survivor annihilation at each hopping order, formally replacing K by V in the polynomial expansion. This is coefficient extraction, without interpreting V as a Hermitian Hamiltonian. For $U$ as in the uniform argument through degree four let $F'=U^\dagger P$ with the same substitution made *after* expanding both factors. In this sector the vacuum effective Hamiltonian for $D_c+\lambda K$ has zero terms through degree three by cap charge. The intertwining identity $(D_c+\lambda V)F'=F'H_{\rm eff}$ therefore implies for $1\le j\le3$

$$
P F'_j=0,\qquad F'_j=-D_c^{-1}(1-P)V F'_{j-1},\qquad F'_0=P .
$$

The vanishing follows because the local spectral projections preserve cap charge and the j insertions change total cap charge by j modulo four. At degree four, projection from the left gives $(H_{\rm eff})_4=P V F'_3$. The three negative resolvents yield a minus sign. Reordering the four local transfers introduces $(-1)^6=+1$.

Particle-hole inversion complements a real spin-singlet four-form by the oriented Hodge dual in these conventions. The four factors of $-J$ act trivially on the spin scalar, and reversing the four annihilators contributes $(-1)^6=1$. Thus, for $i<j<k<l$, the vacuum-to-quartet and complement-to-full matrix elements both contribute $q_{ijkl}/4$ to $\langle G|b_i^\dagger b_j^\dagger b_k^\dagger b_l^\dagger|G\rangle$. Summing the $4!$ equal ordered contributions and restoring the overall factor g gives the following term in the effective survivor Hamiltonian for the repaired cell,

$$
-\frac{12}{g^3}\sum_{x,i<j<k<l}q_{ijkl}\,
\eta_{x,i}\eta_{x,j}\eta_{x,k}\eta_{x,l}
+\text{Hermitian conjugate}.
$$

For the original empty-plus-full cell this coefficient vanishes identically by the larger number symmetry. At the repaired cell it is a local interaction, with each external leg carrying $t(k)$ before projecting the layer profile. The exact zero-momentum target leg has no such coupling. Every nonzero corner has a nonzero form factor. The coefficient is not a gap estimate. Number-conserving interactions at the same order are left unrestricted, and the fate of the many-body spectrum at fixed g remains open.

[The exact quartet calculation](quartet.py) gives $q_I=Q_I/\sqrt{480}$. For its 240 nonzero integer entries, $\sum_I |Q_I|=320$ and $\sum_I Q_I^2=480$. Since $\sum_I (|Q_I|-1)(|Q_I|-2)=0$ over those entries, 160 have magnitude one and 80 have magnitude two. The largest absolute coefficient before the η form factors is therefore $24/(\sqrt{480}g^3)$ at this order.

The local fourth-order coefficient is for this specific choice of unitary elimination. For fixed finite g the rest of the fourth-order vacuum block can shift and mix many-body states. Its number-conserving terms cannot cancel this coefficient as an operator between sectors differing by four, but may change a transition between actual eigenstates. The two virtual paths in the cap matrix element add coherently for the specified relative phase. Different cell phases, momentum and spin projections, and higher-order amplitudes can change the measured response. Extending the same local expansion through degree four controls the remainder in the Hamiltonian per spatial translation at order $g^{-4}$ for large g. It gives no uniform lower bound on a transition probability at finite g.
