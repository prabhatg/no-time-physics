# Physical audit · What remains after removing the carriers?

The independent reviewer received the rectangular transport and memory question and the spin-one proposal. No target readings or primary code were used. [Checks](physicalcheck.py) and [results](physicalcheck.log) are finite witnesses. The bounds below are analytical.

## Attack on simultaneous recoil

At each ordinary site replace the proposed position label $j$ by an internal register with orthonormal basis $|j\rangle$. Implement the same shifts as reversible updates of that register, and couple two carriers with $\sum_j P_j\otimes P_j$ where $P_j=|j\rangle\langle j|$. This is a change of mode names, extending to identical particles by relabeling creation operators. It copies coherent superpositions, every collision and the whole third-probe interaction if its label is also available. There is no need to store the route history. At fixed ordinary position a register of dimension $M$ per carrier suffices for $M$ distinguishable extra addresses. For deterministic equality tests against any fresh query, it is necessary in the absence of another channel. Each query must accept one support with certainty and annihilate every other one.

For example, swap the longitudinal momenta of two equal-mass distinguishable packets exactly on label agreement. With incident momenta $p,-p$ the probe then receives $2p$ and its partner $-2p$. The controlled swap is unitary and commutes with total momentum and free kinetic energy for degenerate labels. A recoil detector on just one partner would still give the same record in both descriptions. Trap motion, shifts, spin splittings, detector reset and support forces cost work or momentum separately. This example supplies no metric or gravitational backreaction.

## A delayed collision and a sharp resource test

Write a random address $j$ by collision with a target initially in a known state. For example the rectangles $a^j b a^{-j} b^{-1}$ in the step-two example can write $j$ at the same ordinary endpoint. A successful write must leave an accessible marker. Extract every original writer, isolate its waste and disable feedback. Only then generate a query $k$. Send a new probe and record a recoil in a fixed acceptance band. Equalize launch windows, route counts by padding, energies and final spin. Mask timing, photons, charges and trap excitations. Change wait durations and reverse the route. Calibrate no writer, a deliberately retained marker and a target reset. Empty space without an imprint predicts no retrieval even if the position is real.

Let $M\ge2$ count the challenged addresses. Let $D$ bound the dimension of **all** registers bridging extraction and readout, conditional on any shared classical randomness independent of the challenge. Include entangled side systems, control fields, correlated references, leaked labels and future-accessible waste. A fresh detector state independent of that cut is free. Conditional recoil probabilities are $p_{jk}=\mathrm{tr}(\rho_j E_k)$ with $0\le E_k\le I$. Only $k$ reaches the reader. Count lost preparations, ambiguous hits and no-clicks in the denominator, with one predeclared binary rule and a separate log of every failure category. For averages $h$ over diagonal and $f$ over off-diagonal pairs, set $t=h+(M-1)f$. For $0<t<M$,

$$
D\ge 1+\frac{(M-1)^2(h-f)^2}{t(M-t)} .
$$

Write $S=\sum_j\rho_j$, $\bar E=\sum_j E_j/M$. Center the two lists $S^{-1/2}(\rho_j-S/M)$ and $S^{1/2}(E_j-\bar E)$, using the inverse on the support. Their summed Hilbert–Schmidt pairing is $Mh-t$. The first sum of squared norms is at most $D-1$ by $\rho_j^2\le\rho_j$. The second is at most $Mt-t^2$ by $E_j^2\le E_j$ and $\mathrm{tr}(S\bar E^2)\ge t^2/M$. Apply Cauchy–Schwarz. The equivalent ellipse in $(h,f)$ is convex, so the bound tolerates shared independent randomness. The endpoints $t=0,M$ are constant readers.

At $h=1$ the minimum $f$ for $D\le M$ is $(M-D)/(D(M-1))$. Use normalized columns of the first $D$ Fourier rows, with matched projectors as effects. Their sum is $M I/D$. A label register in fixed space saturates the quantum limit. No surviving register gives $h=f$. Leakage can mimic a positive gap. With four addresses and 1,024 independent uniform launches each in the same and different classes, a hypothetical perfect result gives $D\ge3.383$, hence at least four states. Use simultaneous one-sided Hoeffding errors $\sqrt{\log(40)/2048}$ at joint 95% confidence, worst at smallest $h$ and largest $f$. This is a design example only.

## Stronger challenge with many independent writes

Write independent fair bits at $M$ addresses, evacuate the writers and read the complete word in randomized order. Any such probe sequence is a single measurement with word effects $F_x$ on the surviving register. Per-launch exact retrieval obeys

$$
p_{\rm word}=2^{-M}\sum_x\mathrm{tr}(\rho_xF_x)\le\min(1,D/2^M).
$$

The trace bound follows from $\rho_x\le I$ and $\sum F_x\le I$. A table storing $D$ codewords reaches the bound for $D\le2^M$. If only a uniformly chosen bit can be read, let $p$ be its binary success rate and $S_0$ the mean state. Define $T_i=\mathbb E_x(-1)^{x_i}\rho_x$. Orthogonality of the bit signs and the constant gives $\sum_i\|S_0^{-1/2}T_i\|_2^2\le D-1$ by Bessel's inequality. Pair with the signed reader observables weighted by $S_0^{1/2}$, each of squared norm at most one. Thus $2p-1\le\sqrt{(D-1)/M}$. The single-bit bound can be loose. Applying the full-word bound to separate incompatible single-bit measurements would be invalid.

**Disposition.** An independent delayed effect can rule out memory restricted to extracted carriers. Its storage bill is identical for a bank of localized markers and a sufficiently large fixed-space register. A test of spatial separation additionally needs an independently calibrated constraint on which controls can reach which register, for example a finite propagation budget and two remote readers. Bringing in surveyed lengths and deadlines supplies geometry and time to that test. Likewise a spin-one interaction matrix can challenge a particular diagonal contact encoding. Interpreting its rank as a count of persistent independent marker memories would require the delayed experiment above.
