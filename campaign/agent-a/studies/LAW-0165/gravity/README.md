# Gravity audit · Which terms disappear and which time is being read?

**VERIFIED scope.** Independent review of the assumptions, classical identities, signs and readout. [Forecast](protocol.md) · [Exact checks](check.py) · [Log](check.log). Specific polynomial histories and the nonlinear global control below are follow-up constructions. Use signature −+++, reduced Planck mass M, unit c, energy density λ = M²Λ and stress convention $T^\mu{}_\nu=-U\delta^\mu{}_\nu$ for a constant potential U.

## The two mechanisms do different things

**VERIFIED variational statement.** In the [Henneaux–Teitelboim formulation](https://doi.org/10.1016/0370-2693(89)91251-3), choose a vector density $\tau^\mu$ and fix its boundary flux, with ordinary gravitational boundary terms understood. Use
$$
S=\int d^4x\,[\sqrt{-g}(M^2R/2+\mathcal L_m-\lambda)+\lambda\partial_\mu\tau^\mu].
$$
Then $\partial_\mu\lambda=0$, $\partial_\mu\tau^\mu=\sqrt{-g}$ and $M^2G^\mu{}_\nu=T^\mu{}_\nu-\lambda\delta^\mu{}_\nu$. A shift $U\to U+C$ is absorbed by $\lambda\to\lambda-C$. The action changes by $-C\int\partial_\mu\tau^\mu$, a boundary term. A variable subtraction would violate $\partial_\mu\lambda=0$ and generally covariant stress conservation. In a fixed λ sector the shift changes curvature. Choosing a boundary term to fix λ instead changes the variational problem. See [discussion of boundary data](https://arxiv.org/pdf/2203.15714). No small value for the residual cosmological constant is derived.

**VERIFIED projected equation.** In [Kaloper and Padilla, Eqs. 11–19](https://arxiv.org/pdf/1406.0711) rename the rigid rescaling variable r and the global vacuum density L. Write the action as the integral of $\sqrt{-g}[M^2R/2-L-r^4\mathcal L_p(r^{-2}g^{\mu\nu},\Phi)+\mathcal L_u]$ plus the non-integrated $\sigma(L/(r^4\mu^4))$. The subscript p labels the protected sector including its regulator. The optional u denotes an exterior sector independent of r. With finite four-volume $\mathcal V_4$ and nondegenerate constraints, variation fixes
$$
\sigma'=r^4\mu^4\mathcal V_4,\qquad
4L=\langle T_p{}^\alpha{}_\alpha\rangle,\qquad
M^2G^\mu{}_\nu=T_u{}^\mu{}_\nu+T_p{}^\mu{}_\nu
-\tfrac14\delta^\mu{}_\nu\langle T_p{}^\alpha{}_\alpha\rangle .
$$
Brackets mean a spacetime average weighted by $\sqrt{-g}$. A uniform protected stress cancels in the projected equation. A varying protected potential contributes $-(U_p-\langle U_p\rangle)\delta^\mu{}_\nu$ in addition to the kinetic terms and their averaged trace. At two events the difference is unchanged. The local scalar equation comes from varying the original action at fixed global variables and retains $\partial_\phi U_p$. Substituting a projected trace back as a trial potential would give the wrong equation. For a stationary background with $\partial_\phi U_p=0$ its Hessian can still supply a mass. Even if an axion rolls, the mean of its varying potential enters the global constraint. One cannot use its full constant offset as dark energy in the protected sector.

**REFUTED unlimited claims.** The original rigid model needs finite total spacetime volume for finite smooth σ′ and nonzero r. Averaging over an arbitrary observational patch of an eternal universe is not the prescribed operation. An unprotected density C in $\mathcal L_u$ still gravitates. Hidden condensates and mixed matter–gravity diagrams require a matching demonstration before inferring protection. Even for a protected addition $U_p\to U_p+r^4 C$, projection at given history is distinct from invariance of the two global constraints. At fixed r and volume, the required $L\to L-r^4 C$ translates the argument of σ′. With $\sigma(z)=z+z^3$, shifting z from 0 to 1 takes its derivative from 1 to 4. The other data cannot all stay fixed in that example. Global readjustment of the scale or geometry is possible. HT and this rigid prescription are separate models here.

**CONDITIONAL no-go assessment.** [Weinberg, Rev. Mod. Phys. 61, 1](https://doi.org/10.1103/RevModPhys.61.1), and [Kaloper–Padilla §2](https://arxiv.org/pdf/1406.0711), address a local adjustment by finitely many constant fields in a translationally invariant flat vacuum. Stationarity of an effective potential generally does not imply its value vanishes. HT replaces adjustment with a global datum and a flux variable that cannot itself be constant on a nondegenerate spacetime. A small residual still requires a choice. The rigid prescription uses global variations outside the local four-volume integral. A rolling axion relaxes the constant-field ansatz but does not select a flat vacuum. An exact continuous shift makes the potential constant along its orbit without determining the constant.

## The clock in the constraint

**VERIFIED classical reduction.** Use an oriented compact flat cell of comoving volume $V_0$ with no side flux. With positive lapse N and $T=\int_{\rm cell}d^3x\,\tau^0$, one has $\dot T=NV$, $V=V_0a^3$. Thus ΔT is a four-volume, and a conventional choice fixes its origin. Let $x=\sqrt6\ln a$ and $q^A$ denote the light fields with metric G in the LAW-0163 normalization. Separate nonkinetic density ρ from these homogeneous kinetic energies. Then
$$
L_{\rm mini}=\frac{M^2 V}{2N}(-\dot x^2+G_{AB}\dot q^A\dot q^B)-NV(\rho+\lambda)+\lambda\dot T.
$$
After eliminating the auxiliary momentum constraints, $p_T=\lambda$, $p_x=-M^2V\dot x/N$, $p_A=M^2VG_{AB}\dot q^B/N$. The lapse imposes $V(p_T+\mathcal H)=0$. For V positive, set $p_x=\sqrt{3/2}\,V p_V$. The generator becomes
$$
\mathcal H=-\frac{3p_V^2}{4M^2}+
\frac{G^{AB}p_Ap_B}{2M^2V^2}+\rho(V,q).
$$

**CONDITIONAL quantum reduction.** Divide before quantization. In $L^2(dV\,\sqrt{\det G}\,dq)$ with G independent of V, one symmetric ordering on compactly supported interior functions is
$$
i\hbar\partial_T\Psi=\widehat{\mathcal H}\Psi
=\left[\frac{3\hbar^2}{4M^2}\partial_V^2
-\frac{\hbar^2}{2M^2V^2}\Delta_G+\rho\right]\Psi .
$$
This is Schrödinger form without a square root. A fixed λ component is $e^{+i\lambda T/\hbar}\psi_\lambda$ with $\widehat{\mathcal H}\psi_\lambda=-\lambda\psi_\lambda$. A constant C added to the generator multiplies the solution by $e^{-iCT/\hbar}$ for common boundary data at T=0, canceling in normalized probabilities at the same T. Quantizing the undivided constraint with a different ordering or inner product need not give this operator. In the free volume-only sector, Dirichlet or real Robin data $\psi'(0)=r_b\psi(0)$ each give a self-adjoint second derivative on the half-line with the usual Sobolev domain. The flux form $\bar\psi\phi'-\bar\psi'\phi$ vanishes for the same Robin parameter but not for arbitrary distinct domains. The inverse-square matter term changes the extension problem. The kinetic sign does not require a positive generator for unitarity. **UNRESOLVED** A unique self-adjoint domain for a completed interacting model. See [Chiou and Geiller](https://arxiv.org/pdf/1007.0735) for a different unimodular quantization.

**CONDITIONAL observability.** In the extended canonical representation on the full T line $[T,\lambda]=i\hbar$ and $\Delta T\,\Delta\Lambda\ge\hbar/(2M^2)$ on an appropriate common domain. T in the reduced Schrödinger equation is a parameter. A Fourier width in boundary wavepackets does not predict stochastic Λ fluctuations in an individual universe or universal noise in atomic clocks. Restricting the Λ spectrum, fixing a momentum sector or demanding a positive elapsed interval changes the operator question. Two allowed eigencomponents can interfere through $2\Re[c_1^*c_2 e^{i(\lambda_2-\lambda_1)T/\hbar}\langle1|O|2\rangle]$ for an accessible off-diagonal conditional observable O. Orthogonality removes this term in the total norm. A fixed sector, a superselection rule, diagonal measurements or dephasing make mixtures observationally equivalent for those records. No preparation, phase reference, physical quantum volume measurement or detection is established here.

## Same endpoints and same four-volume, different readings

**VERIFIED counterexample.** A comoving test atom with proper cycle frequency ν accumulates $\int\nu\,dT/V$. In fixed reference units choose V from 1 to 2 and two proper-time profiles
$$
\frac{d\tau_{\rm prop}}{dV}=f_0(V)=1,\qquad
f_1(V)=1+\frac{(V-1)(2-V)(V-23/15)}4.
$$
Each gives $H=1/(3V f)$, hence the same endpoint Hubble rates 1/3 and 1/6. Both give $\int V f\,dV=3/2$. Yet $\int f\,dV$ is 1 versus 719/720. A test clock at 720 cycles per proper-time unit accumulates 720 versus 719 cycles. A phase-only reading misses the extra whole turn. The two FRW sources can be distinct canonical scalar histories. Indeed $w=-1/3+2V f'/(3f)$ lies strictly between −1 and 1 over the interval by the exact sign checks. With $\rho_{\rm tot}=3M^2 H^2$, choose $\dot\phi^2=(1+w)\rho_{\rm tot}$ and $U=(1-w)\rho_{\rm tot}/2$ along the monotone trajectory, taking λ=0. These histories require different source dynamics. This refutes determination from the endpoint and volume data alone, not determinism given a fixed potential and initial state.

**UNRESOLVED interpretation.** Four-volume monotonically labels the oriented interval even over recollapse where V ceases to be monotone. It depends on the selected domain and spacelike boundaries. A doubled fiducial cell doubles ΔT but leaves local readings unchanged. The canonical construction assumes Lorentzian structure, matter dynamics and boundary data. It does not distinguish a fundamental time from a relational evolution label.

**VERIFIED reproducibility.** Run bash replay.sh. Exact calculations use SymPy and 18 Z3 checks over the reals. An initial trial swapped the values between two regions while leaving the weights fixed and incorrectly expected the contrast theorem. Z3 found a counterexample. The retained test reproduces it and uses the same average for both events in the corrected identity. Variational, domain and physical statements are analytical. No experimental data were scored.
