# From a local field to a measurement across sectors

[Primary design](protocol.md) · [Tree calculation](decay.py) · [Rates](decay.log) · [240 projections](sky.csv) · [Propagation](wave.py) · [Secondary channels](secondary.py) · [Response test](slopes.py)

## What carries energy?

Start from the [0356 mechanical cell](../LAW-0356/source.md). Replace the two angular tangent coordinates by two complex fields of the same electric charge and the aspect variable by a real propagating field X. This is a postulate. A periodic rotor and a charged radial field have different configuration spaces. The coefficients below use the small-angle correspondence. The extension beyond it, including the interaction with an external strain, needs a physical test.

Work in 3+1 dimensions, signature +−−− and supplied units with $\hbar=c=1$. All fields, coordinates and masses are numerical in one arbitrary mass unit, with the same reference field scale used inside exponentials and cosines. Set $\Phi=(A,B)^t$, $D_\mu=\nabla_\mu+i e A^{em}_\mu$, and
$$
 K=\begin{pmatrix}1&-\kappa\\-\kappa&1+\kappa^2\end{pmatrix},\qquad
 {\cal L}={\cal L}_m-F^2/4,\qquad
 {\cal L}_m=\tfrac12(\partial X)^2+(D_\mu\Phi)^\dagger K D^\mu\Phi - V,
$$
$$
 V=2X^2+|A-B|^2+q p(X)\Gamma(\sqrt2|A|)+.1(|A|^2+|B|^2)^2 .
$$
Here $q=e^{-1}/2$ is the probability of two points at unit Poisson mean (Euler's exponential). For separation r of two independent uniform positions in a spatial unit cube,
$$
 p(X)=1-\mathbb E[(1-r\exp(-4X))_+^2],\quad
 p_0=781/840-\pi/30,\quad p'(0)=-29/21,\quad
 \Gamma(a)=\log[(47-2\cos a)/45].
$$
Only these population coefficients are taken from the order. No event has to predict the future of its diamond. A local matter Lagrangian with these coefficients and the metric variation of the whole population are different hypotheses. Adding both contributions to gravity could double count the same physics.

With the physical convention $T_{\mu\nu}=2\,\delta S/(\sqrt{-g}\,\delta g^{\mu\nu})$ the minimally coupled choice gives
$$
 T_{\mu\nu}=\partial_\mu X\partial_\nu X+
 2\operatorname{Re}[(D_\mu\Phi)^\dagger K D_\nu\Phi]
 -g_{\mu\nu}{\cal L}_m-F_{\mu\lambda}F_\nu{}^\lambda+g_{\mu\nu} F^2/4 .
$$
The current is $j^\mu=i e[\Phi^\dagger K D^\mu\Phi-(D^\mu\Phi)^\dagger K\Phi]$. The equations are $\Box X=-V_X$, $K D^2\Phi=-\partial_{\Phi^*}V$ and $\nabla_\mu F^{\mu\nu}=j^\nu$. The divergence of j reduces to the common phase variation of V, hence zero. Taking the divergence of the matter tensor cancels the gradients of V by these equations. The commutator of D gives $F_{\nu\lambda}j^\lambda$, canceled by the Maxwell divergence. External sources would need their own stress. The kinetic form $|a-\kappa b|^2+|b|^2$ is positive and V is nonnegative. Multiplication by the inverse kinetic matrix leaves the same principal wave operator for both species, X and the Maxwell field in Lorenz gauge. Cone universality is imposed. No metric equation is derived.

**Finite speed control.** Use a neutral plane slice $A=a/\sqrt2,B=b/\sqrt2$, real, with zero velocities, $a=.22(1-z^2)_+^6$ and all other fields zero on a periodic interval of length 12. Integrate to t=3 before wraparound with half kicks and $\Delta t=\Delta z/2$. For $\kappa=.25$ and 24, 48, 96 sites per unit the maximum relative energy drift falls from .001668 to .000105. At 96 sites a fraction .923501 of initial energy lies outside $|z|\le2$. Integrating the two outward face fluxes $-\dot y^t K_3 y'$ gives .923438, with $K_3=1\oplus K$. Peak outside the causal front plus .12 falls from $3.73\,10^{-7}$ to $7.32\,10^{-12}$. Peak induced X is .00001548. [Both couplings](wave.log) show refinement. The cube integral uses the small-X polynomial continuation in $\exp(4X)$ with neglected positive-side caps of order $X^5$ in p and $X^4$ in its derivative. This tests propagation in one neutral subsector. It does not build the clamped walls.

## Two spectra can coincide even with perfect measurements

The generalized squared masses $l<u$ are the roots of
$$
 \det(L-zK)=z^2-[(1+\kappa^2)(1+v)-2\kappa+1]z+v,\qquad
 L=\begin{pmatrix}1+v&-1\\-1&1\end{pmatrix},
 \qquad v=2qp_0/45=.006744801 .
$$
The polynomial is positive at zero and negative at one since $(1-\kappa)^2+v\kappa^2>0$. Thus $0<l<1<u$, so a parent X with $M=2$ never makes two heavy particles on shell. The only distinct equal-spectrum solution is $\kappa'=2/(1+v)-\kappa$. The AA component of the inverse pencil has coefficients of $1/(l-z)$ and $1/(u-z)$
$$
 R_l=\frac{1-(1+\kappa^2)l}{u-l},\qquad R_u=\frac{(1+\kappa^2)u-1}{u-l}.
$$
These are $|U_{Ai}|^2$ for $U^t K U=1$ and diagonal $U^t L U$. The numerator cannot cancel a pole since at $z=1/(1+\kappa^2)$ the off-diagonal factor $-1+\kappa z$ cannot vanish. Unlike the eigenvalues, their sum $1+\kappa^2$ resolves the mirror ambiguity. This needs calibrated field access.

At tree order the X vertex in this basis is $G_{ij}=g U_{Ai}U_{Aj}$ with $g=v p'(0)/p_0=-.011289422$. For charge-labelled channels $i^+j^-$,
$$
 p_{ij}=\frac{\sqrt{[M^2-(m_i+m_j)^2][M^2-(m_i-m_j)^2]}}{2M},
 \qquad \Gamma_{ij}=\frac{g^2 R_i R_j p_{ij}}{8\pi M^2}
$$
above threshold and zero otherwise. These are leading weak-coupling widths with no radiation, loop or detector corrections. The primary comparison conditions on two-body production of these fields, with mixed channels counted twice and equal species counted once. It assumes narrow, resolvable heavy poles.

|κ|Light mass|Heavy mass|Mixed fraction|Exploratory $H^+\to L^+L^+L^-$ partial width|
|---:|---:|---:|---:|---:|
|0|.058023|1.415407|.500412|6.93 × 10⁻¹¹|
|.25|.065641|1.251143|.447358|1.33 × 10⁻⁸|
|1|.081849|1.003389|.605822|1.60 × 10⁻⁵|
|−.5|.045511|1.804539|.527015|1.75 × 10⁻⁸|
|1.736600773|.065641|1.251143|.867300|3.43 × 10⁻⁵|

For ten independent ideal tags, 8 or more mixed decays reject .25 against the mirror with exact size .02633 and power .86298. No event has been observed. Relative mixed-to-light detection efficiency 8.074 under the null reproduces the alternative fraction. A general Hermitian coefficient of $X\Phi^\dagger C\Phi$ in place of the rank-one coupling can reproduce the mirror's vertices at .25 without changing the poles. The [explicit symmetric matrix](secondary.log) is constructed by congruence with the inverse eigenvector matrix. The [independent band test](band.md) gives a different constraint on κ for the mechanical cell under additional gain and tail assumptions. If its nominal unit-coupling range transfers, the two endpoints give mixed fractions .5768 and .6342. Transfer to a relativistic field is unverified.

### A gain-independent prediction to try to break

Exploratory after the main calculation. Prepare two nearby populations under a controlled strain ε, then freeze the matter coefficients. Only v responds, through the [conditional gate](tt.md). For a simple pole, differentiating $LU_i=z_i K U_i$ and multiplying by $U_i^t$ gives $\partial_\epsilon z_i=v' R_i$. Therefore
$$
 \partial_\epsilon\log(lu)=D/p_0=\partial_\epsilon\log |J_{\rm loop}|,\qquad
 \boxed{\frac{B_{\rm mix}}{1-B_{\rm mix}}
 =\frac{2p_{LH}}{p_{LL}}\frac{\partial_\epsilon u}{\partial_\epsilon l}} .
$$
The first equality uses the **quenched**, fixed-phase loop with nonzero current. At unit oblique frequency it gives .00040140216 per strain. The second eliminates the common gain, v derivative, X normalization and κ. It requires a common rank-one direction for both perturbations, a nonzero denominator, open mixed channel and no additional decays in the denominator. The [slope calculation](slopes.log) uses displaced squared eigenvalues alone, with step halving in a linearized gate calibration. It gives .66624 and 5.37921 for the derivative ratios of the equal-mass pair. All five inferred fractions agree with the tree evaluation within $2\,10^{-7}$. This checks the identity internally. An external test would measure both mass responses first and withhold the primary decay counts.

**Failure mechanism.** Add $-d(\Box X)(L^*H+H^*L)$ to the interaction potential in the mass basis, with L,H now fields. This gauge singlet vanishes for a constant X and does not change the strain-shifted quadratic spectra at X=0. For an on-shell parent it shifts the mixed vertex by $dM^2$. Taking $d=G_{LH}/M^2$ doubles that amplitude, changing .44736 to .76404 at .25. A field redefinition moving this derivative term into other interactions must also keep those interactions. This is a distinct effective theory. A measured discrepancy could reveal a second response direction or momentum dependence, not a failure of charge conservation.

### The heavy daughter does not last

Expanding to fourth order gives a coefficient $C_4=qp_0(-1/135-2/2025)$ for the extra $|A|^4$. With $T=U^t U$, the contact and X exchanges for two identical positive daughters and one negative give, up to an overall sign,
$$
 4(.1T_{ll}T_{lh}+C_4 U_{Al}^3U_{Ah})
 +g^2U_{Al}^3U_{Ah}\big[(s_{13}-4)^{-1}+(s_{23}-4)^{-1}\big].
$$
Integrate the square over the physical Dalitz domain in $ds_{13}ds_{23}/(512\pi^3 m_h^3)$ including the identical-pair factor. Gauss orders 48 and 96 agree within $10^{-8}$ relative. All five widths are positive. The inverse partial width is a time scale in model units. Other channels and interference corrections are unmeasured. The mixed pair cannot be treated as two eternal tracks.

## What survives at zero frequency?

Use an asymptotically flat weak metric, no incoming radiation, leading electromagnetic and linearized gravitational fields, future outgoing sign + and incoming sign −. For a right-handed screen define $w_i=p_{1i}+i p_{2i}$, $d_i=E_i-p_{\parallel i}$. In rationalized electromagnetic units the reduced transverse potential step is $\mathcal A=(4\pi R/e)\Delta A_\perp$ (electric impulse has the opposite sign). Use $\mathcal H=R\Delta(h_++i h_\times)/(2G_N)$ with positive strain for extension. The ordinary memory formulas give
$$
 \mathcal A=\sum_i s_i(e_i/e) w_i/d_i,\qquad
 \mathcal H=\sum_i s_i w_i^2/d_i.
$$
See [Hamada and Sugishita](https://arxiv.org/abs/1803.00738) and [Tolish et al.](https://arxiv.org/abs/1405.6396). At low speed the tensor law gives $4G_N/R$ times the transverse traceless change of $\sum p_i p_j/E$ in spatial index notation, agreeing with $2G_N\Delta\ddot I^{TT}/R$ for free endpoint motion. The finite-frequency quadrupole requires the full stress history.

For a neutral parent at rest and opposite tracks of charges ±e, set $w=w_+$ and $c_\theta=\cos\theta$ to the positive track. The parent contributes zero on the screen. The two denominators sum to M, giving
$$
 \boxed{\mathcal H=w\mathcal A},\qquad
 \frac{\mathcal H}{\mathcal A^2}=
 \frac{E_+E_-+p(E_+-E_-)c_\theta-p^2c_\theta^2}{M}.
$$
Away from the axis the ratio is real and independent of azimuth. The symmetric second difference at ±c about zero is $-2p^2c^2/M$. The odd part measures the energy difference. The signed mean over random azimuth is zero. The formal side-on RMS of the plus projection over primary channel weights is 1.12424 versus .76752 for the mirrors. For a lasting two-body step restrict to stable LL with no other retained outgoing flux. The mixed examples in the plot are kinematic controls before secondary reactions. There is no proof of a detectable plateau between production and decay.

All 240 labelled projections and Ward contractions pass $10^{-9}$. This is a consequence of the supplied soft laws and momentum balance. It cannot establish the proposed vertex. A compact conserved difference contributes no leading soft pole. [Delayed cascades](infrared.md) give a 15.63% finite-frequency error at one unit and break any universal finite passband. A [sharp single-view disk](hidden.md) tests missing neutral momentum $K=(D,\mathbf k)$ with $L_K=D-k_\parallel>0$ and $W=k_1+i k_2$,
$$
 |\mathcal H_{\rm miss}-W^2/L_K|\le K^2/L_K.
$$
With known nonzero electric response divide the disk by $\mathcal A$ to bound the recoil inferred from the total wave after subtracting the disk center, provided the visible pair still satisfies the two-track relation. In general sum the actual measured track terms first. Even .2% missing energy can reverse the plus sign near an axis. The joint test needs absolute relative gain, track closure and a low-frequency error budget.
