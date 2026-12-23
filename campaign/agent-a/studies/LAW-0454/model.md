# The mass readout and the exchange connection

## One link, two ways to read it

A site carries a spinor, a kinetic Clifford frame and a unit spacelike vector $V$ in a five-dimensional internal space with signature $(+----)$. A directed contact carries a reversible group element $U_{x\leftarrow y}$, composed in path order and inverted on reversal. A clock report also needs a reference phase and a record of completed cycles. In a smooth, oriented, rank-four patch use a real Spin(1,4) connection in the gauge where $V$ is fixed. Assume such patches and a spin lift exist. We do not derive the graph, its continuum limit, causal order or dimension. With $\hbar=c=1$, $P_{L,R}=(1\mp\gamma_5)/2$, take

$$
D=d+\tfrac18[\gamma_a,\gamma_b]\omega^{ab}+e^a K_a,\qquad
K_a=i\gamma_a Q,\quad Q=lP_L+rP_R,\qquad
(l,r)=s(e^\eta,-e^{-\eta}),\quad H=2s=\sqrt{\Lambda/3}.
$$

Here $H$ is an inverse length, independent of the expansion rate of a matter-filled universe. Normalization is $e=DV/H$ in the vector representation, with an appropriate generator sign. The components are referred to the Lorentz stabilizer of $V$. Its local spatial rotations give spin, while a rest energy gives a phase. Neither one is a classical object whirling at its surface.

Because $\gamma_a$ switches chirality, $K_aK_b=-lr\gamma_a\gamma_b$. Thus the commutator fixes the **product** while the symmetric matter action reads the **sum**. Write $\bar\psi=\psi^\dagger\gamma^0$, and use $-K$ on the dual since $K^\sharp=\gamma^0K^\dagger\gamma^0=-K$. With no bare mass the contact part of $i\bar\psi\gamma^a\overleftrightarrow{D}_a\psi/2$ is

$$
-\tfrac12\bar\psi(\gamma^a\gamma_a Q+\gamma_a Q\gamma^a)\psi
=-2(l+r)\bar\psi\psi,\qquad m=4s\sinh\eta.
$$

This gives $E^2=\mathbf p^2+m^2$ in a flat local frame and $m^2+16s^2=4(l-r)^2$. Ordinary Hermitian evolution comes from varying the real action. The raw timelike link has $(\gamma^0 Q)^2=-s^2$, imaginary generator energies and real exponential transport. No positive norm makes that operator a Hamiltonian with real eigenvalues. Treating it as a physical time step would fail. The canonical Dirac rest propagator is $\exp(-im\tau\gamma^0)$.

### What the observer must supply

Let $S_\zeta=\exp(\zeta\gamma_5/2)$. It preserves the Dirac pairing and commutes with every Lorentz generator. Exactly $K(\eta)=S_\eta K(0)S_\eta^{-1}$. For constant $\eta$ every bare word, including noncommuting loops in torsion backgrounds, has the same trace at all masses. With a second frame $\gamma^a(\zeta)=S_\zeta\gamma^a S_\zeta^{-1}$ the time weight $\gamma^0\gamma^0(\zeta)=\exp(-\zeta\gamma_5)$ is positive. Passing to canonical fields by $\psi=S_\zeta\chi$ gives

$$
m=4s\sinh(\eta-\zeta).
$$

A transported readout with $\zeta=\eta$ gives zero mass on exactly the same geometry. A simultaneous shift of both frames changes nothing. Fixing a kinetic reference is physical information. Conservation cannot fix their difference. Even taking $H$ to zero permits every finite positive $m$ by holding $l\to m/2$ and sending $r\to0$. At fixed finite difference the mass instead tends to zero.

There is a useful extra test within the model. On a straight spatial path in a parallel frame, select one spin projection and a compatible sign convention. Let $J=\sigma_x$ interchange chirality in the calibrated frame and $x=\exp(\eta-\zeta)$. A spin channel has

$$
W=\cos(sL)I-i\sin(sL)\begin{pmatrix}0&1/x\\ x&0\end{pmatrix},
\quad C=\tfrac12{\rm tr}(WJW^{-1}J)
=1+\tfrac{m^2 L^2}{8}\,{\rm sinc}^2(sL).
$$

Thus the curvature of the swapped return at zero separation is $m^2/4$ even though every unswapped closed trace is blind. This is a conditional cross-check between a clock and a marked link. A physical apparatus able to implement that spinor parallel transport and parity insertion on elementary matter has yet to be found. A laboratory optical realization only tests the matrix rule. See [experiments](experiment.md).

## Space and time separately

For a directed edge transport the remote marker to the local one. Define

$$
Z=-V_x\cdot U_{x\leftarrow y} V_y,\qquad
2(Z-1)=(UV_y-V_x)^2=H^2 g_{\mu\nu}dx^\mu dx^\nu+O(dx^3).
$$

This is gauge invariant under independent endpoint transformations. The local metric is $g=DV\cdot DV/H^2$. In a torsion-free parallel tangent frame on a single geodesic the development exponentiates a fixed boost or rotation. Then $Z=\cosh(Hc\tau)$ or $\cos(HL)$. Use the short spatial branch $0\le HL<\pi$ and a supplied future orientation. Null intervals and coincidence require additional records. A bent chain needs its tangent transport, and finite path dependence remains.

* **Time.** In a stationary patch compare unwrapped rest phases or, operationally, a transition phase $\Delta E\,\tau/\hbar$ against independently recorded exchanges. An isolated energy eigenstate carries no observable global phase. An unwrapped phase count, a phase reference, $\Delta E$ and a direction are resources. Changing the launch spacing changes phase with the same number of contacts. A reversed timelike path has the same $Z$.
* **Distance.** Sum short spacelike arcs on a chosen slice, or use a calibrated round trip with a reflecting boundary and specified clock motion. Neither a hop number nor a closed holonomy fixes the arc. Exact de Sitter Cartan flatness gives all contractible loops identity even for unequal endpoint separations. At constant $H$ the endpoint data distinguish a stretch. Without the scale, $H\mapsto H/a$, $L\mapsto aL$, $\tau\mapsto a\tau$, $m\mapsto m/a$ preserves the dimensionless records. The two clocks are not independent absolute standards.
* **LAW-0453 crossing.** On the old spherical exterior the determinant is proportional to $(H^2+2w)(H^2-w)^2$, where $w=GM/(c^2r^3)$. At $w=H^2$ two eigenvalues vanish. This formula for $DV$ divides by no such eigenvalue. A smooth nondegenerate tetrad continues across the surface with signed curvature. We added endpoint data and did not infer them from the singular curvature. The interval formula loses numerical leverage at cosmic $H$. A metre gives $1-Z=1.83\times10^{-53}$ and a second gives $Z-1=1.65\times10^{-36}$. Use $2\sin^2(HL/2)$ or $2\sinh^2(Hc\tau/2)$ before rounding. Moderate synthetic checks do not demonstrate such resolution.

A fundamental metric and spin connection with the same matter action, a Hamiltonian evolution with spatial link labels calibrated to those arcs, and relational clocks with the same oriented records all give the same stationary comparisons. The latter still need a rule for collecting and resetting records. Under equal distributions and priors the time and distance origin factors each equal one. There is no derivation of a thermodynamic arrow.

## Why gravity is conditional

The even curvature block is $F_L^{ab}=R^{ab}-4lr\,e^a\wedge e^b=R^{ab}+H^2 e^a\wedge e^b$. The odd part is $i\gamma_a(T^a Q+dQ\wedge e^a)$. Setting both odd blocks to zero requires $T^a=e^a\wedge d\ln|l|=e^a\wedge d\ln|r|$. Subtraction for all four independent coframes forces $d\eta=0$. With fixed $s$, torsion vanishes. This protects a constant gap on this branch, including the old tidal test. Varying the representation between sites needs extra connection terms or an additional field. Do not impose zero odd curvature where spin sources torsion.

The ordinary invariant trace of $F\wedge F$ gives a boundary variation by Bianchi. To get a bulk equation choose a dual pairing using $V$, as in MacDowell–Mansouri gravity. In an orientation with $\epsilon R e e=2R_{\rm sc}\,{\rm vol}$,

$$
S_g=-\frac{1}{8\kappa H^2}\int\epsilon_{abcd}F_L^{ab}\wedge F_L^{cd},\qquad
\epsilon F_L F_L=\epsilon R R+4H^2(R_{\rm sc}+6H^2){\rm vol}.
$$

For fixed boundary data the first term is Euler. The rest is $-(R_{\rm sc}+2\Lambda)/(2\kappa)$ with $\kappa=8\pi G$ in natural units. Varying the tetrad and independent spin connection yields Einstein–Cartan, with $G_{\mu\nu}-\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$ in these conventions after including the spin contact in the stress. The torsionless weak-field trace-reversed fluctuation obeys $\Box\bar h_{\mu\nu}=-2\kappa T_{\mu\nu}$ locally in harmonic gauge. The constraints and residual gauge leave plus and cross modes. The static potential has $\nabla^2\Phi=4\pi G\rho-\Lambda c^2$. The momentum source uses the same coupling, giving GR frame dragging times one. These statements require the dual action, its sign, a dynamical rank-four frame and minimal coupling. A scaled action has the very same link algebra and different source response.

Restoring units, one unit of action in the dual pairing requires $G\Lambda\hbar/c^3=3/(64\pi)=0.01492$. The reference gives $2.874\times10^{-122}$, requiring a multiplier $5.19\times10^{119}$. Moving this factor into a choice of trace simply supplies the number elsewhere. **The normalization test fails.**

With the independent connection the completely antisymmetric contorsion has an algebraic quadratic cost plus $(i/4)K_{abc}\bar\psi\gamma^{[a}\gamma^b\gamma^{c]}\psi$. In the stated convention its equation gives $K_{abc}=\pm(\kappa/4)\epsilon_{abcd}J_5^d$ up to orientation. Completing the square using $\epsilon_{abcd}\epsilon^{abce}=-6\delta_d^e$ gives $3\kappa J_5^aJ_{5a}/16$ for total axial current. It vanishes outside spin sources and adds no long-range pole. At $10^{30}$ aligned spins per cubic metre the single coefficient times density is $2.43\times10^{-46}$ eV. See the [collider check](experiment.md). A connection constrained torsionless from the start loses this prediction.

**Energy.** The symmetrized action with real constant relative parameters is stationary on a static background. Its rest energy enters the source, inertia and redshift together. The effective symmetric stress after torsion elimination obeys $\nabla_\mu T^{\mu\nu}=0$ on shell, including binding fields, support, spin interaction and radiation. Contracting with a Killing vector gives conserved flux including boundary flow. A closed body's integrated rest stresses must balance. Reversible transport or phase counting by itself produces neither net work nor entropy. An anomalous binding weight $1+\delta$ gives differential response $\delta(f_A-f_B)$ to first order, for binding fractions $f$. Equal response for distinct fractions forces $\delta=0$ in this class. Minimal coupling was assumed. A prescribed spatial mass or phase gradient exchanges momentum with its source, and a generally covariant dynamical theory of that source is missing for the extension below.

## Species and family challenge

Hermitian flavour blocks $L,R$ require $LR=RL=-s^2 I$ for the same scalar commutator on both chiralities, hence $R=-s^2L^{-1}$. Diagonalize them together. All real mass eigenvalues are accessible on the positive $L$ branch. One free rapidity per eigenvalue only rewrites the data. A generator preserving the exchange must intertwine the chiral blocks, $A_R L=L A_L$ and $A_L R=R A_R$. Hermiticity of $L$ and anti-Hermitian gauge generators imply $[A_L,L^2]=0$. Distinct positive eigenvalues then cannot mix. A purely left action on these massive states with $A_R=0$ vanishes. Weak currents require extra structure such as a transforming order parameter. Gravitational spin rotations do not supply electroweak charge, spin statistics or strong binding.

The frozen extra rule spaces $\eta-\zeta$ equally along the ordered charged leptons. For signed energies $M_i=b\sinh(u+i\delta)$ with $i=0,1,2$ and $b=2H\hbar c$,

$$
M_e+M_\tau=2M_\mu\cosh\delta,\qquad M_\mu^2-M_eM_\tau=b^2\sinh^2\delta .
$$

After overall sign reversal take $M_\mu>0$. A negative tau fails the first equation for observed magnitudes. At $\Lambda=1.1\times10^{-52}\ {\rm m}^{-2}$, $b=2.38975\times10^{-33}$ eV. Using [CODATA](https://physics.nist.gov/cuu/pdf/all.pdf) $E_e=510998.95069$ eV and $E_\mu/E_e=206.7682827$, the all-positive rapidities required by the three masses are 88.9514, 94.2830, 97.1054. The step changes by −2.5092. Equal steps give a tau/electron ratio of 42,753.12 or, for negative electron sign, $7.82\times10^{81}$. The smaller energy is **21.8468 GeV**. Inverting the observed $3477.23\pm0.23$ requires $b=12.126$ or $13.164$ MeV and $\Lambda=2.83$ or $3.34$ times $10^{27}$ per square metre.

With calibrations conditioned on exactly, use a Gaussian observation and a flexible log-uniform ratio from 1 to $10^5$. Its predictive density near $y$ is $1/(y\ln 10^5)$ to relative order $(\sigma/y)^2$. The best conditional log evidence ratio for the step rule is approximately $-1.46\times10^{10}$. This is a discrepancy scale under a local error model. The meaningful result is the factor 12.30 error. Even taking the calibration ratio anywhere in [206,207], tau ratio in [3476,3478] and $0\le b/E_e<1$ gives an exact incompatibility. The [PDG control](https://pdg.lbl.gov/2026/download/db2024.pdf) at $1776.93\pm0.09$ MeV gives the same verdict. Do not multiply these correlated comparisons. Allowing arbitrary family spacings saves an adjustable theory with no mass forecast.
