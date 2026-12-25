# Independent physical audit · LAW-0483

The reviewer received the proposed intertwining of kicks with rotations, the central error law, the two endpoint CHSH expression and the intended experiments. No target readings, scores or implementation were used. [Independent calculation](physicalcheck.py) and [output](physicalcheck.log) compare spin multiplicities with exact sphere integrals. The extra spin-one bound below is an analytical sensitivity check. It was developed separately from the primary protocol.

## Where a rotation enters

A simultaneous change of basis of state, control and readout leaves every probability unchanged. The proposed error must rotate a spin **relative** to a control. The following bounds require the conditional state after heralding to face fresh independent local channels before the settings produce outcomes. They also hold with independent rotations applied to the final binary effects instead. Conditioning on every admitted history must preserve the channel and setting independence. Count all assigned outcomes, including those from failed readouts. No outcome or setting may select the retained sample. A spin carried by an auxiliary system that escapes the channel invalidates the bound.

For a genuine doublet the averaged rotation contracts a traceless analyzer by $\eta=M/(M+2)$. The two independent channels multiply each correlation by $\eta^2$. For arbitrary binary qubit measurements the bound becomes $\max(2,2\sqrt{2}\eta^2)$. Extreme binary effects are projectors. A constant setting commutes with its partner and gives the classical bound. All other extreme qubit settings have zero trace.

Some experiments encode a qubit in two levels of a triplet. A real rotation can transfer population into the third level. To apply the doublet result one must independently justify a rotation of **logical** axes. An alternative physical prediction follows for actual rotations on the full irreducible spin space.

## Exact threshold on an irreducible spin

Take $J>0$ with $\hbar=1$. Under Haar measure, the image $n=gz$ of a fixed axis is uniform on the sphere. With $x=(1+z\cdot n)/2$, the upper-left spinor amplitude is $\sqrt{x}e^{i\phi}$ with uniform phase. Weighting by $(\mathrm{Tr}(g)/2)^{2M}$ and integrating over $\phi$ gives density $(M+1)x^M$ relative to the uniform sphere measure. The success fraction of literal all-pass filtering of Haar samples is $\binom{2M}{M}/[4^M(M+1)]$ per endpoint, before detector losses.

For $M\le 2J$, identify spin $J$ with the symmetric space of $2J$ spin halves. Trace down to $M$ halves, measure the coherent-state POVM with density $(M+1)|M/2,n\rangle\langle M/2,n|$, and prepare $|J,n\rangle$. For every coherent input $|J,z\rangle$ this produces exactly the direction law above. Coherent projectors span the operator space. Indeed, in a complex stereographic coordinate the unnormalized expectation polynomial has a separate monomial in that coordinate and its conjugate for each matrix entry. Thus the complete channel breaks entanglement.

Conversely, apply the channel to one half of a normalized maximally entangled spin pair. The expectation of $\sum_i J_i\otimes J_i^{T}$ is $\eta J(J+1)$, whereas every separable state has expectation at most $J^2$ by the polarization bound. Thus $M>2J$ precludes entanglement breaking. This threshold alone does not guarantee a Bell violation.

## A stronger CHSH ceiling for a pair of triplets

Assume each party has a single spin-one carrier, arbitrary binary readout, no joint side channel, and the same independent error law. Define

$$
q=\frac{M(M-1)}{(M+2)(M+3)},\qquad b=\frac{1-q}{3}.
$$

The real Cartesian basis for spin one splits matrices into scalar, antisymmetric and symmetric traceless parts. Their multipliers are $1,\eta,q$. A rank-one projector $P$ maps to

$$
E(P)=bI+\frac{\eta+q}{2}P+\frac{q-\eta}{2}P^*,
$$

where the star denotes entrywise conjugation. Its eigenvalues lie between $b+(q-\eta)/2$ and $b+(q+\eta)/2$. Consequently each nonconstant extreme binary observable after averaging is of the form $\pm b I+\eta X$ with $-I\le X\le I$. This includes rank-two projectors by complementation. Enlarging to all such $X$ preserves an upper bound. Each observable is a contraction since $b+\eta\le1$.

Maximize over the enlarged domain. Multilinearity permits reflections for the four $X$ operators. Two reflections on each side split into common invariant blocks of dimension at most two by diagonalizing their product and pairing conjugate phases. The CHSH average is a convex mixture over pairs of blocks. Commuting blocks give at most 2. Otherwise take a pure two-qubit state with Schmidt amplitudes $\cos t,\sin t$, and set $s=\sin 2t$. Its traceless correlation matrix has singular values $1,s,s$, so the reflection part contributes at most $2\eta^2\sqrt{1+s^2}$ by optimizing the orthogonal sum and difference of the second pair of axes. Each local Bloch length is $\sqrt{1-s^2}$. For either choice of bias signs only one sum or difference survives per side. The two linear terms contribute at most $4b\eta\sqrt{1-s^2}$ and the constants at most $2b^2$. Cauchy–Schwarz on $(\sqrt{1+s^2},\sqrt{1-s^2})$ now gives

$$
|S|\le\max\left(2,2[\sqrt{2}\eta\sqrt{\eta^2+4b^2}+b^2]\right).
$$

This ceiling remains 2 through $M=7$ and reaches 2.00937 rounded up at $M=8$. No claim of tightness for $M\ge8$. A fixed local encoding, leakage within the triplet and arbitrary rotations inside the subsequent readout are allowed. The assumption that the physical spin actually undergoes this channel is still necessary.

## What survives the same calibration

- **Correlated preparation.** Use the same random rotation at both ends in a common transported frame. All single-endpoint process tests agree exactly. The singlet is invariant and attains the ideal CHSH maximum. Shared randomness in the common past suffices. Compare simultaneous calibration residuals in transported axes with residuals from scrambled pairs. In an ideal singlet run, mixing a fraction $c$ of common rotations into independent draws gives visibility $c+(1-c)\eta^2$.
- **Ordinary noise.** A fixed background with the identical random channel reproduces the entire data law. An isotropic diffusion tuned to the same vector contraction gives quadrupole factor $\eta^3$ instead of $q$. Use a spin-one alignment tensor or two probes crossing the same realization. Independent errors on two separate spin halves would measure another channel. If a rival matches both ranks, an independently calibrated spin of at least $3/2$ can test rank three. No rank measurement distinguishes a rival copying the entire kernel.
- **Conservation and cost.** A random unitary is trace preserving, unital and local. For a fixed Zeeman Hamiltonian proportional to $J_z$, it changes the mean Zeeman energy by $(\eta-1)\langle H_Z\rangle$ and transfers mean angular momentum $(1-\eta)\langle\mathbf J\rangle$ to a compensator. A real apparatus needs fields, support, recoil, reset and a clock for the controls. If the effect is only miscalibration of the analyzer, use the apparatus work ledger instead of imputing free particle heating. Actual repeated filtering consumes fresh preparations, success flags and discarded trials. For $M=1$ two independent filters retain only $1/16$ of candidate pairs. A postulated normalized noise law incurs no such observed filter loss by definition. Neither interpretation supplies a closed dynamics of the compensator or gravitational backreaction.
- **Scope.** The kick intertwiner constrains noiseless relative transport. A fresh mismatch would contradict exact intertwining for the same records. Keep it at the comparison step or supply a modified dynamics. Bell correlations do not identify the origin of length, the elapsed time between comparisons, or a geometric value of $M$. Repeating a trial with different waiting times at fixed comparison count tests extra time-dependent dephasing.
