# One conserved orientation, two tests of transport

## The exchange

Let each site carry an SU(2) orientation and left and right angular momenta on its cotangent bundle. Free evolution follows the local quadratic kinetic energy $L_x^2/(2\chi_x)$ with positive inertia. For each edge use the energy

$$
V_{xy}=K_{xy}[1-\tfrac12 {\rm Re\,tr}(U_x^\dagger U_y)],\quad K_{xy}>0.
$$

The impulse on x is the negative derivative with respect to its left angle. Changing both left angles together leaves the trace unchanged. Thus the two impulses sum to zero in a common left frame. The right action gives a second conservation law in its own frame. This is exact Hamiltonian evolution with simultaneous internal forces and conserved total energy. A sequence of alternating numerical kicks need not conserve that energy exactly. The group, graph, rates and symplectic dynamics are postulates. If one demands conservation of each total generator for every state, its Poisson bracket with the Hamiltonian vanishes identically, which conversely enforces invariance along its connected group orbit.

A site may have two satellite orientations with angles $q_i/c_i$ and a hub of angle h. Taylor expansion in **each** axis with generators $i\tau_a$ gives $\sum_i d_i c_i^2 |q_i/c_i-h|^2/2$. This is the static release of [0458](../LAW-0458/network.md). With positive weights, all ground states on a connected graph have one common orientation. There is no residual uniform spring. Neither the residues nor the inertia of h follow. A connection to a fixed external reservoir would remove the protection. A dynamical reservoir adds a degree of freedom whose angular momentum must be counted.

Select one vacuum by a boundary condition in the ordered, infinite-volume, zero-charge phase. $SU(2)_L\times SU(2)_R$ leaves a diagonal SU(2) unbroken at $U=1$. Three broken generators give three independent fields with quadratic kinetic terms and positive gradient energy. This establishes the classical ground-state manifold and small-wave spectrum. Strong quantum fluctuations, finite volume or a thermal disordered state may restore the symmetry. The projection onto the vector subgroup $U\mapsto AUA^\dagger$ alone allows $1-\tfrac12{\rm tr}U$. That term preserves a soliton's orientational degeneracy while gapping bulk waves. A free rotor and a gapless vacuum are different tests.

## A stable size and an internal clock

Assume a smooth isotropic three-dimensional limit, signature $+---$, $c=\hbar=1$. Write $U^\dagger\partial_\mu U=i\tau_a L_\mu^a$ in dimensionless coordinates $(t,\mathbf r)/\ell$. Take

$$
S=E_*\ell\int d^4x\left[\tfrac12 L_\mu\cdot L^\mu
-\tfrac14(L_\mu\times L_\nu)\cdot(L^\mu\times L^\nu)
-m^2(1-\tfrac12{\rm tr}U)\right].
$$

The second term is a separate positive static cost for nonparallel relative rotations on two bonds, obtainable by squaring the commutator of two outgoing relative group elements to leading order. A closed product of pure changes of frame would telescope to unity. The pair exchange alone lacks this stabilizer. This is the Skyrme action in scaled units. Stability under changes of size already requires physics beyond a single pair stiffness. The Lorentz completion and equal wave speeds are inputs.

For $U=\cos F+i\tau\cdot\hat r\sin F$, $x=r/\ell$, $F(0)=\pi$, $F(\infty)=0$, define $a=F'^2$, $b=\sin^2 F/x^2$. In units $E_*/\ell^3$, vary the radial and two transverse stretches independently to get

$$
e=\tfrac12a+b+ab+\tfrac12 b^2+m^2(1-\cos F),\quad
p_r=a(1+2b)-e,\quad p_t=b(1+a+b)-e .
$$

Then $p=(p_r+2p_t)/3$, shear $S_r=p_r-p_t=(a-b)(1+b)$. Integrals below use dimensionless volume. Charge $\int -F'b/(2\pi^2)=1$ under smooth deformations with fixed boundary. A coarse lattice allows unwinding. The radial equation is

$$
(x^2+2\sin^2 F) F''+2xF'=\sin(2F)(1+b-a)+m^2 x^2\sin F .
$$

Scaling the radius by u gives energy $u E_2+E_4/u+u^3 V$. Hence $E_2-E_4+3V=0$, $E''(1)=2E_4+6V>0$ and $\int p=0$. Local balance $p_r'+2S_r/x=0$ also follows. Dilation stability leaves nonspherical modes untested.

The static mass and slow orientational inertia are $M_0=E_*\int e$ and $I=(2E_*\ell^2/3)\int x^2(e+p_t)$. In physical units a local tangential boost carries momentum density $(\epsilon+P_t)(\boldsymbol\Omega\times\mathbf r)$ to first order. Internal conjugation rotates this particular texture bodily, so the collective kinetic term agrees. Assume the fermionic sign under a full turn and collective quantization. Energies are $M_0+j(j+1)/(2I)$, so the nucleon and Delta set $I=3/(2\Delta)$ and $M_0=M_N-\Delta/4$. The next rigid gap would be $5\Delta/3$ in the same band, conditional on no deformation or decay. A count of phase turns measures elapsed time in units $2\pi\hbar/\Delta$. A superposition, phase reference, lifetime and state-changing probe are required. A stationary eigenstate is no ticking instrument.

## The finite-momentum hypothesis

The strong extra premise is that this **same** density carries all the spin response of the quantum particle. Test it across spacelike momenta using the total conserved symmetric spin-half stress tensor, with $s=q^2=-t$, $M=M_N$ or the static comparison mass, and Fourier kernel $\exp(i\mathbf q\cdot\mathbf r)$. Tildes denote spatial transforms. Use $F_E=\tilde\epsilon/M$, $A(0)=1$, $J(0)=1/2$ and

$$
F_E=A+\frac{s}{4M^2}(A-2J+D),\qquad
\tilde P=-\frac{sD}{6M},\qquad D(0)=M\int r^2 P\,d^3r .
$$

Conservation gives $P=P_r+rP_r'/3$, so $\tilde P=-2s\partial_s\tilde P_r/3$ and $\partial_s\tilde P_r=D/(4M)$. Since $P_t=(3P-P_r)/2$, the angular Fourier transform of the spin current gives

$$
I J(s)=\int d^3r\,(\epsilon+P_t)\frac{r j_1(qr)}{q}
=-2M F_E'(s)+\frac{3D+2sD'}{4M}.
$$

At zero, $\int r^2P_t\,d^3r=9D/(4M)$ and $I=2M r_E^2/3+3D/(2M)$, the known [Adam et al. relation, Eq. 68](https://arxiv.org/pdf/2404.05789#page=16). At finite s the $D'$ terms cancel, giving the actual discriminator

$$
H=(8M^2+2s)A-4sJ,\qquad D=H'+4MIJ,\qquad
I_{ab}=\frac{\int_a^b D\,ds-H(b)+H(a)}{4M\int_a^b J\,ds}.
$$

These inertias must agree on disjoint bins with the spectroscopic inertia. The integrated version avoids differentiating noisy data. H has units of energy squared. With smooth form factors, $D(0)=8M^2 A'(0)+2MI$. This last slope requires care in a chiral limit. Relativistic boosts, additional spin currents and quantization corrections can invalidate the static identification. See the [actual comparison](data.md).

**A matched counterexample.** Add $\delta T^{\mu\nu}=(\partial^\mu\partial^\nu-\eta^{\mu\nu}\Box)f$ with $f=\Box g/\Lambda^2$ and smooth localized static g. This identically conserved improvement gives $\delta D=-4M s\tilde g/\Lambda^2$, $\delta F_E=-s^2\tilde g/(M\Lambda^2)$, $\delta A=\delta J=0$. Charge, mass, energy radius, D at zero, inertia and splitting survive. The finite relation fails. This costs a new curvature coupling in an effective action. It does not authorize arbitrary redefinition of the QCD stress tensor. Additional intrinsic spin transport also breaks the identification. No function has been fitted to rescue it.

## A softer test after that failure

For a canonically normalized massless tail $\pi^a=C O_{ai}\hat r_i/r^2$, the leading $(\epsilon,P_r,P_t)$ are $(3,1,-2)C^2/r^6$. Taking the adiabatic limit before $q\to0^+$ gives

$$
D(q^2)-D(0)\sim d_D q,\quad J(q^2)-1/2\sim d_J q,\quad
d_D=\pi^2 M C^2/2,\quad d_J=-\pi^2 C^2/(4I).
$$

Indeed $D=-4M\int S_r j_2(qr)d^3r/q^2$ in physical units. After subtracting the forward terms the radial integrals are $\int_0^\infty (j_2(u)-u^2/15)du/u^4=-\pi/96$ and $\int_0^\infty(j_1(u)/u-1/3)du/u^2=-\pi/16$, from angular averaging and $\int_0^\infty(1-\cos u)du/u^2=\pi/2$. Thus $d_D+2MI d_J=0$ survives analytic local improvements. A finite gap rounds both cusps. Neither a Taylor fit at physical pion mass nor a fixed nonzero rotation in an infinite massless medium tests this order of limits. The [radiation test](lab.md) removes C through a second independent observable.
