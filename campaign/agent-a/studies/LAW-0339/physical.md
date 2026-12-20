# Physical review · Can a quantum experiment distinguish the geometry feedback from noise?

[Independent protocol](physical-plan.md) · [Calculation](physical.py) · [Numerical results](physical.log)

I received the [common design](plan.md) before seeing any scores. I used a separate two-event calculation. The energy-conserving preparation is a follow-up registered after the first interference and work estimates. All values below are model predictions. No physical Bell data were collected.

**The marginal port is insufficient.** For any complex overlap of magnitude s and argument φ, a classical phase shifter selecting φ or φ+π with probabilities $(1+s)/2$ and $(1-s)/2$ gives the same port fringe at every setting. Independent copies give the same powers of the overlap. In a fixed geometry, the vacuum Wigner law is positive and the dynamics are symplectic. Drawing independent classical Gaussian position and momentum samples and applying exactly these linear maps reproduces quadrature statistics, including linear impulse response under the corresponding canonical transformation. Commutator algebra alone gives no operational rejection of that model. A joint measurement of the geometry bit and matter can do more.

## Two events and one extra measurement choice per side

Keep the same two physical oscillator identities in a superposition of P (antichain) and Q (chain), with $c=8/9$. The chain translates the second coordinate by $c x_1$. Both histories use the design's phase. In position coordinates the two branches have amplitudes

$$
\psi_c(x,y)=\pi^{-1/2}\exp[-(x^2+(y-cx)^2)/2+i(x^2+y^2-cxy)/2]
$$

with c set to zero for P. The one-copy overlap is $a=(1+5c^2/16+i c^2/4)^{-1/2}$. Direct polar integration gives $.8872568402-.0698423014i$ and agrees with the determinant within $10^{-20}$. For S copies, remove $S\arg a$ with an independently calibrated path phase. Denote the normalized product states by P and Q, so $\langle P|Q\rangle=s=|a|^S$. The source prepares the joint state $(|0\rangle P+|1\rangle Q)/\sqrt2$. Allow a real coherence multiplier γ from a hidden branch record after phase compensation.

Alice receives the geometry bit and measures X (balanced geometry mixer) or Z (history label). Bob receives **all** outgoing oscillators. He chooses either the inverse P or the inverse Q circuit and assigns +1 for joint vacuum, −1 for any excitation. His two observables are $B_j=2|j\rangle\langle j|-I$ for $j=P,Q$. This is a non-Gaussian readout. Bob never receives Alice's setting. The two real correlations with X equal γs. Those with Z are $1-s^2$ and its negative. Thus

$$
\mathcal B=E_{XP}+E_{XQ}+E_{ZP}-E_{ZQ}=2(1-s^2+\gamma s).
$$

A local response table gives at most 2 because either the sum or difference of Bob's two ±1 values is zero. Mixing such tables preserves the bound under independent settings. The stated test violates the bound precisely when $0<s<\gamma$. Its peak for perfect coherence is 2.5 at $s=1/2$. The marginal dark frequency is $(1-\gamma s)/2$ after phase compensation.

|S|s|Ideal CHSH|At .95 efficiency|Critical efficiency|Ideal sufficient trials|
|---:|---:|---:|---:|---:|---:|
|1|.890001|2.19580|2.14651|.76455|24,773|
|2|.792103|2.32935|2.24210|.77900|8,756|
|4|.627427|2.46752|2.32894|.80723|4,345|
|8|.393664|2.47739|2.29296|.85877|4,168|
|16|.154971|2.26191|2.06338|.93291|13,845|

This first table assumes γ=1. For independent setting-insensitive station efficiencies η, assign +1 on every unread result. Then each observable becomes $\eta A+(1-\eta)I$ in expectation. The marginals are γs, 0 and $s^2,s^2$, giving

$$
\mathcal B_\eta=2[1+\eta(\gamma s+s^2-2)+2\eta^2(1-s^2)] .
$$

For γ=1 the critical η is $(2+s)/(2+2s)$. The efficiency is per station including all modes, which becomes demanding at large S. Counter errors mistaken for vacuum, phase drift, analyzer imperfections and failure to herald a prepared pair require separate calibration. The local bound still uses every assigned result.

For one prechosen S and independent uniform settings, a win means equal answers except for Z,Q, where unequal answers win. The ideal win probability is $1/2+\mathcal B/8$, exceeding 3/4 by d. With $A=\sqrt{\log 10^6}$ and $B=\sqrt{\log 20}$ use a win threshold $3/4+dA/(A+B)$. Hoeffding bounds give sufficient $N=\lceil(A+B)^2/(2d^2)\rceil$ for false positive probability at most $10^{-6}$ and ideal miss probability at most .05. This is a design calculation for a fixed test. Simultaneously selecting among multiple tables after observing outcomes would require a multiplicity correction.

## Causality and energy

The record obeys $X_1=q_1$, $X_2=q_2+cq_1$. At the two specified ports the commutator is $[\Phi_2,\Phi_1]=ic$, whereas the final two positions commute. A first-port impulse $\exp(-iJ\Phi_1)$ shifts the later mean by cJ. Measuring the earlier port in the same run as an undisturbed later reading would require a disturbance model. A control in a future interaction must remain coherent. An irreversible copy of the history into a timing or addressing register can make γ zero. The past oscillator's **later** momentum changes when it controls the second translation. This cannot change an earlier recorded outcome. Incomparable gates with overlapping controls commute since the shared coordinates enter as commuting functions. That algebra does not build the physical routes for control delivery or the required storage.

Take the same independent oscillator Hamiltonian $H_0=\sum(q_i^2+p_i^2)/2$ at entrance and exit, in supplied units. For $J=(D+D^T)/2$ the final canonical pair is $x=Gq$, $p'=D^Tp+JGq$. The symplectic covariance calculation and direct integration of the two spatial derivatives agree. The extra energy above the initial two-mode vacuum is

$$
W(c)=\tfrac12+\tfrac38c^2+\tfrac1{16}c^4 .
$$

P costs .5 and Q costs .83531474 per copy. In Q the earlier oscillator alone absorbs .33840116, exceeding its isolated chirp cost .25. No energy conservation law for matter alone holds. Assume a degenerate control, independent initial drive, zero coupling at the endpoints and exact pure conditional matter outputs. Including all nonmatter records in a purified drive, each branch must factor with a conditional drive state. Their final energies differ by $\Delta=S[W(c)-W(0)]$. Therefore a perfectly unchanged drive is impossible. For conditional drive energy standard deviations $\sigma_P,\sigma_Q$ one has

$$
\Delta\gamma\le(\sigma_P+\sigma_Q)\sqrt{1-\gamma^2}.
$$

Subtract the two mean energies inside the cross matrix element of the drive Hamiltonian. Each centered term has zero matrix element on its own state, so only the orthogonal part of the other state, of norm $\sqrt{1-\gamma^2}$, contributes. Cauchy–Schwarz gives the bound. Thus finite work imposes a coherence cost that depends on the drive's energy spread.

## An energy-conserving preparation on vacuum input

The need for work does not prohibit the Bell test. Let $p_k,q_k$ be the total excitation probabilities of the two S-copy states, and $|P_k\rangle,|Q_k\rangle$ their normalized components at total excitation k. Supply one oscillator drive in the **pure** state with positive amplitudes $\sqrt{(p*q)_m}$ at excitation m, using the convolution of the two distributions. In each fixed total-energy sector m, conditioned on P, map the matter vacuum and drive level m to

$$
\sum_{k=0}^m\sqrt{\frac{p_k q_{m-k}}{(p*q)_m}}\,|P_k\rangle |m-k\rangle .
$$

Skip zero-probability sectors. This target is normalized. Extend the single vector map to a unitary in the sector. On Q exchange p and q and use the Q components. The direct sum controlled by a degenerate bit conserves total excitation. Applied to the stated input it gives exactly P or Q with residual drive amplitudes $\sqrt{q_k}$ or $\sqrt{p_k}$ respectively. Tracing out the drive yields $\gamma=\sum\sqrt{p_k q_k}\ge s$ by projection onto orthogonal number sectors and Cauchy–Schwarz. Strict inequality needs a test because all components could align.

For each pure zero-mean two-mode Gaussian, passive mode rotations preserve total number. Write α and b for the mean occupations in the two independent squeezed modes. Their sum is W and their total variance is $V_N=2(\alpha^2+b^2+W)=\mathrm{tr}(V^2)/2-1/2$ for symmetric quadrature covariance V. This last equality follows by pairing covariance eigenvalues $e^{\pm2r}/2$ and using $\alpha=\sinh^2 r$ for each squeeze. The generating function of number for each squeezed mode is $[1+\alpha(1-z^2)]^{-1/2}$ by expanding the even-number vacuum amplitudes. The [script](physical.py) multiplies the two series with power S, retains excitation through 256, and bounds the excess in γ by the square root of the product of the two remaining tail probabilities. Arb arithmetic at 640 bits encloses these finite calculations. The largest tail bound is below $1.1\times10^{-59}$.

|S|Initial mean drive quanta|γ after tracing drive|CHSH at unit efficiency|CHSH at .95|
|---:|---:|---:|---:|---:|
|1|1.33531|.992099|2.18173|2.13315|
|2|2.67063|.984267|2.30443|2.21842|
|4|5.34126|.968793|2.42837|2.29174|
|8|10.68252|.938576|2.42902|2.24702|
|16|21.36504|.880941|2.22501|2.02832|

This construction assumes infinite level support with finite mean and spread, uses both target distributions in advance, and implements a global controlled preparation on a specified input. It does not implement the event-by-event response to arbitrary sources or provide an autonomous local work supply. The inverse tests need additional drives and phase standards. A local Bell experiment also needs independent setting generation, a trial definition fixed before settings, spacelike separated stations and independent synchronization and distance checks. A positive result would reject a local classical explanation of these joint records under those assumptions. A conventional quantum circuit in a fundamental metric gives exactly the same prediction. No emergent physical duration or length follows.

Run `python -B physical.py >physical.log`. The first symplectic implementation accidentally assigned the phase block to the momentum block. The independent energy assertion caught the error before scoring. The corrected calculation checks both blocks, both oscillator energies and the symplectic identity.
