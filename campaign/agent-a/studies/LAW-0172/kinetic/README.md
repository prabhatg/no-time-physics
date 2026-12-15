# Conserving pair collisions and two gravitational readings

**VERIFIED counterexample in a kinetic model.** Two positive pair collision laws conserve energy and momentum in each event. Their equilibria, equal-time stress fluctuations and complete homogeneous linear shear response coincide. Their finite-wavevector lightlike stress spectra differ. At $k=\omega=10\gamma$ the ratio A/B is .90519 for transverse tensor stress but 1.62010 for a perpendicular null projection. The latter is an exploratory follow-up. This is an independent mathematical challenge inside Agent A, separate from Agent B. [Frozen protocol](protocol.md) · [replay](replay.sh) · [data](kernel.log).

**CONDITIONAL scope.** Classical dilute angular gas, flat local bath frame, unit light speed, molecular chaos and stationary equilibrium. E is fixed energy per massless quantum, n the number density. Use two-sided Fourier spectra with $e^{i\omega t-i k z}$ and angular frequencies. Assume a medium age and curvature radius large compared with the collision and sampling scales. The input $\gamma$ is a quadrupole relaxation rate, unrestricted here. The gas is a countermodel, not a microscopic computation of Standard Model rates. Compare [Romatschke's kinetic response calculation](https://arxiv.org/abs/1512.02641) for context. We derive the pair law and response below without using that relaxation ansatz.

## Positive microscopic generator

**VERIFIED.** Take a pair with incoming unit velocities $v,w$ whose half-angle is β, $u=\cos\beta$. Sample a uniform outgoing azimuth around the total momentum, keeping the energies, total momentum and half-angle fixed. Explicitly, for axis b, transverse unit vectors p and q,

$$
v,w=u b\pm\sqrt{1-u^2}\,p,\qquad v',w'=u b\pm\sqrt{1-u^2}\,q.
$$

Use a uniform axis, independently uniform p and q in its normal plane and a specified equilibrium collision weight on u. These describe rates including incoming angular phase space. The reverse process has identical weight. The ideal fixed-u channel is a singular Boltzmann kernel. Smooth angular approximations can approach the two laws. No actual finite list of random particles is required to contain a pair at an exact angle.

**VERIFIED.** Let $\Delta h=h(v)+h(w)-h(v')-h(w')$. In the angular inner product $d\Omega/(4\pi)$ the dimensionless linearized collision operator has Dirichlet form $E|\Delta h|^2/4$, where E here denotes averaging. This follows by varying the two-particle density about its uniform product and symmetrizing initial and final pairs. The factor fixes the rate convention. The Langevin covariance obtained by averaging the squared collision increment is twice the linear dissipation for unit equilibrium variance. Both erase the monopole and dipole exactly. For a unit harmonic of degree l, the incoming pair norm squared averages to $2+2P_l(2u^2-1)$ by rotation averaging. Its conditional mean at fixed b is $2P_l(u) h(b)$. Hence
$$
d_l(u)=1+P_l(2u^2-1)-2P_l(u)^2,\quad
d_2=\tfrac32(1-u^2)^2,\quad d_3=5u^2 d_2 .
$$
At uniform u the eigenvalue is $\bar d_l=1+[(-1)^l-2]/(2l+1)$. Indeed integrating the generating function for $P_l(2u^2-1)$ from 0 to 1 gives $\arctan\sqrt z/\sqrt z$, and the other integral is Legendre orthogonality.

**VERIFIED.** For $t=u^2=1/10$ (A) or $4/5$ (B) choose the rates
$$
C_l/\gamma=c_l=\frac{\bar d_l}{4\bar d_2}+\frac{3d_l(\sqrt t)}{4d_2(\sqrt t)} .
$$
Each has $c_0=c_1=0$, $c_2=1$, and $c_l\ge5/28$ for $l\ge2$. The two octupole rates are $31/56$ and $89/28$. The overall event frequencies need not coincide.

## Retarded and fluctuating stress

**VERIFIED within the model.** Let h be the linear number fluctuation per direction normalized to unit white equilibrium covariance, $\mu=v_z$, and use independent collision innovations with spectral covariance $2C$. The Fourier equation is $(C+ik\mu-i\omega)h=\xi$. Its zeroth and first angular moments give exact stress conservation for every realization. For $R=(C+ik\mu-i\omega)^{-1}$ the stationary covariance is
$$
R(2C)R^\dagger=R+R^\dagger .
$$
This holds away from undamped zero modes, which require separate initial data. Streaming is antisymmetric in the evolution generator. Positive damping gives the retarded solution. For $e=\sqrt{15}v_xv_y$ define $G=\gamma(e,R e)$ and $\chi=nE^2/15$. Then
$$
S_{xy,xy}=2\chi\,\mathrm{Re}\,G/\gamma,\qquad
\eta(\omega,k)=\chi G/(T\gamma)
$$
where the second expression is the classical Green–Kubo constitutive response to a generalized shear rate at temperature T. A shear strain coupling with rate $-\dot h_{xy}^{\rm ext}$ gives $+i\omega\eta h_{xy}^{\rm ext}$ up to instantaneous elastic contacts. Temperature and this thermodynamic probe coupling are extra inputs for the monoenergetic model. Alternatively superpose independent thermal Maxwell–Boltzmann energy shells with the same angular rates, then $\chi=\int E^2 dn/15=4\rho T/15$. No energy exchange between shells has been inferred. At $k=0$, $G=(1-i\omega/\gamma)^{-1}$ exactly in both models.

**VERIFIED light cone.** At $x=k/\gamma=\omega/\gamma$ the angular momentum matrix for helicity m has diagonal $c_l-ix$ and neighboring elements $ix\alpha_l$ with $\alpha_l^2=((l+1)^2-m^2)/(4(l+1)^2-1)$. For TT take m=2. Eliminate descending l by $D_l=c_l-ix+x^2\alpha_l^2/D_{l+1}$. Then $G=1/D_2$. The leading expansion is $1+ix-[1+1/(7c_3)]x^2+O(x^3)$, already different.

**VERIFIED exploratory extension.** At nonzero $\omega=k$ conservation implies $T^{0\nu}=T^{z\nu}$, and the massless trace enforces $T^{xx}+T^{yy}=0$. Thus a parallel null ray has exactly zero contraction. For a ray with spatial direction $(s,0,r)$, $s^2+r^2=1$, the contraction is
$$
(1-r)^2 T^{00}-2s(1-r)T^{0x}+s^2 T^{xx}.
$$
On this shell the unit quadrupole harmonics $\sqrt5(3\mu^2-1)/2,\sqrt{15} v_x\mu,\sqrt{15}(v_x^2-v_y^2)/2$ give $\sqrt5 T^{00},\sqrt{15}T^{0x},\sqrt{15}T^{xx}$ when integrated against energy. They belong to independent helicities 0,1,2 at second order. Eliminating l below 2 with zero noise in those rows shifts $D_2$ by $ix(2-m)/5$ for m=0,1,2. With $G_m$ the corresponding inverse,
$$
S_{NN}/(2\chi/\gamma)=\mathrm{Re}[3(1-r)^4G_0+4s^2(1-r)^2G_1+s^4 G_2] .
$$
This projects one Fourier wave. A finite focusing record weights a full range of wavevectors, frequencies and directions. The parallel zero alone supplies no null integral prediction.

| x | TT A | TT B | TT A/B | Perpendicular null A/B |
|---:|---:|---:|---:|---:|
|0|1|1|1|zero modes unspecified|
|.1|.987776|.989666|.998090|not scored|
|1|.548580|.505697|1.084799|1.082739|
|10|.0189066|.0208868|.905191|1.620105|
|100|.000217093|.000471478|.460453|1.738220|

**VERIFIED precision.** TT columns show real G. [Arb calculation](kernel.py) solves truncated systems to l=L. The only residual of the extended solution is at L+1 with magnitude $x\alpha_L |h_L|$ for unit source. The real-part gap $5/28$ still holds after the low-mode elimination, whose shift is imaginary. Therefore the inverse norm is at most $28/5$, and the printed tail error bounds each resolvent entry used. The ratio rows include tail uncertainty. SciPy independently solves the uneliminated band matrices to $10^{-12}$ absolute agreement. Z3 supplies eight algebraic checks. The first coercivity encoding missed one factor of the squared vector norm. For $X=\|h\|^2$, $Y=\mathrm{Re}(h,Ah)$ and $g=\|Ah\|/\|h\|$, the wrong $g^2X\ge Y^2$ admits $X=1/4,Y=5/112,g=5/56$. Correct is $g^2X^2\ge Y^2$. Thresholds unchanged.

**VERIFIED stronger non-uniqueness.** For any $J\ge3$ perturb the uniform-u collision density to $1\pm\delta P_{2J}(u)$ for $0<\delta<1$. Both integrate to one and remain positive. By orthogonality all rates below J agree. Degree J changes since the leading coefficient of $d_J$ is $L_J(2^J-2L_J)$ with $L_J=\binom{2J}J/2^J$. This is positive for $J\ge2$ by the decreasing central-binomial fraction. In the convergent small-x Neumann series the first TT difference occurs at order $2(J-2)$ from the unique shortest walk in l from 2 to J and back. All neighboring coefficients on that walk are nonzero. Thus even equal collision counts and any fixed finite set of low harmonics do not determine the entire lightlike response.

**UNRESOLVED.** A realistic plasma needs collision rates, energy-changing events, quantum noise and expansion. This counterexample rules out inferring the tensor and focusing transfer just from conservation, equilibrium and the homogeneous viscosity function. A microscopic scattering calculation or a finite-wavevector transport measurement could remove the ambiguity. Run bash replay.sh with the [parent dependencies](../requirements.txt).
