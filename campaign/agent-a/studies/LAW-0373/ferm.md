# A finite recoil measurement of the Dirac weight

[Forecast](fermplan.md) · [Spin trace and integrations](ferm.py) · [Scores](ferm.log) · [Earlier virtual vertices](../LAW-0372/spin.md)

The requested target and the LAW-0372 numerator were known. This is a tree-level test of a specified scalar mediator with all recoil legs included. It gives a finite exclusive distribution away from soft and collinear endpoints. The physical input is a new decay process. The coefficient of a virtual ultraviolet pole alone cannot determine this rate.

## Source, clocks and event selection

Let a neutral real parent Φ of mass M prepared at rest in the preferred frame decay to a distinguishable massless Dirac fermion p, antifermion q and massless canonical scalar χ with momentum k. Use signature +−−−, c=ℏ=1 and

$$
 \mathcal L_{\mathrm{int}}=-y\Phi\bar\psi\psi+g\chi B,\qquad B=2T^{00}-T^\mu{}_\mu .
$$

T is the minimal Hilbert stress **including** the Yukawa interaction, evaluated at g=0. Assume a narrow parent, no other radiation or hidden recoil, and standard final phase space. There is one Dirac species with no color multiplicity. Visible tags and a calibrated measurement of both momenta are assumed. Throw no additional electromagnetic interactions into this calculation. The parent supplies all energy. Rotations about its rest frame are preserved. The Yukawa bilinear and the scalar insertion are rotational scalars, and the calculation sums the two final spin indices without any spin polarization of the parent. Particle number minus antiparticle number is conserved.

With $P=(M,0)$, reconstruct $k=P-p-q$, require positive missing energy and zero missing mass within detector resolution, and define
$$
 s=\frac{(p+k)^2}{M^2}=1-2E_q/M,\quad
 t=\frac{(q+k)^2}{M^2}=1-2E_p/M,\quad
 u=1-s-t=\frac{(p+q)^2}{M^2},\quad
 x=\frac{E_p}{E_p+k^0}=\frac{1-t}{1+s}.
$$
All invariants s,t,u must be positive. Both charged tags are needed to orient this observable if the species is charged. Swapping p and q interchanges the two collinear regions. Ratios of partial yields in adjacent bins remove the parent count, y, g and an overall time conversion if the efficiency is common or corrected. Angular and energy calibration, the rest frame, and selection efficiency remain supplied. Missing momentum does not identify χ uniquely.

## Complete amplitude at order gy

Write $r=p+k$ and $h=q+k$. The stress vertices without ig are
$$
 V_D(a,b)=(a^0+b^0)\gamma^0+\tfrac12(\not a+\not b),\qquad
 V_\Phi(P,P-k)=4M(M-k^0)-2M^2 .
$$
The Yukawa part of B is $-2y\Phi\bar\psi\psi$. With common factor igy, the matrix between the external spinors is
$$
 A= V_D(p,r)\frac{\not r}{r^2}
 +\frac{-\not h}{h^2}V_D(-h,-q)
 +\frac{4M(M-k^0)-2M^2}{(P-k)^2-M^2}-2 .
$$
The two Dirac inverse-leg terms give 1/2 each. The parent gives $2-2/(s+t)$. The remaining slash products use $r=P-q$, $h=P-p$, so $\gamma^0\not r v(q)=Mv(q)$ and $\bar u(p)\not h\gamma^0=M\bar u(p)$. The reduced amplitude is $igy\bar u(p)v(q)F$, with
$$
 F=\frac{1+(s-t)/2}{s}+\frac{1+(t-s)/2}{t}+1-\frac2{s+t}.
$$
This expression is symmetric. Each pole has an explicit emitting leg. In the soft limit at fixed angle θ between p and k, the leading factor becomes $(M/k^0)[2/\sin^2\theta-1]$. The minus one comes from the parent. In contrast a hard k collinear with p leaves only the first term singular.

**Change of variables.** Multiply the Dirac inverse-leg term by z. An infinitesimal local rescaling of the Dirac field and its adjoint at order g gives the accompanying contact $-1-z$ in A. The two inverse terms now give z, leaving F fixed. The [program](ferm.py) checks the projected matrices $\not p\,\delta A\,\not q$ for z=−2,0,3, both orderings and both derivative-coupling controls. Dropping the residual contact at z=0 instead changes the rate by a factor 1.25795 at s=.1,x=.5. The test is at one insertion only. See [Criado and Pérez-Victoria](https://doi.org/10.1007/JHEP03(2019)038) on higher orders.

## Normalization and finite bins

The spin sum gives $\mathrm{tr}(\not p\not q)=2M^2u$. Integrating over orientations in the preferred rest frame gives $d\Phi_3=M^2 ds\,dt/(128\pi^3)$ from two successive two-body phase spaces and $M^2 ds/(2\pi)$. With $\Gamma_0=y^2M/(8\pi)$ and $G=g^2M^2/(16\pi^2)$ this yields
$$
 \frac{1}{\Gamma_0G}\frac{d\Gamma}{ds\,dt}=uF^2,\qquad
 \frac{16s^2}{\Gamma_0G}\frac{d\Gamma}{ds\,dx}=16s^2(1+s)uF^2
 \longrightarrow 4x(1+x)^2 .
$$
The same Dirac polynomial appears as in LAW-0372. Here x is a measured energy fraction. At fixed x away from 0 and 1 the limit follows from $u\to x$, $sF\to(1+x)/2$. At finite s one has $s/(1+s)<x<1/(1+s)$. The earlier polynomial does not represent a stand-alone splitting probability. Converting to an energy-fraction distribution at nonzero virtuality costs the Jacobian and the other diagrams.

For $s\in[\delta,2\delta]$, the leading integrated rate in units of $\Gamma_0G$ is $[x^2/2+2x^3/3+x^4/4]_{x_{\rm lo}}^{x_{\rm hi}}/(8\delta)$. At δ=10⁻⁴ the full calculation gives

|x interval|Full rate in those units|Full / leading|Parent alone / leading|Gradient rival / full|
|---|---:|---:|---:|---:|
|.25–.375|84.72244|1.000127|4.13 × 10⁻⁸|1.26977|
|.375–.625|357.28098|1.000061|1.78 × 10⁻⁷|1.10702|
|.625–.75|306.65735|.999773|5.90 × 10⁻⁷|1.03423|

The full first and last bins differ from the leading estimate by +1.36% and −1.69% at δ=.01. The parent-only column isolates a diagram as a nonsingular control. Two Gaussian integrations, one uniform in s with 16 nodes per axis and the other in 1/s with 32, agree at relative tolerance 10⁻⁹. Four-component spin traces check 12 phase-space points for both orderings. These are deterministic checks. No event sample was measured.

**Attack with a distinct operator.** Add $g d(\partial_0\chi)\bar\psi\gamma^0\psi$ for real d. This leaves the Born parent width and zero-transfer stress normalization invariant. It is odd under charge conjugation for a C-even χ, so an exact C symmetry excludes this rival. It is a preferred time derivative, not the redundant full contraction with a conserved current. The reduced matrix adds, up to the choice of phase sign,
$$
 i d\frac{s+t}{2}\left(\frac1s-\frac1t\right).
$$
No interference with real F remains in this spin sum. The leading polynomial gains $4d^2 x(1-x)^2$. The d=1 control would be distinguished by the finite ratios above. This operator can also change virtual scattering. It need not survive a complete loop calibration.

## Physical reach

The selected bins exclude soft k and the other collinear leg. For δ=10⁻⁴ the near two-body endpoint requires resolving $E_q/M$ to much better than $5\times10^{-5}$, together with sufficient parent energy resolution and control of its boost. Require any daughter mass squared divided by M² much smaller than δ, a width narrow relative to Mδ and an observation long compared with $1/(M\delta)$. Use a weak-coupling regime with $G/\delta\ll1$ and M below the cutoff. The result scales as 1/δ. Extending the tree prediction to δ=0, interpreting it as an inclusive lifetime, or inferring the existence of exact massless asymptotic states is unwarranted. A finite-mass or finite-time implementation and treatment of virtual and unresolved emissions would be necessary for an actual search. This effective model omits other channels and detector backgrounds. It does not predict a viable branching ratio from known gravity alone.

The inflaton decay studied by [Barman et al.](https://arxiv.org/abs/2301.11345) is related work on gravitational bremsstrahlung with a fermion pair. A transverse tensor and a preferred scalar have different vertices and physical polarizations. The rate here is for the latter. No novelty claim follows.
