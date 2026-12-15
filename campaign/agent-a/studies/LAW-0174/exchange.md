# Two sources, the same force and different quantum interference

**CONDITIONAL dynamics.** Let X_i be a linear combination of input field quadratures in the interaction picture of a fixed network. At event i apply $\exp(i j_i X_i)$ for a real current. Take a centered Gaussian state with symmetrized covariance V, $[X_i,X_j]=iD_{ij}$ and $V+iD/2\succeq0$. The current may contain two independently controlled probe histories. A fixed common ordering at one event is part of its specified vertex. At incomparable vertices require the operations to commute.

## Response rather than correlation

**VERIFIED.** For two source histories define $\delta=j_+-j_-$, $\bar j=(j_++j_-)/2$ and $R_{ij}=-D_{ij}$ for j earlier than i, zero otherwise. Moving the earlier exponentials to the right gives the chronological phase $j^TRj/2$. In the trace the second branch runs backwards and adds a cross commutator. The influence is

$$
\mathcal F[j_+,j_-]=\mathrm{Tr}(U_+\rho U_-^\dagger)
=\exp\{i\delta^T R\bar j-\delta^T V\delta/2\}.
$$

This normalizes to one at every equal history. Differentiating the imaginary log with respect to the difference and then the common current gives the retarded response. Ordinary spacelike covariance alone cannot signal. With the metric held fixed the zero-point phase cancels exactly. This formula does not compare two different geometries. [Direct evaluation](channels.py) compares Weyl products and response kernels, checks positive branch matrices and retains both gains.

**VERIFIED finite gate.** [All 407 naturally labelled orders](orders.dat) and [6,389 extensions](orders.log) through five events. The inventory has a possible wire for each oriented pair. The tail impulse goes into every outgoing candidate. Even idle tails contribute variance. Only a causally later head reads a mode. The state and couplings are fixed before the two sources. In the link control use x and the rotated $x\cos c+p\sin c$ divided by $\sqrt{\sin c}$. The susceptibility is the link matrix in future-row convention. In the weighted test use x and $+b_n p$, so $[b_n p,x]=-ib_n$ and the gain is $+b_n$. This corrects the negative sign proposed in the [exploratory protocol](readout.md). The original signed commutator convention in LAW-0173 used a minus at the tip. It is the response convention here that requires the plus sign.

**VERIFIED checks.** For all extensions the code recomputes the interval count from available predecessors, the phase generator per pair, both response matrices and both covariances. All agree, with zero forbidden transfer. The table also verifies ordering of 106 four-hit chains and 9,905 disjoint pair assignments counted with extension multiplicity. On a chain the relative hit order is unique, and on separate oscillators the cross commutator is zero even for a preshared state. Reusing a past register fails on 237 of the 357 five-event orders for update-order independence, 305 for spacelike transfer and 356 for writing backwards, matching [B #380](https://github.com/prabhatg/no-time-physics/pull/380). This tests sources on a fixed order. It does not prove a covariant superposition of orders or the stronger probabilistic Bell causality condition of sequential growth.

## A quantitative obstruction with fresh carriers

**VERIFIED theorem.** Each fresh oscillator or independent block meets a source once, then a receiver once by controlled displacements, and is discarded. The sender and receiver branch variables range over 0 and 1. For the e-th block let $A_e,B_e$ be the two quadrature variances including coupling strengths, and $g_e$ the signed gain. The uncertainty inequality gives $A_e B_e\ge g_e^2/4$. Thus $A_e+B_e\ge |g_e|$. If the two sums over opposite directions equal θ, the individual coherences with the other branch held fixed satisfy

$$
V_A V_B=\exp[-\tfrac12\sum_e(A_e+B_e)]\le e^{-|\theta|}.
$$

Here Gaussian statistics and independence matter. Determine the unwrapped θ by a coupling sweep. Local phase offsets and extra independent dephasing cannot increase the bound. At θ=π even ideal fresh Gaussian wires allow at most **.043214**. One cannot declare that this bound applies to general quantized fields with memory.

**VERIFIED stronger qualitative result.** For the last contact $\exp(iq_B Y)$, tracing out the wire is equivalent to measuring Y on that wire after the sender and applying the corresponding local phase to B. The outcome distribution and conditional state of the sender arise from a local instrument. The receiver needs only a classical message. Independent directed wires, no coherent return and fixed commuting branch controls admit such a decomposition for each wire. Hence no initially separable sources become entangled in the unconditioned output. This argument also covers fresh non-Gaussian blocks. It does not cover multiple noncommuting receiver contacts, an untraced bus, or measurements that coherently recombine outgoing wires. Related results include [Simidzija et al.](https://arxiv.org/abs/1803.11214) and the different [classical channel gravity model](https://arxiv.org/abs/1401.0946).

## Preshared entanglement with a phase budget

**CONDITIONAL rival.** Let the two independent directions use kicks in x then p of strength $\sqrt{\theta}$, with $\theta>0$. Their aggregate source observables are proportional to $x_1+p_2$ and $x_2+p_1$. They commute. A rotated two-mode squeezed vacuum gives their variances $e^{-2r}$ before the common gain. The influence has reciprocal phase $\theta(q_Aq_B-q_A'q_B')$ and equal individual coherence $v=\exp(-\theta e^{-2r}/2)$. For an input $|++\rangle$ and θ=π the least partial-transpose eigenvalue is $(1-2v-v^2)/4$ by diagonalization. Entanglement requires $r>.288928$, or occupation above .085828 per wire. The local generator then exceeds its vacuum slope by over **17.16%**. With a 1% independent derivative budget the occupation ceiling is .005.

**VERIFIED non-Gaussian extension.** For the same two active modes, same kicks and no initial probe correlations, any state with both occupations below .005 has vacuum probability at least .99. Its trace distance to vacuum is at most .1, including the effect of tracing any inaccessible purifiers. The same bound holds on the two-qubit output by contractivity. For any normalized two-qubit vector with Schmidt coefficients a,b the partial transpose of its projector has spectrum $a^2,b^2,\pm ab$. Its spectral range is at most $(1+\sqrt2)/2$. The baseline partial-transpose minimum .135257 can therefore decrease by at most .120711. The remaining gap is **at least .014546**. Positivity of partial transpose suffices for separability here. A common-angle pulse alone does not bound each occupation, as the [horizon audit](cut/README.md) shows.

## What escapes

**VERIFIED exact rival.** Take one transported oscillator with four contacts along a future-directed chain A,B,A,B. Use quadratures $a x,b p,-a x,-b p$ multiplied by the respective probe projectors. The four ordered translations return the oscillator exactly and leave $\exp(iab\,q_Aq_B)$. This is a standard [geometric bus operation](https://arxiv.org/abs/quant-ph/0509202). The same reciprocal response can coexist with perfect coherence. There is no returned signal to an earlier event. A later encounter with the same mass is a different event. The memory must meet both probes twice, with each leg in the future cone. No two-mass gravitational memory channel is derived here.

| **VERIFIED numeric** at nominal π | Individual coherence | Negativity | Residual quanta, largest branch |
|---|---:|---:|---:|
| Fresh directions | .207880 | 0 | 6.28319 |
| Preshared, r=1 | .808492 | .317661 | 6.28319 above initial |
| Exact return | 1 | .5 | 0 |
| Both return kicks 1% too large | .999921 | .499859 | .000314 |

**VERIFIED accounting.** [Log](channels.log). The mismatch changes the two gains as well. A matched experiment must measure both. The ideal loop temporarily carries up to θ coherent quanta for equal amplitudes with both projectors on. Displacements require a work source, phase control and momentum recoil on the drive. With oscillator energy $\hbar\omega$ per quantum the net coherent energy increment is that factor times the residual count. Returning the oscillator does not account for the controller's external work or erase records for free. This circuit respects the tested signal constraint. It is not a closed conserved gravitational stress model.

**CONDITIONAL physical scale.** In a [two-mass phase experiment](https://arxiv.org/abs/1707.06050) take equal masses $10^{-14}$ kg, parallel branches, like-branch distance 200 μm and unlike distance $\sqrt2$ times that. For a static Newton benchmark the phase invariant after cancelling local phases is $2Gm^2t(1-1/\sqrt2)/(\hbar d)$. With the laboratory G inserted, the rate is .18537 rad/s, or **16.95 s to π**. This is an illustration, not an instrument sensitivity estimate. Supports, ramp times, electrostatic backgrounds, free-fall motion and radiative losses are absent. Probes must be isolated from other mediators. Test individual coherence in separate fixed-partner preparations, with local phases cancelled and no matching of final readings. A lower confidence limit on the product above the bound would reject this fresh-wire model even without full entanglement tomography. Unknown common phase noise, lost runs and ordinary electromagnetic mediation need their own controls.
