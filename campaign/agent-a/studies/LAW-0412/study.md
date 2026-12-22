# One source, two vertices and a determinant test

## Before the calculation

I checked the live evidence index, the [prior screen](../LAW-0410/prior.md), the 0406 charge argument, 0407 index, 0408 gauge and vacuum tests, 0409 paired rule, 0410 matching and 0411 proof, freeze and register. [Earlier history](../LAW-0409/history.tsv) covers the first 408 identifiers. This is a targeted review, not a fresh replay of 411 archives. The 0401–0402 gravity-dressed running concerned different boundary conditions. 0410 already identified [radiative rank generation](https://arxiv.org/abs/2409.04246) as prior work. 0411 did not evolve the triplet flavor directions.

[Agent B's #875](https://github.com/prabhatg/no-time-physics/pull/875) appeared after our [freeze](freeze.md). It confirms the 0411 scaling and the correction on exact Dirac pairs. Two details matter for reuse. Its .337 and 30.7 GeV estimates insert the old full triplet scale. The separate spinor in the locked test shared the vector mass and changed the gauge running, giving .00847 and .805 GeV at its own central point. Also, the 0409 charged alignment does not eliminate mixing for a general symmetric unitary heavy orientation. See the [0410 counterexample](../LAW-0410/prior.md). Neither detail reopens an earlier fit.

The proposal is to let the very interactions responsible for charged flavor create the missing Majorana directions. Supply a rank-one triplet Yukawa f at the upper boundary. No second adjustable Majorana matrix, new particle or chosen heavy spectrum. Above the right threshold, keep the unbroken $SU(3)_c\times SU(2)_L\times SU(2)_R\times U(1)_{B-L}$ theory with one complex bidoublet and a right triplet. A lepton pair couples across chiralities through the bidoublet and its conjugate. The right pair couples through the triplet. In two-component notation these are the two $L L^c\Phi$ contractions and $\tfrac12 L^c f L^c\Delta_R$, with conjugations determined by the charges. No left triplet. At breaking $R=(M_I/g_R) f$. A bare mass R above this threshold would violate the gauge symmetry.

Use the supplied 0410 tensors H diagonal, A skew and $T=yy^T$. With $Q=\sqrt{1+x^2}$ the four effective Yukawas are

$$U=(H+x(A+T))/Q,\quad B=(xH+A+T)/Q,\quad E=(xH-3(A+T))/Q,\quad N=(H-3x(A+T))/Q.$$

The lepton vertices before the doublet rotation are $Y_1=H$, $Y_2=-3(A+T)$. Their orientation relative to $J=yy^T/(y^\dagger y)$ is what matters. The examples hold the charged matrices fixed to isolate the neutral effect. In a fully unified calculation the same running can distort T. The all-fit argument grants an arbitrary replacement of A+T that preserves these four identities and the mass intervals. Changing the Clebsches or generating separate left or Dirac operators requires recalculation.

## Which loop changes rank?

With $t=\log(M_U/\mu)$, represent the rank-preserving terms by $C^Tf+fC$. Congruence with an invertible matrix transports a rank-one outer product into another. A truncated congruence can fake a tiny second mass through numerical or perturbative error. Instead use an orthonormal basis V of the actual kernel and project with **transpose** on the left.

At one loop the vertex term with two bidoublets would need a left-left middle vertex. The wave-function and remaining terms vanish between the two empty directions. At two loops the crossed contraction survives. From [Luo, Wang and Xiao, Eqs. 33–36](https://arxiv.org/pdf/hep-ph/0211440#page=4), on the rank-one locus,

$$V^T\dot f V=-\alpha V^T{\cal B}(f)V,\qquad
{\cal B}(X)=\sum_{a,b=1}^2P_{ab}^T X P_{ba},\quad
P_{ab}=Y_a^\dagger Y_b,\qquad \alpha=\frac4{(16\pi^2)^2}.$$

The minus sign is for decreasing energy. The two real phases in a complex field kill the uncrossed term. The weak components double the explicit factor two. [Physical derivation](physical412.md) and [exact 12-Weyl-component tests](bridge412.log) include the vanishing quartic contraction and projected ranks 0, 1 and 2. The formula agrees with the corresponding mass term of [Ibarra, Strobl and Toma](https://arxiv.org/abs/2006.13584) for one doublet and [Bonilla et al.](https://doi.org/10.1103/PhysRevD.103.035010) for multiple doublets. Those calculations have singlet right fermions. Their complete beta functions cannot be transplanted above the breaking scale.

A single fixed vertex contributes one projected outer product. With two, the mixed products supply independent columns. For example a sum $uv^T+vu^T$ on the empty plane has determinant $-(u_1v_2-u_2v_1)^2$. No generic exact null remains. Cyclic and aligned controls with identical vertex singular values attain two and zero new directions respectively. [A second control](math412.md) gives identical end vertices but distinct interior rotations. Even one rotating vertex can fill both directions. This is why checking the fixed examples alone would not decide the question.

## Direct examples at the inherited calibration

Replayed both 13-input interpolations, [including their local Jacobians](ind410.log). For $M_I=5.139743562636227\,10^8$ GeV, $M_U=2.679619152712922\,10^{16}$ GeV and $g_R=.57$ we have $v=9.017094\,10^8$ GeV and $s=\alpha\log(M_U/M_I)=.00285031023$.

|Charged row|Projected second, H only|Projected third, H only|Projected second, both|Projected third, both|
|---|---:|---:|---:|---:|
|4|10.344 TeV|0|10.335 TeV|.559 MeV|
|8|9.760 TeV|0|9.752 TeV|.612 MeV|

These are the two singular values of $svV^T{\cal B}(J)V$. For comparison, [run.py](run.py) uses the finite linear matrix and the exponential of the nine-dimensional crossed map alone, each normalized to leading mass v. The latter gives (10.340 TeV, .559 MeV) and (9.757 TeV, .612 MeV). For row 4 the three smallest full masses are approximately .000213 eV, 34.74 MeV and 104.91 MeV. For row 8 they are .000148 eV, 34.67 MeV and 109.00 MeV. These are diagnostic tree spectra. The tiny third value in the **one**-vertex exponential is of higher order and cannot establish a physical mass. Finite thresholds and higher-loop terms are not a Taylor remainder of this exponential. The [log](run.log) compares 72 and 100 working digits, a power series, doublet rotation invariance and the determinant. The input precision remains that of the stored rows.

## Entire charged domain

Use the [0411 charged-angle proof](phys411.md) with the restricted [rational replay](physbound411.log) and [input checks](inputs.log). Essentially, a near-null vector of N would need a bottom component large enough to cancel the up row. The observed tau ceiling in E bounds that overlap. The last angular box gives a ratio at most .992431 of what is needed. Denote descending singular values of $D=174.1 N$ GeV by d and of R by r. Then $96<d_1<117$, $d_2>.229$, $d_3>34.82\,10^{-6}$ GeV. In particular $|\det D|^2>5.85964\,10^{-7}$ GeV⁶. These are conservative bounds on all fits, independent of the measure on their unresolved coordinates.

For the six-by-six matrix with block rows $(0,D)$ and $(D^T,R)$, write its descending singular values as m. Swapping block rows gives the determinant up to sign. The three largest singular values are at most $r_i+d_1$ by perturbation. For the light sum $\Sigma=m_4+m_5+m_6$ this proves

$$|\det D|^2=\prod_{i=1}^6 m_i\ \le\
(M+117)\left(M\rho/2+117\right)^2(\Sigma/3)^3,\qquad
r_1\le M,\quad \rho=(r_2+r_3)/r_1.$$

This includes all orientations, singular R and any weak composition. Losing a weak direction can only cause another failure. At unit normalization even an **arbitrary** heavy orientation and arbitrary smaller singular values cannot give a sum below .304 or .270 eV at the two central charged examples. Even at 3.545 times that normalization these bounds are .0858 and .0763 eV. This check uses the pointwise Dirac singular values, not the looser all-fit floors.

**Changing vertices.** Test the specified extension $\dot R=C^TR+RC-\alpha{\cal B}(R)$, up to a scalar normalization. Write $S=\sum\|Y_a\|^2$, $z=\int\alpha S^2 dt$ and $F=\exp(2\int(\mu_+-\mu_-)dt)$ using the extreme eigenvalues of the Hermitian part of C. In the instantaneous Takagi basis project both legs onto the two trailing directions. The leading rank-one source contributes at most $S^2r_1/2$ in nuclear norm. The two-column Gram matrix gives the factor one half. The best rank-one approximation bounds the increase of the trailing sum without differentiating singular vectors. Thus

$$\rho'\le[2(\mu_+-\mu_-)+2\alpha S^2]\rho+\alpha S^2/2,
\qquad \rho\le F(e^{2z}-1)/4.$$

See [the proof with a sharp control](math412.md) and [independent bootstrap](rotate412.md). The freeze bounds $S\le1,F\le3$. The latter is a condition on anisotropy, not the common scalar renormalization. As a check, the one-loop non-universal right leg in these canonical conventions is, up to sign, $(\sum P_{aa}+3f^\dagger f/4)/(16\pi^2)$. The bidoublet sum has two weak components and the triplet sum has weights 1 and 1/2, followed by the wave-function factor 1/2. With $S\le1,\|f\|\le1$ along the path this gives $F\le1.642$ for the physical log span. Allowing $\|f\|\le3.545$ gives only $F\le19.19$. A bound of three is a genuine additional assumption in the stress case.

|Domain|Maximum radiative ratio|Minimum ratio required at 64.2 meV|Sum floor|
|---|---:|---:|---:|
|Unit, changing directions|.005403|.11664|.497 eV|
|Maximum normalization and extra two log units|.005888|.01747|.1325 eV|

The [Arb and Z3 checks](gate.log) reverse the inequality. At fixed F and log length a successful trajectory would need the supremum of $\sqrt S$ to reach at least 2.118 in the unit comparison or 1.310 in the largest stress. These are necessary, not sufficient. A new non-radiative threshold would have to change the trailing sum by over $1.06\,10^8$ GeV at the largest leading mass, if that leading mass stays fixed. This gap refers to a change in a sum of singular values, not a Wilson coefficient.

**Fixed vertices.** From the charged identities $\|Y_1\|<.671$ and $\|Y_2\|<.0153$. Keeping only the 11 crossed contribution gives a rank-at-most-two approximant. The [independent proof](math412.md) bounds the remainder and shows $m_4>1.178$ eV for the crossed exponential. For the finite linear matrix, let $Z=s(.671^2+.0153^2)^2$. Its first diagonal in the initial Takagi basis has modulus at least $1-Z$. Complete its first row and column to a rank-one matrix. The trailing error is at most $Z/2+Z^2/(1-Z)$ by the projected estimate. Divide by at least $1-Z$ for the normalized ratio. The remaining 12, 21 and 22 terms bound the third singular value by the rank-two argument. This strengthens the independent linear check to $m_4>1.309$ eV. Projecting first removes the row-completion error. In both comparisons the liberal 1 eV individual screen fails. The larger changing-vertex class remains undecided under that particular relaxation.

**Scope.** The leading projection is calculated from the triplet theory. The rotating equation beyond the projection is a deliberately bounded extension. We have not integrated a full two-loop unified potential or established the bounds on every possible trajectory. An induced left mass, physical threshold not covered by the envelope, distortion of a charged identity, altered post-matching evolution or additional family structure requires a different test. No scale parameter in this argument is a physical clock.
