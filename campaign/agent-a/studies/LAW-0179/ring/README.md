# One charge gives both linear responses, with a constraint

**Verified for an isolated orbital.** The full linear response of a single charged four-site ring in external potentials reproduces the phase-density equations, including the electric sign, two gaps, both gauge nulls and magnetic stiffness. **Refuted for a direct projection.** Imposing exact local matter neutrality before dynamics removes the single hops that produced those responses. The proposed Gaussian lattice is a separate effective theory. The single-ring match alone cannot establish a microscopic dynamical gauge field.

Internal independent audit. I received the [parent mechanism](../protocol.md) and its candidate coefficients before calculation, without its implementation or numerical results. [Local freeze](protocol.md) · [exact finite model and independent linear evaluator](audit.py) · [results](audit.log) · [transient](transient.tsv). One reviewer implemented both checks.

## Linear calculation

Let $B\theta$ mean head minus tail around the ring. Set $L=B^T B$, $D=J/2$, $J>0$. The one-particle matrix in external phases A (radians) and scalar site energies v is
$$
 H=-J\sum_e ( e^{iA_e}|h_e\rangle\langle t_e|+\mathrm{h.c.}) + \operatorname{diag}v.
$$
The uniform ground orbital g at zero background has energy −2J. Its gap operator is JL. In the gauge convention $\psi\mapsto e^{i\chi}\psi$, the potentials change by $(B\chi,-\dot\chi)$. The uniform neutralizing background subtracts the mean v and has no second derivative. Use $\hbar=1$, an external Hamiltonian duration and a fixed hopping scale. No physical clock or ruler is inferred.

Define response K of $O_i=\partial_i H$ to the eight coordinates $(A,v)$ with $e^{-izt}$ and retarded boundary value from $\Im z>0$. Transport current is $-O_A$ in this convention. At zero potential,
$$
 K_{ij}(z)=\langle \partial_i\partial_j H\rangle_g+
 \sum_{m\ne g}\left[\frac{M^m_{ij}}{z-\Delta_m}-\frac{M^m_{ji}}{z+\Delta_m}\right],
 \qquad M^m_{ij}=\langle g|O_i|m\rangle\langle m|O_j|g\rangle.
$$
This follows by evolving each first-order excited amplitude from the past and including its conjugate in the readout. Each positive-gap residue is an outer product. The explicit second derivative contributes D on each link. Dropping that term changes the static transverse result and violates gauge invariance. The transition vectors are $O_{A_e}g=-iJ B_e^T/2$ and $O_{v_a}g=|a\rangle/2$. Let $P_\lambda$ project onto the site eigenvalues $\lambda=2,4$ of L, $Q_\lambda=BP_\lambda B^T/\lambda$, $Q_0=\mathbf1\mathbf1^T/4$ on links, and $F=\sum_{\lambda=2,4}P_\lambda/[(J\lambda)^2-z^2]$. Then
$$
 K_{AA}=D\left[Q_0-\sum_{\lambda=2,4}\frac{z^2 Q_\lambda}{(J\lambda)^2-z^2}\right],\quad
 K_{Av}=-izD BF,\quad K_{vA}=izD FB^T,\quad K_{vv}=-D LF.
$$
Both $K(B,izI)^T$ (block column with B on top) and $(B^T,-izI)K$ vanish. The first is response to a pure gauge. The second is continuity. The magnetic energy is $J\Phi^2/16$ at second order for $\Phi=\sum_e A_e$ so the Hessian in Φ is $J/8$. A uniform spatial vector restricts on a square to $(a,b,-a,-b)$ in the gap-2J sector. Its link eigenvalue is $-z^2/(8J)$ at leading order. Four incident faces per edge therefore give inertia $1/(2J)$ per copy. These are response coefficients evaluated before solving for a fluctuating shared A.

**Independent check.** Write $\psi_a=e^{i\theta_a}\sqrt{1/4+n_a}$. The one-particle action has symplectic term $-n\cdot\dot\theta$ up to a total derivative. Its quadratic energy relative to the zero-field minimum is $J n^T L n+D|B\theta-A|^2/2+v^T n$ after subtracting the uniform scalar term. Solve $\dot\theta=-2JL n-v$ and $\dot n=DB^T(B\theta-A)$ after projecting out the common site mode. The readouts are $D(A-B\theta)$ and n. Direct inversion and microscopic Lehmann summation agree in every entry within 1e−10 at nine listed frequencies including the static null, real values on both sides of the first resonance, and complex arguments. These are ideal responses, without dissipation or a linewidth determination.

**Time-domain test.** At J=1 drive the zero-flux unit vector $(1,0,-1,0)/\sqrt2$ with amplitude $a\sin(wt)$ from t=0, w=.5. In the same direction the linear derivative signal divided by a is
$$
 \frac{2w\sin(2t)-w^2\sin(wt)}{2(4-w^2)}.
$$
The first term enforces zero initial orbital perturbation. Full Schrödinger integration (DOP853, relative tolerance 2e−13, absolute 2e−14) with opposite drives gives central-difference maximum residual .00000559 at .01 and about .00000006 at .001 across 129 times through $8\pi$. The reduction is consistent with a second-order error in amplitude. The samples are correlated. These are unconditional expectation values of a unit-norm closed system on a supplied time schedule, with no conditioning on successful readout. An external drive, reference phase and clock are required.

## Rivals and scope

* **Same full linear response.** Four independent unit charges and one charge two plus three neutral rings have identical linear matrices at every frequency since K scales as charge squared. Supply compensating backgrounds separately. Changing total compensated charge and possible charge-resolved observations are extra distinctions. Spreading a static flux uniformly gives levels $-2J\cos[(q\Phi+2\pi m)/4]$. At π the lowest-branch cost at J=1 is 2.34314575 versus zero. This needs ground preparation at each setting, including sector changes. Isolated adiabatic threading past a crossing need not track the lowest branch.
* **Same charge.** Even fixing all charges, multiply the covariant kinetic matrix $H(A,0)+2J I$ by $1+(1-\cos\Phi)/2$, then restore the energy offset and scalar coupling. The added winding-path interaction is an extra microscopic assumption. Its prefactor starts at second order and the kinetic matrix annihilates g at zero. Thus both transition vertices and mean contact terms are unchanged. The cost at π for one ring doubles from .58578644 to 1.17157288. Higher powers of the prefactor can preserve finitely many extra static calibration points as well.
* **Finite occupancy.** An alternating potential $v(1,-1,1,-1)$ mixes g with only the opposite orbital. The exact imbalance is $-v/\sqrt{4J^2+v^2}$ versus the extrapolated $-v/(2J)$. At $v=4J$ these give −.89442719 and the impossible −2. A finite-dimensional Hilbert space cannot support exact canonical commutators since the trace of a commutator vanishes. Local phase charts and a harmonic vacuum require separate justification.
* **Color.** Put a fundamental multiplet on the orbital and choose the maximally mixed color density, or trace a compensating reference. With $\operatorname{Tr}T_aT_b=\delta_{ab}/2$, the color trace multiplies K by $\delta_{ab}/(2d)$. Direct contraction at z=.5 checks all 9 and 64 generator pairs for d=2,3 within 1e−10. Equal populations cancel the degenerate within-ground commutator. Selecting a polarized ground state or re-equilibrating the degenerate multiplet changes the question. A filled multiplet of d independent colors supplies d times this coefficient. These are external non-Abelian probes. No chiral spectrum, continuum anomaly coefficients, running couplings, confinement or nuclear forces follow.

## Why the microscopic projection matters

At a bulk cubic vertex, 12N incident faces including copies each contribute a Bernoulli occupation with probability 1/4 in the unprojected product. Neutrality requires 3N. The sum has variance $9N/4$. The probability of meeting even this single constraint is .258103609 at N=1 and .033229562 at N=64. Different vertices share rings. These probabilities cannot be multiplied. A single hop between distinct vertices changes the two occupations by opposite units. If P projects onto the exact neutral matter configurations then $P H_{hop} P=0$ term by term. There are legal neutral configurations, for example choosing the same base corner of every positively indexed square of each orientation on the periodic array. What fails is the assumed kinetic action on them.

An independent canonical compact link can absorb the mismatch via electric flux. But with hopping and potentials depending only on commuting link coordinates and matter, every Wilson multiplication operator commutes with H, also after Gauss projection for gauge-invariant loops. A sudden change in electric flux cannot give time-dependent Wilson loops in that closed realization. This argument excludes neither a genuinely induced noncommutative link algebra nor the parent's elimination of classical auxiliary coordinates *before* quantizing. These operations need not give equivalent quantum theories.

**Constructive local comparison.** Restrict two distinguishable charged paths to the two endpoints of one shared bond and give each hopping −J. Assign penalty $U\sum_{v}(n_v-1)^2$ at those endpoints. The opposite assignments cost zero. Both aligned states cost 2U. The antisymmetric neutral state is dark, while the symmetric neutral state and symmetric aligned state form a two-level block with coupling −2J. Their low-state splitting from the dark level is $\sqrt{U^2+4J^2}-U\sim2J^2/U$. At J=1 and U=16 this is .12451550. Hard projection kills it. The two paths traverse the bond oppositely, cancelling its phase. This supplies a neutral exchange with an extra scale and transient charge violations, without a magnetic plaquette term. Test whether a constrained operator can retain flux sensitivity and measured electric inertia at equal resource cost.

Run `bash replay.sh` using parent dependencies. [Lean](Charge.lean) checks nine cleared identities and implications including charge projection, the energy split and the trace contradiction given cyclicity. [Z3](tests.py) checks nine exclusions and three realizations (opposite swap, finite imbalance at bias four, matched second moment). [Lean dependencies](lean.log) and [solver results](tests.log) are retained. Spectral theory, time evolution, projection of the physical Hilbert space and inferred applicability are analytical or numerical rather than formalized by those checks.
