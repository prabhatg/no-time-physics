# Fermions and the origin of the timelike direction

## Replace the tetrad choice where the action permits it

Use the quadratic κ-symmetric Dp-brane action of [Martucci, Rosseel, Van den Bleeken and Van Proeyen](https://arxiv.org/pdf/hep-th/0504041), especially equations 17, 30 and 40. Here κ symmetry denotes the local fermionic redundancy, unrelated to our inverse tension κ. At fixed regular bosonic background, removing the redundant fermion in the κ gauge leaves a kinetic operator whose principal part can be written as

$$\mathcal D(k)=\Gamma_a Q^{ab} k_b,\qquad Q=(g+\mathcal F)^{-1},\qquad
\{\Gamma_a,\Gamma_b\}=2g_{ab},$$

where the pulled-back gamma matrices use the induced g. Take $\mathcal F=F/\sqrt T$ in our normalization and no background two-form beyond this. Connections, masses and background flux terms without a derivative of the fluctuating spinor are lower order. Equivalent index conventions give the transpose ordering.

By the [noncommutative identity from LAW-0134](../LAW-0134/Metric.lean),

$$Q^\top g Q=Q g Q^\top=\tfrac12(Q+Q^\top)=G^{-1}.$$

The antisymmetric Clifford product contracts to zero against a repeated vector. Thus $\mathcal D(k)^2=(k^\top G^{-1}k)I$ on a nonchiral block. For one four-dimensional complex Dirac block the determinant is $(k^\top G^{-1}k)^2$, with the sign fixed by evaluation at a time covector. For chiral fields compose with the conjugate map. The two-component Weyl determinant gives one power up to convention. In the four-dimensional chirality toy using $Q$ on one block and $Q^\top$ on the other, the determinant still factors although the square need not be a scalar. This is not a determinant of the unreduced gauge-redundant ten-dimensional doublet. The [rational checks](kappa.csv) compare all three conventions.

The open cone for the neutral world-volume fermion thus follows from a supplied microscopic fermion action. This replaces an independent tetrad assignment for that sector. It neither derives the action itself nor applies its proof to matter joining two branes.

## The other endpoint is experimentally relevant

A charged open string can feel two background fields. For a common plane with Neumann boundary directions and dimensionless endpoint fields $b_i=2\pi\alpha' e_i B_i$ with orientation factored out, the relative twist is $|\arctan b_1-\arctan b_2|/\pi$. See [Porrati, equations 30–33](https://arxiv.org/pdf/hep-th/9309114) for signed endpoint couplings and [Denef, Sevrin and Troost](https://arxiv.org/abs/hep-th/0002180) for the magnetic spectrum. A useful test is the orbital spacing divided by its small-field value,

$$\frac{\arctan b_1-\arctan b_2}{b_1-b_2}
\ \longrightarrow\ \frac1{1+b^2}\quad(b_1,b_2\to b).$$

With one endpoint field zero the factor is $1-b^2/3+\cdots$. Minimal motion in the first endpoint's G gives $1-b^2+\cdots$ instead. Spin shifts and other mixed boundary directions change intercepts and degeneracies. This spectral check identifies a finite-bias coupling ambiguity. It is not a computation of the charged front velocity.

In a single canonical D3 normalization $e^2 T(2\pi\alpha')^2=1$. For mass $m=\ell/(2\pi\alpha')$ the ratio $m^4/(e^2T)=[\ell^2/(2\pi\alpha')]^2$ controls the metric-pullback correction relative to the hyper's intrinsic sextic. In a short-string light-matter limit this can be very small. Tower and nonminimal operators cannot generally be omitted at subleading string order. The [two prescriptions](matching.md) therefore bracket a conceptual uncertainty without providing numerical upper and lower bounds. A full two-boundary amplitude or a microscopic symmetry is still required.

## Can dynamics choose a Lorentzian branch?

For a real nondegenerate Euclidean induced g and real antisymmetric f,

$$v^\top Gv=v^\top gv+(fv)^\top g^{-1}(fv)>0\quad(v\ne0).$$

The two signs of the determinant square root cannot change this identity. In general $G=(g+f)^\top g^{-1}(g+f)$ preserves inertia wherever nonsingular. A critical singular surface has no inverse principal metric. There is no regular signature-changing DBI branch. Changing a global sign of the action leaves the characteristics unchanged.

**Constructive alternative and its failure.** Inspired by [Euclidean clock-field models](https://arxiv.org/abs/1301.1361), try an additional Euclidean scalar χ with $X=|\partial\chi|^2/\Lambda^4$ and dimensionless density $P(X)=X-X^2+X^3/3$. Every affine gradient solves the equation $\partial_a(P'\partial_a\chi)=0$. The linearized eigenvalues apart from an overall factor are

$$P'=(1-X)^2\quad\text{(three transverse)},\qquad P'+2XP''=(1-X)(1-5X)\quad\text{(longitudinal)}.$$

At $X=1/4$ they are $9/16$ and $-3/16$, a Lorentzian symbol. At zero all are positive, at $1/5$ the longitudinal coefficient vanishes and at one all vanish. The hyperbolic solution is a saddle of the Euclidean functional. In particular rapid perturbations along the gradient make the quadratic variation negative. A regular local minimum of this unconstrained first-derivative Euclidean theory cannot select it by minimization. The action supplies neither a crossing through the degenerate point nor a dynamical preparation that prefers this branch. Coupling the other fields to its perturbation metric would impose another principle.

**Verdict.** The original brane theory still takes Lorentzian signature as its temporal input. A forward orientation and prepared states are operational choices, and the thermodynamic arrow is unaccounted for. A coordinate label or lapse can be removed from an observer's readout without deriving the underlying hyperbolic evolution. The extension demonstrates existence of a Lorentzian perturbation sector, with physical selection open.
