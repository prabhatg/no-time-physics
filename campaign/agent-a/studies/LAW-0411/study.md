# How many independent heavy masses does the charged fit require?

## History and premise

Checked [0406](../LAW-0406/README.md) on charge, [0407](../LAW-0407/README.md) on the index and reflection, [0408](../LAW-0408/README.md) on gauge matching and proton decay, [0409](../LAW-0409/README.md) on the two-mass test, [0410](../LAW-0410/study.md) including the corrected family law and [B's challenge](https://github.com/prabhatg/no-time-physics/pull/872). The [freeze](freeze.md) followed the review and the prior charged fit. No new charged optimization or neutrino fit was used.

The [singular seesaw](https://arxiv.org/abs/hep-ph/0106121) and [rank-one pseudo-Dirac examples](https://arxiv.org/abs/hep-ph/0404015) are prior art. A common 126 tensor in both Majorana blocks and [type-II dominance](https://arxiv.org/abs/1005.0834) are established alternatives. [Two spinor insertions](https://arxiv.org/abs/2410.19408), [extra singlets in SO(10)](https://arxiv.org/abs/1112.1826) and [linear seesaw terms](https://arxiv.org/abs/hep-ph/0309152) also precede this test. A search for a rank-deficient 126 did not establish priority for any general seesaw statement. Our contribution here is the quantitative obstruction from the charged table and the number of large independent masses it requires in this family. The mathematical ingredients are variational singular-value bounds.

The proposed common source is one normalized symmetric tensor $J=yy^T/(y^\dagger y)$ in the invariant $16_i16_j\overline{126}_H J_{ij}$. A heavy bidoublet projection supplies $T=(y^\dagger y)J$ in the conjugate charged channel. The neutral right triplet supplies $R=vJ$. The projection and its absence in the other charged channel are new assumptions relative to the failed 0410 lock. [The physical audit](phys411.md) identifies a quartic that can mediate mixing, the central sign and an adjoint-insertion loophole. We grant the low-energy projection even without a demonstration of a stable scalar vacuum.

In a canonical two-component basis take the mass term $-\frac12\Psi^T i\sigma_2\mathcal M\Psi+\mathrm{h.c.}$ for $\Psi=(\nu,N^c)$, with symmetric blocks $(L,D;D^T,R)$. This is a tree-level matching experiment. Charge and energy are conserved in the broken vacuum including any source and detector recoil. The triplet VEV supplies two units of broken lepton charge. We infer neither a rate nor a preparation model from a mass eigenvalue. Canonical kinetic terms, Lorentz symmetry, local dynamics, $c=\hbar=1$, the Higgs scale and the energy calibration are supplied.

## 1. A weak direction survives the projection, but loses its light component

Let $d_i,r_i$ be the singular values of D and R in decreasing order. For rank at most one take a unit vector u in the two leading right directions of D intersected with the kernel of R. The dimensions sum to at least four in three dimensions. Then $d=\|Du\|\ge d_2$. For P projecting onto that kernel this proves $\sigma_1(DP)\ge d_2$. In [Lean](Work.lean) the plane is supplied by two independent vectors with that lower expansion. A hyperplane is specified by a linear functional f. Take $f(v)u-f(u)v$ or u when $f(u)=0$. The zero-rank case needs no restriction.

Take a unitary Takagi matrix with light columns $U_\ell=(A;S)$ obeying $\mathcal M U_\ell=\bar U_\ell m$, $0\le m_i\le\epsilon$. Set $a=Du/d$. Multiplying by the sterile test vector gives

$$d A^T a=m S^\dagger u,\qquad \|A^T a\|^2\le(\epsilon/d_2)^2.$$

This is the weak weight of the conjugate active combination, summed over **all** columns in the window. The bound does not involve L. Three orthonormal columns with $\|S\|\le .10$ instead need at least .99 in every direction. Even an arbitrarily large type-II term cannot satisfy both statements.

**Correction to the proposed corollary.** A nonzero Dirac block on the kernel does not guarantee a Dirac mass eigenstate. A left partner can mix back into the heavy direction. Take $D=\mathrm{diag}(3,2,1)$ and R with every entry equal to t. The [independent proof](rank411.md) shows six distinct Takagi values for all positive t, even at arbitrarily large t. The [exact witnesses](rank411.log) also include three light columns carrying only two active directions. B's mass inequality survives. At L=0 removing rank one from the doubled Dirac spectrum can remove at most one large singular direction. The physical obstruction needs the active test or a bound on the third-lightest mass.

## 2. Charged records bound all three Dirac singular values

Use $P=H/\sqrt{1+x^2}$ real diagonal, $K=(A_{\rm skew}+T)/\sqrt{1+x^2}$ and $x=M_U/(2.435\,10^{18}\,\mathrm{GeV})$. To avoid confusing down Yukawa and Dirac mass, write the former as B here.

$$U=P+xK,\quad B=xP+K,\quad E=xP-3K,\quad N=P-3xK,\quad D=174.1\,N\ \mathrm{GeV}.$$

In [the audit](phys411.md) the corresponding down matrix is called D. Using $N-U=x(E-B)$, singular-value perturbation gives $d_1>96$, $d_2>.229$ and $\|D\|<117$ GeV on the entire frozen rectangle. These weaken the computed endpoints deliberately. [Inputs](data.py) are the 0410 transcription of [Table 2](https://arxiv.org/abs/2510.01312), interpolated linearly in log scale. Five marginal errors on each coordinate form a simultaneous stress box, with no probability or independence claim.

The smallest direction needs more than this norm argument. Eliminate both tensors to obtain $N=c_0 U-qB$ and $E=qU-pB$, with $q=4x/(1-x^2)$, $c_0=1+xq$, $p=3+xq$. If N nearly kills a unit vector z, its right top and charm components must be tiny, so its right up component exceeds .999 in modulus. Trying to cancel this row with the bottom component then forces excessive tau Yukawa through the last row of E. This uses CKM row bounds and no right-mixing data.

The [full angle derivation](phys411.md) gives 1.741 keV over the entire old table. Tighten only the domain and the trial radius in the same [rational certificate](physbound411.py). Use log intervals [7,9] in 40 pieces and [9,9.15] in two .075 pieces, covering $1.3\,10^9$ because $13^{20}<10^{23}$. Cover q in steps .0002 through .089. On each cell use outward square roots. With trial residual .20 in units of $10^{-6}$ the maximum possible cancellation divided by the required up contribution is at most $137699723/138750000<1$. Hence

$$\boxed{d_3>34.82\ \mathrm{keV}}.$$

This covers arbitrary orientations and any K satisfying the charged matching identities. The charged intervals, including angular ceilings, are checked separately in [gates.py](gates.py). Machine decimals used for the table powers of ten are converted to their nominal decimal powers. No probability on the two unresolved charged directions is needed.

## 3. How large a rank completion is necessary?

For L=0 take the direct sum of the first i active input singular directions of $D^T$ and the first j sterile directions of D intersected with the trailing $4-k$ directions of R. It has dimension at least four for the triples below. For an input $(a,s)$ and output $(b,t)$ on that subspace,

$$d_j\|s\|\le\|b\|,\qquad d_i\|a\|\le\|t\|+r_k\|s\|.$$

Substitution bounds the inverse expansion by the norm of an inverse triangular matrix. Thus $\sigma_4(\mathcal M)$, the third-lightest of six, is bounded below by its least triangular singular value. Evaluating the squared characteristic polynomial at $\epsilon^2$ gives a necessary condition for three masses at or below $\epsilon<\min(d_i,d_j)$,

$$r_k\ge\frac{\sqrt{(d_i^2-\epsilon^2)(d_j^2-\epsilon^2)}}{\epsilon},\quad
(i,j,k)=(1,3,1),(2,2,1),(2,3,2),(3,3,3).$$

The [independent argument and saturating examples](rank411.md) need no inversion of R. For nonzero L the same test with $\epsilon+\|L\|$ follows by Lipschitz continuity. This is stronger in scope than the perturbative type-I control $m_{\rm high}m_{\rm mid} r_3r_2\le F^2(d_1d_2)^2$ for $m=-FDR^{-1}D^T$. The latter follows by the exterior square, submultiplicativity and the SVD product formula. Lean verifies the general multiplicative norm inequality and scalar conversion. Its exterior interpretation is analytic.

Use 64.2 meV for each mass, a relaxation of the sum cut. The [exact scalar exclusions](gates.log) require simultaneously $r_1>8.16\,10^8$, $r_2>124000$, $r_3>18$ GeV. **Even rank two fails** at tree matching. Doubling the allowable matching masses leaves $r_2>62000$ GeV. Allowing each 1 eV still requires over 7970 GeV. This is a sensitivity analysis, not an evolution of full flavor matrices across thresholds.

## 4. Frozen escapes

**Separate field.** In the H frame $D=P_m+\delta$ with $P_m=174.1P$, $\|\delta\|\le174.1(3/4)x(\tau+b)<.06$ GeV. The largest diagonal entry of $P_m$ exceeds 95.94 GeV. On that row the diagonal entry of $DD^T$ has modulus at least $95^2-.06^2$ GeV² by the reverse triangle inequality. With $R=vI$, the two light equations give $DD^TA=D\bar S m-v\bar A m$. Hence $.99(95^2-.06^2)\le(117+2.6\,10^9)\epsilon$ in GeV units, impossible even at 1 eV. Specifying identity in this frame matters. Equal singular values under arbitrary complex congruence do not imply the same row bound.

**Spinor.** A VEV w in the right doublet and v in the triplet give $w=v/2$, $w^2=2(M_I/g_R)^2/9$. The dimension-five operator contributes $w^2 C/\Lambda$. Since the original term has rank one, $r_2\le w^2/\Lambda$ for every symmetric contraction with norm at most one. The rectangle gives .617 and 115.56 GeV rounded up at the reduced Planck and U cutoffs. Even giving the doublet the entire vector mass multiplies these ceilings by nine and still fails at 1 eV. Under the locked ratio, a unit operator would require a cutoff below $1.22\,10^{13}$ GeV, a new hierarchy. The contracted gauge domain in [tests.md](tests.md) strengthens this further.

**Triplet.** Same Yukawa gives rank at most one on both sides. Section 1 allows an independent left matrix of any rank, so changing the induced VEV does nothing to the weak obstruction.

**Singlets.** No tensor Higgs insertion permits $16_F S$ mixing under the central sign. Grant the broken-phase matrix anyway, with $F=M_I I$ and $\mu=M_I^2 J/M_{\rm Pl}$ for the supplied reduced scale. For

$$\mathcal M_9=\begin{pmatrix}0&D&0\\ D^T&R&F\\0&F^T&\mu\end{pmatrix}$$

every vector $(a,0,-F^{-1}D^Ta)$ with $\mu F^{-1}D^Ta=0$ is null. There are at least two. No ordering has both observed splittings. Even releasing the rank of the singlet spurion while keeping its norm fails. Set $s=-(I-R\mu/M_I^2)^{-1}D^Ta/M_I$ and $n=-\mu s/M_I$. On the resulting three-dimensional graph $(a,n,s)$ only the first output $Dn$ remains. Thus the three smallest singular values are bounded above by $\|D\|^2/(M_{\rm Pl}-\|R\|)<5.63\,10^{-6}$ eV. There are no intermediate extra modes to relabel. The heavy six-dimensional compression at zero μ has least singular value at least $M_I/(1+\|R\|/M_I)\ge M_I/3$ by its block inverse. Adding μ costs at most .70 GeV, and compression cannot increase the sixth singular value. This check allows a general small symmetric μ for robustness, without scoring another model.

**A limit to the conclusion.** The physical reviewer constructed an independent 45-adjoint insertion that can give right masses without the charged correction. A second 126 is even inside the index ceiling. Such alternatives must supply a family law, test its size against all three bounds, and predict something beyond the charged data. The register stays closed for the frozen mechanisms.
