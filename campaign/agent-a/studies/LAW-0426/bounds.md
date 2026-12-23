# Minimum integrated coupling for one perfect classical bit

[Decision recorded before verification](gate.md) · [Proof reductions](Work.lean) · [Matrix implementation](channels.py) · [Results](channels.log) · [Peak constraint](peak.md)

## Precise resource model

Use a finite-dimensional Hilbert space, including local memories, ancillas and any purification, with a fixed split $P+Q=I$. P means absent link, Q means the active sector. Both bit preparations have support only in P. A fair input is independent of all pre-release resources. The full Hamiltonian is one physical law. A control conditioned on the bit must be implemented by coupling to the sender's register. There is no separately supplied bit at the receiver.

With only the block-diagonal Hamiltonian $PHP+QHQ$, the receiver's unconditional record must have the same distribution under either bit. In particular the P block cannot transmit the bit on its own. This condition must also hold for the chosen final binary measurement. Allow arbitrary finite piecewise smooth blocks within that restriction. Charge only

$$
S=\int_0^T\|QH(t)P\|_{\rm op}\,dt/\hbar.
$$

We compare protocols of cost **at most** S. Other resources, including diagonal energies, degeneracies, the sector definition, phase reference, engineering of a pulse and detection, are not charged by S. A time-varying choice of P could hide an interaction in the moving basis. Forbid that or include its connection term. S is a dimensionless sector-transition budget. It is neither the norm of a uniquely defined spatial interaction nor an energy dissipated. A nonzero S need not convey any information.

Work in the interaction picture of the two diagonal blocks. Write the accumulated action as s. Flat parts of this parametrization contribute no interaction-picture change. In this frame the generator has only off-diagonal blocks of norm at most one per action unit. An initial mixture can be purified with a passive environment. For averaging, stack the two normalized states with orthogonal **mathematical** input labels and weights $1/\sqrt2$. The estimator cannot read these labels. The stacked state $\Psi$ has unit norm. Its P component $z=P\Psi$ satisfies

$$
\|z'\|^2\leq \|Q\Psi\|^2=1-\|z\|^2.
$$

The final receiver measurement is pulled back by the diagonal evolution to a fixed two-outcome measurement in this picture. On the mathematical stack let E score a correct guess by applying each bit's corresponding receiver effect. By the no-signal reference assumption, its initial mean is 1/2. This works with an asymmetric guessing rule, local memory and shared entanglement. Counting the full outcome is essential.

## Three optimal success curves

For each row use the expression up to the stated threshold and one thereafter.

|Allowed output|Maximum mean success|First S giving certainty|
|---|---|---:|
|Coherence between sectors accessible|$\sin^2(\pi/4+S)$|$\pi/4$|
|Receiver effects commute with P|$\sin^2\!\sqrt{S^2+\pi^2/16}$|$\pi\sqrt3/4$|
|Return to P with probability one|$\sin^2(\pi/4+\pi-\sqrt{\pi^2-S^2})$|$\pi\sqrt7/4$|

Coherent readout can measure a relative phase at the end. The second row excludes that measurement while allowing coherent evolution. The third row permits any final readout but requires Q to be unoccupied for both letters. Returning to P does not erase a receiver memory inside P. An irreversible record of a new edge, continuously monitored dynamics, or a cost for all diagonal controls would be different problems.

### Coherent readout

Map the full stack to the pair of lengths $(\|\sqrt E\Psi\|,\|\sqrt{I-E}\Psi\|)$. This map is nonexpanding because the loss in each norm difference is bounded by the norm of the difference and the two effects sum to I. The pair lies on the unit quarter circle, starts at $(1,1)/\sqrt2$ and has speed at most one. The arc length to certainty is π/4. Equality is attained with a sender-controlled sign of the Pauli Y rotation between a local blank and active level. The receiver states are $\cos S|P\rangle\pm\sin S|Q\rangle$. Measuring in the sum/difference basis implements the optimum. The local phase reference is a physical resource.

### The disk inequality

Apply the same pair-of-lengths map to z alone, with the two compressed effects on P. Write $X=(X_c,X_w)$ for the resulting correct and wrong amplitudes. Then
$\|X\|^2=\|z\|^2$ and $\|X'\|^2+\|X\|^2\le1$ almost everywhere. The initial direction is at angle π/4 from the correct axis. For block-diagonal effects the full error is at least $X_w^2$. At exact return the compressed score is the entire score, even for a coherent detector.

Rotate a test unit vector u from $X(0)$ at constant angular speed w, and let v be the positive quarter-turn of u. Put $f=u\cdot X$, $b=v\cdot X$, $h=u\cdot X'$. The simple inequality driving both bounds is

$$
f'=h+wb,\qquad
(f')^2\le(1+w^2)(h^2+b^2)\le(1+w^2)(1-f^2).
$$

Consequently $\arccos f(S)\le S\sqrt{1+w^2}$. To justify endpoints, apply the bound to $rf$ with $0<r<1$, integrate, then let r increase to one. The initial offset $\arccos r$ tends to zero. Norms of vanishing components may have corners. The paths are absolutely continuous, the regularized arccos is Lipschitz on their ranges and the derivative inequality holds almost everywhere. [Lean](Work.lean) checks the quadratic inequality, regularization, scalar derivative comparison and the mean-value step on smooth intervals. Passing to absolutely continuous paths and the endpoint limit is analytical.

### Readout that cannot mix sectors

For S>0 choose $wS=\pi/4$, so u ends on the wrong axis. Until $S\sqrt{1+w^2}=\pi/2$ we have
$X_w(S)\ge\cos\sqrt{S^2+\pi^2/16}\ge0$.
Square to obtain the second row. At S=0 the initial success is one half.

### Return to the empty sector

At return X is again on the unit circle. Let α be the unsigned angle from its initial direction, at most π/4. Rotate the test vector to the direction opposite the final X along the shorter arc, so $|w|S=\pi-\alpha$. Now $f(S)=-1$, hence

$$
\pi^2\le S^2+(\pi-\alpha)^2,
\qquad
S^2\ge\alpha(2\pi-\alpha).
$$

Success is largest when the arc goes toward the correct axis. Solving for the largest possible α gives the third row. This proof needs return only for the two prepared inputs. It does not require a prescribed cyclic gate on an entire code subspace.

## Attainment with a constant, energy-conserving Hamiltonian

For either sector-preserving or returned readout, give B two P states $|0\rangle,|1\rangle$, initially $|+\rangle$, and four Q states $|x,j\rangle$ for $x=0,1$ and $j=\pm1$. Write $b_j=(|0\rangle-ij|1\rangle)/\sqrt2$, $\sigma_x=(-1)^x$. A retains its classical bit in an orthogonal register. In units of $\hbar g$ the Hamiltonian has zero P block, Q energies $-2j\sigma_x w$ on the states labeled by x,j, and includes

$$
\sum_{x,j}|x\rangle\langle x|_A\otimes
\left(|x,j\rangle\langle b_j|+|b_j\rangle\langle x,j|\right)_B .
$$

All Q energies are present independent of the actual bit. The **cross interaction is explicit**. For fixed x the two selected 2-by-2 blocks have diagonal entries $0,-2j\sigma_x w$ and real off-diagonal entries 1. Unused Q levels do not participate. The transition block has operator norm one. The readout time is $T=S/g$. Energy conservation here means constant total H throughout the evolution. The initial mean is zero in the chosen energy convention and its variance is $(\hbar g)^2$. All eigenvalues can be shifted together. No switching, reset or measurement work follows from this conservation statement.

Set $\kappa=\sqrt{1+w^2}$, $c=\cos(\kappa s)$, $q=\sin(\kappa s)/\kappa$. The P component along $b_j$ is its initial amplitude multiplied by $e^{ij\sigma_x ws}(c-ij\sigma_x wq)$. Thus $P_Q=q^2$. Equivalently the real P vector is $c\,u-\sigma_x wq\,v$ with u starting at the equal superposition and rotating at $\sigma_x w$, v its positive quarter-turn. Its derivative is $-q u$.

* For sector-preserving readout take $wS=\pi/4$. The final u points along the wrong answer for each bit. The wrong amplitude is c. Q has orthogonal labels x. The receiver can read those labels or use the computational basis in P. This attains the bound. At the first perfect point the active population is 3/4.
* For return take $wS=\sqrt{\pi^2-S^2}$. At the end $q=0$ and $c=-1$. The two final P states have rotated by opposite angles of magnitude $\alpha=\pi-\sqrt{\pi^2-S^2}$ toward their correct axes. At the first perfect point they are orthogonal. The active probability is then zero at both endpoints and $7/16$ at the midpoint. Small S for this family requires large detuning relative to g. Diagonal energy is free only in the stated cost.

[Matrix verification](channels.log) exponentiates the full sender-controlled Hamiltonians, traces out the sender, removes inaccessible coherences for the second row, and uses eigenvalues to compute the optimal binary success. It also checks unitarity, transition norm, mean energy and final populations. In this example complete dephasing between P and Q at the return midpoint leaves the bit perfectly readable but gives final Q probability 63/128. The original record has changed. A witness run interrupted for readout cannot simply substitute for an uninterrupted run.

## Scope

The thresholds are conditional speed limits for communication with a specified off-diagonal transition budget. Their mathematical ingredients overlap with earlier three-level control and holonomic bounds. No priority for those constants is claimed. The extension to a receiver's bit error, its restriction on readout, and the [peak-population analysis](peak.md) are the deductions being tested here. Neither the projectors nor g, T or w are predicted by an event order. Assigning a Hamiltonian to this split already supplies the capacity for contact.
