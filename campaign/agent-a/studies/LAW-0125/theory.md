# From an internal prediction to angular momentum

## A single finite Hamiltonian

Let r be even, b=5r, L=b+2+d and N=2L. A mobile system has sites j=0,…,N−1 along a finite rail. The initial site is zero. The sites include internal program states at the source, a charged flight of d links, and a return path with a reflector. Use a single excitation as the cursor, with a separate internal charge bit. The generator is

$$H=H_{bare}+\sum_j V_j|j\rangle\langle j|
-\sum_{j=0}^{N-2} h_j\left(|j+1\rangle\langle j|\otimes U_j+|j\rangle\langle j+1|\otimes U_j^\dagger\right).$$

Take hⱼ=J>0 and Vⱼ=0 initially. Each operation conserves bare energy at resonance. Forbidden transitions have zero matrix element. No externally sequenced gate, pulse duration, observation window or end command acts on the reader. The coupling pattern and the blank, directed launch are supplied. Position encodes program progress. This architecture gives up LAW-0124's freely ordered bit flips. Its path has a preferred spatial order and admits reversals. It does not derive time from timeless microscopic ingredients.

### What the apparatus can touch

1. Edges 0 through r−1 compare Aᵢ, copy it and charge a selector σᵢ from one initially full cell. A and σ have independent degenerate sign labels. The policies are copy, reverse, fixed positive and a fair independent choice. Give each policy the same prepared references, cells, blanks and random bits. Unused random bits remain in the apparatus.
2. The next four edges per forecast apply three tag phases and then the fourth phase, Bᵢ comparison and payout. A positive σᵢBᵢ raises the load by one and lowers the stake by one. A negative value reverses this. The stake and load start at r each, have levels 0 through 2r and spacing J. Conditioned on the retained signs this is a one-step partial shift with adjoint return. No reachable forward input wraps at an end. No target touches the programmed selector before it is set.
3. At site b the load is 2K and stake 2r−2K, with K agreements. The only source-to-carrier interaction is
   $$U_b=\sum_{\ell>r}|\ell-1,e\rangle\langle\ell,g|.$$
   This is an engineered surplus guard, not a deduction from conservation. It protects the initial load against further expenditure on a task. A loss in forecasting can already have reduced that load. The inverse requires an excited carrier and the shifted load level. With insufficient funds the path ends at b.
4. The carrier moves d links without changing charge. On the central edge L−1→L the only receiver term on the prepared sector is
   $$U_{L-1}=|g,+1,-1\rangle\langle e,0,0|.$$
   These are two initially stationary axial rotors. Supply inertias satisfying ℏ²(1/I₁+1/I₂)/2=J. The receiver sees an excitation, not the words, selectors, stake or distance. Gates further down the tail preserve both windings. A carrier can travel through the tail even in its internal ground state. The inverse central hop removes the angular momenta and returns the excitation. The tail is a reversible retention mechanism, with no sink.
5. A successful transfer has load 2K−1, stake 2r−2K and one unit in flight or in the rotor pair. Before emission only the first two stores hold that energy. Each retained selector costs one cell quantum. The four-level comparator has four quanta per pair including its signal. The static support fixes orientation and slot positions. A full Hamiltonian includes the hopping and any onsite energy. The initially localized state has a kinetic energy spread, even for fixed bare energy.

This is a conservative action on a distinct body. It is not a demonstration that information creates energy, that bookkeeping alone supplies a useful force or that the device can drive an unlimited sequence of external tasks.

### The sign calibration

Use LAW-0124's two resonant four-level ladders with amplitudes cⱼ=√(2/5) sin((j+1)π/5) on occupations (j,3−j) and one balanced shared excitation. Each comparator fills the local ladder at fixed total excitation, leaves excess in the signal and emits the two signs a with amplitude aˢ/√2 for incoming signal bit s. Neighboring reference amplitudes interfere. At relative phase z, P(A=a,B=b)=(1+abV Re z)/4, with V=Σcⱼcⱼ₊₁=cos(π/5). This needs a shared phase. [Amplitude verification](instrument.py) retains spilled quanta. [Two axes](phase.csv) use bypass phases 1 and −i. The reduced signal audit in [lifted.py](lifted.py) realizes the same real-axis channels with a smaller two-path preparation. It tests the rail independently of the full ladder implementation.

The four tags form a fair binary Markov word with adjacent correlation ρ=3/5. Independent bond signs make the word product Z have mean ρ². With separate references and independent words the single success probability is p=(1+Vρ²)/2. Flat transport gives no selection by sign within the passing group. Independent B signs are fair, so a fixed actuator and a separate randomized actuator both have success probability 1/2. Reversing the actuator gives 1−p. The [calibration analysis](calibration.md) separates the assumptions behind these conclusions.

## Why the action comes before erasure

Every nearest-neighbor path from 0 into the second half crosses all selector edges, then all payout edges, then the emission edge, then the receiver. From the first charge to the motor there are d+1 more edges. On any route back to a selector, an inverse receiver exchange must occur first. This is a property of the generator and the initial ready sector. Coherent histories are not sampled as classical trajectories. A selector copy can be uncomputed by the inverse operation while residual information remains in other degrees of freedom. There is no assumption of irreversible destruction of global information.

Pull each input vector through the product of prefix operations to the settlement vertex. Split by the orthogonal projections 2K>r and 2K≤r there. Propagate those two subspaces back along the prefix by its adjoints. Each prefix is isometric on the reachable sectors. In particular one can use a full unitary completion of the signal stations, and at step i the partial payout maps the reachable charge interval [r−i+1,r+i−1] within range. The eligibility projector is diagonal in the retained histories, so pulling it back never requires an illegal charge. The two subspaces remain orthogonal at every shared vertex. On the passing subspace the carrier and rotor edges are isometries, while on the blocked subspace they vanish. This conjugates the evolution to two scalar rails tensored with the corresponding internal labels. No measurement at settlement is required. Interference on return is allowed. An extra, untracked exit or dynamic mixing of channels invalidates this reduction.

**Pointwise prediction.** For a policy with eligibility Q=P(K>r/2), write F for the right-half occupation of the scalar active rail from its endpoint. Then

$$P(\text{rotors energized})=QF,\qquad
\langle L_1\rangle=\hbar QF=-\langle L_2\rangle.$$

This holds at every parameter, and under any common mixture of parameters. Whenever the blind motor has nonzero weight, the ratio of the two torques' integrated angular impulses, equivalently final mean angular momenta from rest, is Q_copy/Q_blind. The apparatus never reads F. At four forecasts the ratio is 1.776699. At zero weight the unnormalized identity remains meaningful. An external stream, a first-hit counter or repeated projective arrivals are absent.

## The finite opportunity theorem

Any connected real symmetric tridiagonal rail with reflection-symmetric onsite terms and hopping magnitudes has simple eigenvalues. Remove static hopping phases by a vertex phase choice. Given an eigenvalue, the first component fixes the next and every subsequent component by the three-term recurrence. A zero first component would make the whole vector vanish. Reflection thus acts on each eigenvector by a sign, so exactly half its probability lies on either side of the central edge. Dephase by projecting onto each distinct full energy, retaining degenerate subspaces. The motor observable is identity on the right active payload and zero on the blocked one, so coincidences between rails or payload degeneracies introduce no extra term. The result is **Q/2 per launch**. This also holds for any stationary state within the admitted sectors with active weight Q. Such a state alone cannot establish that the launch occurred. On the uniform N-site active rail the endpoint launch gives 3/[2(N+1)] at either end and 1/(N+1) at each interior site by the sine sums. Apply the same formula to the shorter b+1 site blocked rail for the [status ledger](ledger.csv).

The dephased result equals an infinite uniform parameter average. It does not guarantee a finite deadline. For every stationary density ρ, Tr(ρ i[H,H_rot]/ℏ)=0 by cyclicity. The instantaneous derivative of motor energy equals J times central probability current in physical units. [Numerical checks](motion.csv) use τ=Jt/ℏ and energies in J. Positive winding and stored energy coexist with zero mean power. A timed interpretation and a relationally described record are compatible with the same equation.
