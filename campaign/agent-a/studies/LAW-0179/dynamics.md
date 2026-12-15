# How a charged ring supplies electric inertia

## State and assumptions

**One proposed dynamics for the ten tests.** Keep the periodic oriented cubical incidence complex of [LAW-0178](../LAW-0178/analysis.md). The faces touching an edge share one auxiliary link potential. Replace the static determinant with the [hopping rival](../LAW-0178/induction/README.md). Unlike the old return gate this proposal uses continuous Hamiltonian evolution with supplied time t, not a clock derived from contact order. Use ℏ=1, energy scale J>0, lattice spacing one and N=1 ring per face. Display N to expose scaling, not to make the detector work. A sample at Jt=1 is our return convention. Changing it changes the numerical speed per sample. Each square has one delocalized charge, a static compensating background, and no inter-square particle hops. All comparisons use the same signed geometry. The common perturbative prescription for the three gauge factors is a unit charge and fundamental color traces about the identity, without interactions between the tangent components. No Standard Model spectrum is assumed.

On a face let B take successive head minus tail differences. Set $L_f=B^\dagger B$. R restricts the oriented primal edges to all face sides, so $R^\dagger R=4N$. Take canonical zero-mean phase and occupation coordinates $(\theta,n)$ on each face. Our orbital convention is $\psi_a=\sqrt{1/4+n_a}e^{-i\theta_a}$, with hopping phase $-A_e$ for the forward matrix element. This gives $+n\dot\theta$ after discarding a total derivative. The [isolated-orbital audit](ring/README.md) uses the opposite signs of both θ and A. Its diagonal susceptibilities are identical. Mixed phase-density entries transform with their corresponding sign. This convention is also why a positive Weyl kick below increases n in the stated orientation.

Expand the hopping expectation $-2J\sum_{a\to b}\sqrt{p_a p_b}\cos(\theta_b-\theta_a-A_e)$ about $p=1/4$. The linear density term sums to zero. After removing the constant,
$$
 H=J n^\dagger L_f n+\frac{J}{4}\|B\theta-RA\|^2,
 \qquad A_*=R^\dagger B\theta/(4N).
$$
Here and below B and L act blockwise. The second equation minimizes over a nonkinetic coordinate. Substitution leaves the positive projector $P=1-RR^\dagger/(4N)$ between the two factors of $B\theta$. Shifting θ by copied vertex phases shifts $A_*$ by their gradient and leaves H unchanged. The conjugate vertex charges sum the n at every incident corner and are conserved. Fix them to zero in the vacuum, quotient gauge translations and fix the three torus harmonics. Quantize the remaining real canonical oscillators in their joint ground state. Monitors, endpoint currents and batteries act on this state as specified in each trial. The resulting unbounded Gaussian theory is a **new effective postulate**. Linear response of finite matter in an externally imposed potential does not prove quantization after elimination.

## Two coefficients from a single orbital

**Derived within linear response.** The one-face excitation gaps are 2J, 2J and 4J. Let $P_0$ project onto the uniform circulation of its four edge coordinates. Let $P_2,P_4$ project onto the gradients of the two site eigenspaces. For frequency z in the upper half-plane the retarded energy Hessian is
$$
 K(z)=\frac J2\left(P_0-\frac{z^2P_2}{4J^2-z^2}
                           -\frac{z^2P_4}{16J^2-z^2}\right).
$$
This includes the explicit second derivative of the Hamiltonian in A. The [independent calculation](ring/audit.py) compares the complete current-density response from finite-dimensional transitions with solving the phase equations, tests both Ward identities and drives the exact Schrödinger state. Omitting the explicit term spoils the static gauge cancellation.

A flux Φ gives energy $J\Phi^2/16$. A constant long-wavelength vector restricts to $(a,b,-a,-b)$ on a square, entirely in the 2J subspace. Each incident square therefore contributes $1/(8J)$ to electric inertia per link. There are four squares per edge. For the effective Lagrangian $(I|E|^2-\kappa|\mathrm{curl}\,A|^2)/2$,
$$
 I=\frac{N}{2J},\qquad \kappa=\frac{NJ}{8},\qquad
 v=\sqrt{\kappa/I}=J/2.
$$
The time component is expressed in temporal gauge here. Restoring the scalar potential forms the gauge-invariant electric field. The independent [static charge calculation](ward/README.md) gives the Coulomb tail $-J/(2\pi Nr)$, precisely $-1/(4\pi I r)$. The tail is a ground-sector comparison, not instantaneous communication. Agreement uses one hopping scale and one charge. Neither the coupling in SI nor a free-particle mass is predicted.

**Comparison with B #392.** Matching the leading wave equation to the previous discrete stencil gives $B_{old}/I_{old}=4\kappa/(I J^2)=1$, inside $(0,4/3)$. The speed is .5 sites per chosen sample, below the old Courant ceiling $1/\sqrt3$. This is an infrared comparison. The exact high-frequency matter modes reach 4 radians per sample. Applying a unit-step leapfrog to them would be unstable. The physical postulate here is the continuous generator, not that numerical integrator. In particular a measurement only once per sample aliases frequencies above π. The previous Courant bound is not a speed limit on all continuous Hamiltonians on the graph.

## Exact spectrum and the independent evaluator

In mass coordinates $\theta=\sqrt{2J L_f}\,x$ the squared-frequency matrix is
$$
 K_{osc}=J^2\sqrt{L_f}\,B^\dagger P B\sqrt{L_f},\qquad
 0\le K_{osc}\le J^2 L_f^2\le16J^2.
$$
The bound is uniform in volume. At zero frequency the null equation is $B\theta=RA$, so the common A has zero plaquette curl and is an exact gradient plus a torus harmonic. Conversely those assignments give null vectors, unique on mean-free faces. Removing them excludes free shear. The physical inverse has positive spectral residues in squared frequency, and no pole at Laplace parameter s with positive real part. Indeed $s^2+\lambda=0$, $\lambda\ge0$ would force $\Im s=0$ then $\Re s=0$. This covers every mode without a discretization or a small-z expansion. It does not prove stability of a nonlinear completion.

For reproducibility take J=1, $q_i=2\sin(k_i/2)$, $d_i=q_i^2$. Align edge phases at their midpoints. On the three faces the checkerboard rows of R are, up to a row phase, $(q_b A_a+q_a A_b)/2$ for cyclic indices (i,a,b). The circulation rows have the opposite relative sign. What remains in the gap-2 space has diagonal Gram entries $4-(d_a+d_b)/2$. Orthogonalize those columns and separate the symmetric combination of copies. Stack $2\operatorname{diag}\sqrt{4-(d_a+d_b)/2}$ over the three rows $2(q_b A_a+q_a A_b)$ to make X. Then the six-coordinate block and unit square impulse vector are
$$
 K_6=\operatorname{diag}(4,4,4,16,16,16)-XX^\dagger/4,\qquad
 a=X(q_y,-q_x,0)^T/\sqrt{8N}.
$$
Zero columns can be completed by any orthonormal vectors. The three omitted symmetric modes at 2 and all copy differences are dark to this source. [Direct corner coordinates](color/README.md), [zero-point accounting](vacuum/README.md) and the [real-space force check](mechanical.py) test the reduction. The square boundary is transverse and has no harmonic component.

On an axis put $u=\sin^2(k/2)$ and $x=\omega^2/J^2$. The two transverse polarizations independently have the same secular quadratic
$$
 x^2-(16-2u)x+16u=0.
$$
It comes from the three subspace weights $u,4-2u,u$ in the response above, with continuous extension at degeneracies. The lower root obeys $16(x-u)=x(x+2u)$, yielding $\omega\sim J|k|/2$. At finite wavelength cubic anisotropy is observable. [Momentum tests](modal.log) at component wavelength 128 give axial .4999780 and face-diagonal .4999498 and .5000063. The diagonal ray with matched radial wavelength is a separate [check](color/color.log). At fixed nonzero momentum there is one gauge zero and at k=0 three harmonic zeros in the reduced block. The other two branches that approach zero near k=0 are the transverse waves.

## Why the same charge cannot yet move

The exact isolated hopping particle can reach the opposite corner in $\pi/(2J)$, but every face particle number is fixed. Its displacement is bounded. In the quantized neutral sector the net vertex charge also commutes with H. There is no asymptotic carrier with the wave speed. A localized external charge transported by the [actuator](ward/README.md) pays work and uses prescribed paths. It cannot substitute for a freely propagating charged quasiparticle. Inferring an entirely different light cone from a rest velocity would be wrong too. The model lacks a mobile charged branch on which to perform that comparison.

**Stronger microscopic objection.** The unprojected product of uniform orbitals has nonzero vertex fluctuations. Project onto fixed vertex populations before evolving. Each individual hop changes two populations, so its projected operator vanishes. Adding canonical gauge links without electric dynamics leaves Wilson coordinate observables stationary. The Gaussian calculation has avoided this obstruction by changing the degrees of freedom. A unit shift of a bounded occupation cannot be an exact translation on its whole spectrum. At N=1 even a single edge at charge two drives one linearized density negative. The terminal visibilities concern the ideal linear medium.

## Exploratory finite alternative

Let $S_e$ sum directed transfers of all distinguishable ring particles that can use link e. Classical elimination aligns the link phase with the sum of coherences, giving $-2J|\langle S_e\rangle|$. Test the additional operator prescription
$$
 H_{swap}=-2J\sum_e\sqrt{(S_e^\dagger S_e+S_e S_e^\dagger)/2}.
$$
A common link phase now cancels. Each product conserves every vertex population, and the positive square root preserves those sectors. The prescription is **not** implied by replacing a complex average with an operator. For m distinguishable two-site particles on one bond at half occupation the radicand is the total-spin Casimir minus its z component squared. At magnetic number zero its eigenvalues are $s(s+1)$, ground spin m/2. The energy per particle tends to −J, the gap to 2J. [Exact matrices](compact.py) confirm the multiplicities at m=4,8.

On the open three-face corner with one particle on each face and occupations fixed to one at 0,x,y the allowed allocations ordered by the xy particle position are three. Direct reduction from the 64-dimensional space gives
$$
 H_{swap}/J=-\sqrt2\begin{pmatrix}4&1&1\\1&5&0\\1&0&5\end{pmatrix}.
$$
A sign change on the x allocation costs 1.8856181 J. The y allocation probability at Jt=1 moves from 1/3 to .68700610 while the vertex measures stay fixed. [Protocol](junction.md) · [all scores](compact.log). This is real neutral redistribution in the finite model. Every common link phase cancels identically, hence no electromagnetic response by this route. A charged defect able to carry flux is still needed.
