# One return law, two candidate quantum theories

**CONDITIONAL scope.** This study changes the substrate after [LAW-0177](../LAW-0177/action.md). We assume an oriented cubical incidence complex with permanent contact identities. A flag means one particular edge meeting one particular face. Each edge and each face has four such ports. The operations are partially ordered by messages, including explicit empty messages. At each vertex of this event network all incoming messages are required before scattering. No elapsed time, embedding, synchronization by metric time, speed, temperature or length is read to perform a gate. Relative orientations, complete wiring, alternating contacts and ingress/egress are primitive. They cost a preferred layered structure. The regular infinite cover and periodic quotients are special orders. They are no proof of statistical Lorentz invariance on a sprinkling.

The question is whether a physical excitation can propagate, source a gauge response and account for its energy on these records. The first candidate has a finite memory and matter content. The second changes the algebra and state everywhere while retaining the same projected recurrence. Neither may borrow a pass from the other. The work is related to the [two-reflection spectral theorem](https://arxiv.org/abs/1506.06457), [lattice field automata](https://doi.org/10.1103/PhysRevD.49.6920) and [Hamiltonian lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395). The staggered curl update below is a form of the [Yee scheme](https://doi.org/10.1109/TAP.1966.1138693). We claim no novelty for lattice Maxwell propagation, vacuum oscillators or electric-string kinematics.

## F · a finite charged memory

**VERIFIED conditional construction.** Supply an electric-flux register per occupied link and a compensating charged fundamental and antifundamental pair at its ends. Contract each pair of indices into a local invariant. The alternative state is a closed fundamental string around a square. Pair and loop have neutral address tags, since mapping four distinguishable arrivals to one loop without a tag cannot be unitary. The [independent physical construction](energy/README.md) gives the representation, the reversible conversion, and an occupancy veto for a many-particle extension. All three group factors use the same rule. Isolated conversion conserves the sum of electric Casimir and rest costs if $2m+C_F=4C_F$. The three tuned m are 3/2, 9/8 and 2 in the supplied electric units. They are not Standard Model masses. Moving the same m between factors fails.

Let A copy an edge amplitude with coefficient 1/2 onto each of its flags and B do so from a face with boundary signs. Both are isometries. Convert to the loop memory, apply the signed face reflection, convert back and apply the edge reflection. In flag notation
$$
 U=(2AA^\dagger-I)(I-2BB^\dagger),\qquad C=B^\dagger A=\tfrac14\,\mathrm{curl}_{\rm incidence}.
$$
Each local reflection commutes with the corresponding gauge generators on the physical code. The single-excitation map is a unitary, with disjoint tag operations interchangeable. Pair number can change, net gauge charge cannot. The scalar vacuum is fixed. A single ideal preparation costs $4C_F$. In the one-particle code that conserved quantity is scalar and cannot generate the observed translations. Conflicting nearby loop occupations cost 6 or 10 against 8 for two independent U(1) inputs. [Two legal repairs](energy/README.md) give different outcomes. Gauge invariance does not resolve their priority. No autonomous switch has been derived.

## What both candidates propagate

**VERIFIED analytical result.** For real flag amplitude ψ, write $p=A^\dagger\psi,\ b=B^\dagger\psi$. Multiplying the reflections gives
$$
 p'=p-2C^\dagger b,\qquad b'=b+2Cp',\qquad
 p_{n+1}-2p_n+p_{n-1}=-4 C^\dagger C p_n .
$$
Complex fields obey the same equations componentwise. Every update needs only incidence neighbors. If D is the vertex-to-edge gradient then CD=0, hence $D^\dagger p$ is invariant. Coupling through a spatial curl or a conserved transverse source annihilates gradients on both legs. For an injected increment j one must update charge by $D^\dagger j$ in this orientation. This is an incidence identity. F's actual matter indices are singlet contractions. A divergence of amplitudes in F has not been shown to equal an operator-valued matter current.

In the regular spectral evaluator, $d_i=e^{ik_i}-1$, $16 C^\dagger C=|d|^2I-dd^\dagger$. At nonzero k both transverse modes have $t=s^2=|d|^2/16\le3/4$, where s is a positive singular value of C. The per-return phase satisfies
$$
 \cos\omega=1-2t,\qquad \sin(\omega/2)=s,\qquad 0<\omega\le2\pi/3.
$$
The retarded recurrence has distinct unit-circle roots. There is no growing pole on these modes. At zero the recurrence alone admits a secular solution. F is unitary and enforces the correct initial slope. Its full spectrum also has two static and six alternating modes per nonzero k. [Independent spectrum](spectral/README.md) verifies all 151 tested Bloch blocks and finds a reversal rival identical on same-type records yet giving 25/256 instead of 1/16 on a mixed-port probability.

**VERIFIED locality on this order.** The [direct flag trial](flight.py) on 17³ cells evolves 58,956 amplitudes and compares the entire edge response with a separate real-space stencil using the transverse condition. The normalized boundary of one oriented square is the source. A detector on a parallel square translated by six primal cells gives exactly zero for returns 0 through 4, then −1/8192 on the fifth and −1/4096 on the sixth. Support propagation through contacts gives the same first return. Vacuum gives zero transferred amplitude. The same-site response is 1/8 at return one and −13/16 at two. All component errors, norm and divergence residuals stay below 1e−11 through 24 returns. [All records](flight.log). This supplies a signed impulse response and an interior return on the graph. It does not compute the old continuum magnetic susceptibility, nor repeat the fixed-density Poisson test. A causal response can coexist with correlations outside the contact cone.

**CONDITIONAL kinematics.** The [passive distance reader](range/README.md) chooses a spatial quadratic form by signed-permutation symmetry. One primal spacing equals two contact units. Thus the long-wave speed is 1/2 primal spacing or one contact unit per return. It is a ratio of record conventions. Put $x_i=\sin^2(k_i/2)$, $X=\sum x_i$. The squared group speed is $(X-\sum x_i^2)/(4X-X^2)\le1/4$ by $4\sum x_i^2\ge X^2$. At fixed small $K=|k|$,
$$
 \omega=\tfrac12K+\tfrac{K^3}{192}-\frac{\sum k_i^4}{48K}+O(K^5).
$$
The axial frequency lies below the body diagonal by $K^3/72$ to this order. This anisotropy distinguishes the array from a rotationally invariant continuum. The support front need not equal the group speed. Neither physical meters nor seconds follow.

## Why F fails the vacuum test

**VERIFIED spectral obstruction.** Let a Hermitian detector create the vector $v=(I+iD_U)A u$ from the empty state, with $D_U=(U-U^\dagger)/2$ and u a unit transverse mode. The dressing uses a finite neighborhood across both incidence types and a supplied phase reference. It can be compiled as a nearby preparation. It does not predict the next record from a future input. The unsymmetrized correlator, symmetrized noise N and commutator response R in the convention $R=i\Theta\langle[X_n,X_0]\rangle$ are
$$
 W_n=f e^{-in\omega}+g e^{in\omega},\quad f,g=(1\pm\sin\omega)^2/2,\quad
 N_n=(f+g)\cos n\omega,\quad R_n=2\Theta(n)(f-g)\sin n\omega .
$$
The positive-branch spectral difference $f-g=2\sin\omega$ is positive. Coupling the edges through closed incidence currents removes the longitudinal part, which otherwise contributes static noise. The bare A probe has equal weights and zero commutator. With dressing, the opposite branch survives except at $\omega=\pi/2$. The inferred inverse temperature $\log(f/g)/\omega$ approaches 4 but is 5.0304 at π/3 and 2.5152 at 2π/3. Equal branch ratios at those two phases preclude a single positive temperature. These are count-frequency diagnostics, not evidence that an actual material detector equilibrates to these values. A finite polynomial cannot cancel a continuum of unwanted signs. The [stronger analytic continuation argument](spectral/README.md) covers any translation-covariant finite-support flag creator. Choosing a frequency projector by hand uses a spatially extended state. A battery can alter the measured response even at identical local stored energies. See [physical audit](energy/README.md).

## G · a canonical completion

**CONDITIONAL.** Keep the same recurrence but set b=Cq and impose canonical bosonic commutation in units of ℏ on the physical transverse sector. This requires noncompact continuous variables, a new vacuum, projection of gradients, and separate treatment of harmonics. It loses F's compact matter dynamics and dark modes. For each t>0 choose coordinates $(q,p)$ with $[q,p]=i$. Then
$$
 M=\begin{pmatrix}1-4t&2\\-2t&1\end{pmatrix},\quad
 G=\begin{pmatrix}t&-t\\-t&1\end{pmatrix},\quad
 H=\tfrac12[(p-tq)^2+t(1-t)q^2].
$$
The same ordered update is the product of two shears $p'=p-2tq,\ q'=q+2p'$, implemented by $e^{-ip^2}e^{-itq^2}$ on states. Products and quadratic forms are symmetrized. In real space $H=(p^2+b^2-2p\cdot C^\dagger b)/2$ summed over the array. Invariance holds at complete returns, not necessarily after each shear. For a probe shift $p\mapsto p+j$ the exact work is $j\cdot(p-C^\dagger b)+|j|^2/2$. A material battery must take the opposite change.

**VERIFIED given this algebra.** $M^TGM=G$, $\det M=1$. With $\Omega=\sqrt{t(1-t)}$ and $J_0$ the canonical symplectic matrix,
$$
 M=\cos\omega\,I+2J_0G,\quad
 M=\exp[(\omega/\Omega)J_0G],\quad
 N=\tfrac\Omega2 G^{-1},\quad M(N+iJ_0/2)=e^{-i\omega}(N+iJ_0/2).
$$
The pure Gaussian is proportional to $\exp[-(\Omega-it)q^2/2]$. Its p noise is $t/(2\Omega)$ at zero lag and its p response is $\Theta(n)t\sin(n\omega)/\Omega$. This is a one-sided linear vacuum correlator with a positive cut. The commutator follows the contact recurrence, with $[p_n,p_0]$ first proportional to the local curl square. Coexact projection removes gauge ambiguity for the closed currents. The state has spatial correlations and finite-range production from F is unproved. [1,729 covariance comparisons](covariance.log) pass to 1e−10. Multi-quantum phases can alias modulo $2\pi$. At t=0 unrestricted q drifts as q+2np. Removing longitudinal gauge variables and fixing the three torus harmonics is necessary for this ground-state calculation. The model leaves other global sectors unspecified.

**REFUTED identification of generator with local energy.** The exact principal quadratic generator per mode is $(\omega/\Omega)H$, agreeing with $2H$ only at long wavelengths. Its coefficient is a nonpolynomial function of curl square. No fixed finite-range translation-invariant quadratic generator in this principal branch reproduces the full return, since a finite-range symbol is Laurent polynomial and the coefficient on an axis has a branch singularity under complex continuation at t=1. Different logarithm branches and switched local circuits are separate possibilities. The conserved H, its low-frequency calibration, and a stress tensor that couples to gravity are different claims. [Transfer and challenge](transfer-report.md).
