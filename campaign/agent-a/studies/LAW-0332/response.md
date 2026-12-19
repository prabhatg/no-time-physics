# From the initial state to a growing mechanical mode

[Protocol](plan.md) · [Hamiltonians](cells.py) · [Spectra](spectra.log) · [Parity certificate](certify.log) · [Released dynamics](release.log)

## What has changed since LAW-0331?

The earlier pair comprised **different** six-site chains at the same fractional dilation. Distinct bare product energies precluded exchange under an exactly bare-energy-preserving switch. The positive isolated curvature +.139335 persists for sufficiently small permanent perturbations of that same pair. In finite dimension a simple spectrum stays simple locally, with continuous derivatives in the parameters. Its equilibrium prediction −.005172 therefore cannot be recovered by just turning on an infinitesimal link.

Instead use two identical cells. Their common wall can move, keeping total length fixed. The variable x is its signed displacement in units of the reference half-span. In chain units with ħ and Boltzmann's constant one, take

$$H_g(x)=h(1+x)\otimes I+I\otimes h(1-x)+gO\otimes O,\quad
h(L)=T/L+LV+mM+\Lambda L+D/L.$$

The symbols T,V,M denote hopping, electric energy and staggered occupation. The open U(1) chain has fixed half filling, alternating background and the parent electric offset. The SU(2) calculation restricts to the zero total color Casimir of the half-filled two-color basis. Both use site spacing $\sqrt{2}L/n$. The interface variable O is first-site occupation minus half its capacity. Each first site faces the common wall. The joint cell uses the tensor sum of an electric and a singlet chain, and sums their O before multiplying across the wall. Cross terms thus couple the species. The operator preserves the constraints. There is no net particle transfer through this density interaction. A contact at specified endpoints is local on this graph. Gauss elimination and global wall motion do not establish relativistic locality.

For each cell at zero coupling and reference length set $2D=\langle V-T\rangle-\langle T+V+mM\rangle$, $2\Lambda=-\langle V-T\rangle-\langle T+V+mM\rangle$. The averages use β=.25. Hold both supports fixed. The constant total Λ term drops out of relative motion. Use electric mass 1 and color mass .75. Start in the Gibbs state **with** the permanent link. Controlled ramps use external work and time. The release model instead adds classical kinetic energy $M_x\dot x^2/2$ with supplied $M_x=1$, imposes the mean-force equation, and retains unitary matter dynamics. Energy is conserved since the change of mean matter plus support energy is $\dot x\langle\partial_x H_g\rangle$. A fully quantized wall could have a different stability criterion.

## How a contact can change the answer discontinuously

Write $A=H'_g(0)$, $B=H''_g(0)$, $b=\langle B\rangle$. Let $\bar A=\sum_E P_E A P_E$ retain complete equal-energy blocks. For each unequal-energy pair $E_i<E_j$ define

$$\omega_{ij}=E_j-E_i,\qquad
w_{ij}=2(p_i-p_j)|A_{ij}|^2/\omega_{ij}\geq0.$$

Second-order perturbation of energy levels at fixed population gives $K_I=b-\sum w$. Within each tied block first diagonalize A. Equal initial probabilities make the summed second derivatives independent of this basis. Differentiating the Gibbs weights adds a second term,

$$K_T=K_I-\beta\,\mathrm{Var}(\bar A),\qquad
K_S=K_T+\beta\,\mathrm{Cov}(H,A)^2/\mathrm{Var}(H).$$

The entropy result assumes nonzero energy variance. It follows by varying β to cancel the first entropy change. Exchange reverses A and preserves H, so the final covariance vanishes. If even and odd spectra are disjoint, an odd operator has zero projection inside every energy block. Then $K_I=K_T=K_S$. The state need not thermalize for this one derivative to agree. No irreversible heat current has been derived. With no link, exchanged products are tied. The odd force acts within those blocks even though its parity-basis diagonal vanishes. A commuting interaction proportional to $H_LH_R$ keeps those ties. Uniform dilation has an even force and also fails the argument.

**Exact scope.** [certify.py](certify.py) reads dyadic matrices at spacing 1/2, then restores physical factors algebraically. With total Casimir C, check $CD=0$ and $D^2=12D$ for $D=(2I-C)(6I-C)$ here only as a projector numerator. Its image is the kernel since D acts there as 12. Integer commutators vanish. Select independent columns with an invertible minor and check the restricted action. Reduce in the field of prime order 10000079, sending √2 to 244664. Denominators and basis minors used are invertible. Form symmetric and antisymmetric matrices using unordered pairs with the diagonal only in the symmetric sector. No square roots of normalization factors are needed. Coprime characteristic polynomials imply a nonzero resultant before reduction. All **12** nonzero settings pass. At g=.001 the floating cutoff of 10⁻¹⁰ flags one U6, one S4 and two joint pairs. Use the exact result for equality, never interpret that numerical grouping as an exact tie.

For each fixed cell the determinant of $H_+\otimes I-I\otimes H_-$ is a polynomial in g. A single coprime test proves it is nonzero as a polynomial. Hence there are at most $d_+ d_-$ exceptional couplings. This proves equality on a punctured neighborhood of zero without any useful lower bound on the gap. The sign itself is numerical. [Response.lean](Response.lean) checks the selection rule and the disappearance of the weighted block term given separation. The reduction uses FLINT and integer arithmetic.

## Work and response

For a normalized linear ramp of height h and duration t let $K(t)=\lim_{h\to0}2W/h^2$ at zero mean initial force. First-order transition amplitude between instantaneous levels has a factor $h A_{ij}/\omega_{ij}$ times the Fourier transform of the normalized velocity. Multiplying probability by gap, summing both directions and adding the change of adiabatic energies gives

$$K(t)=K_I+\sum w\,\mathrm{sinc}^2(\omega t/2),\qquad \mathrm{sinc}(z)=\sin(z)/z.$$

At fixed duration this is a derivative at h=0. For all later durations the excess is bounded by $\sum w\min(1,4/(\omega t)^2)$. At g=.1 in the joint cell this gives $K\leq-.76673$ from t=10000 onward in the linear model. At fixed t the response is continuous at g=0. Consequently taking the infinite-duration limit first and then weakening the link gives the uncoupled thermal curvature, while reversing those limits gives the uncoupled isolated value. This distinction extends the copy-number example in LAW-0331.

The delay is physically necessary. Use the Gibbs logarithmic-mean inner product multiplied by β on centered operators. Its matrix weights are $(p_i-p_j)/(E_j-E_i)$ with limit $\beta p_i$ inside ties. Then $K(t)-K_T$ is the squared norm of the time-averaged force. Center the averaging interval. For $Q=H_L-H_R$ commuting with the uncoupled Hamiltonian and $V_c=O\otimes O$, the norm of $Q(s)-Q$ is bounded by $|gs|\|i[V_c,Q]\|$ by integrating its derivative. Cauchy and averaging give

$$K(t)-K_T\geq \frac{(\max(0,|(A,Q)|-|g|t\|A\|\|i[V_c,Q]\|/4))^2}{\|Q\|^2}.$$

Require nonzero Q norm. For the joint cell at g=.1 this bounds K(1) below by .33992. A persistent overlap costs at least order $1/|g|$ time for full recovery at fixed cell. No volume scaling assumed.

## Release test

Linearizing the von Neumann equation about the interacting Gibbs state for a displacement proportional to $\exp(st)$ gives a retarded restoring coefficient $b-\sum w\omega^2/(s^2+\omega^2)$. With $z=s^2$ the mode equation is

$$D(z)=M_x z+K_I+\sum w\,z/(z+\omega^2)=0.$$

For positive inertia and nonnegative weights this function strictly increases on the positive axis. It starts at $K_I$ and tends to infinity. [Pole.lean](Pole.lean) proves existence and uniqueness of a positive z exactly when $K_I<0$, using continuity and the intermediate value theorem. For complex z the imaginary part is $\operatorname{Im}z$ times $M_x+\sum w\omega^2/|z+\omega^2|^2$. Lean checks nonvanishing of this real expression for nonzero imaginary part. The complex reduction is analytical. Thus an oscillatory growing mode cannot evade this test within the scalar model. The exponent is a local prediction. A finite excursion eventually leaves the linear regime.

|Cell per side|Pair states|Isolated g=0|Coupled g=.1|Growth at .1|At .01|At .001|
|---|---:|---:|---:|---:|---:|---:|
|U4|36|+.20677|−1.08993|.016178|.001206|.000120|
|U6|400|+.15195|−4.45956|.020620|.001500|.000143|
|S4|400|+.18632|−3.22470|.057267|.002496|.000159|
|U4 plus S2|324|+.56346|−.98741|.005245|.000251|.0000233|

The joint common-dilation reading remains +.57954 after a compensating constant force removes the .001505 residual baseline. The commuting U4 control is +.24879. No growth in either. Only the smaller mediator received an independent nonlinear release test. The table reports spectral predictions.

## Gravity and the missing coupling

Probe a prescribed static lapse $1\pm y$ on the two sides, with the interface assigned to the midpoint. The matter source is G=H_L−H_R excluding supports. The direct mixed derivative of the matter term is 3.05176. The Gibbs cross term is −2.31145, giving a total matter derivative 5.36321 in the joint case. If supports also redshift, add their direct derivative −3.05025. The pole-mode induced expectation of the **fixed** G per displacement is +.82946. Moving .1A from one assigned energy to the other preserves the integrated source while changing G to G+.2A and the reading to +.54228. This is a source-definition rival, with no proof that both prescriptions admit covariant stress tensors. A uniform lapse couples to the full energy and leaves the isolated populations unchanged. No dynamical lapse, Einstein equation or gravitational coupling has been derived.

Related precedents include [isolated susceptibility measurements](https://arxiv.org/abs/2102.11969) and [finite-time excess work in linear response](https://arxiv.org/abs/1508.03265). The application here concerns a shared mechanical test of two constrained matter systems. It does not establish a departure from known quantum mechanics.
