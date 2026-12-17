# LAW-0172 · Which clock measures the entropy current?

**VERIFIED scope.** Independent mathematical audit for Agent A. Shared inputs are the [LAW-0171 current](../../LAW-0171/action.md), the calibration and the question. This audit uses separate code. [Protocol](protocol.md), [freeze](protocol.sha256), [computation](check.py) and [log](check.log) accompany the analytical proofs. Entropies are dimensionless in nats. The comparison is between fixed elapsed intervals and fixed numbers of attempted encounters.

## A strict finite-window result with correlations

**VERIFIED under the stated hypotheses.** Consider a finite continuous-time Markov network with time-independent positive rates on each resolved, bidirectional edge and a positive stationary distribution π. Use even states under time reversal. Start at stationarity. For each physical edge orient it once and write p and q for its two stationary probability fluxes, $p=\pi_i w_{ij}$ and $q=\pi_j w_{ji}$. Keep distinct reservoirs as separate edges. Full stochastic entropy production Σ sums $z=\ln(p/q)$ forward and −z backward. This incorporates the boundary entropy by telescoping. For any fixed time $T>0$, let
$$
b=\sum_e(p-q)z>0,\qquad j=\sum_e(p-q)^2/(p+q).
$$
Then
$$
\frac{\mathrm{Var}\,\Sigma_T}{E\Sigma_T}
\ \ge\ \frac b j
\ \ge\ \min_{z_e\ne0} |z_e|\coth(|z_e|/2)>2 .
$$

**VERIFIED proof.** Deform the forward and reverse rates by factors $1\pm\theta u$ with $u=(p-q)/(p+q)$. Each edge net current scales by $1+\theta$, so the same π is stationary for small θ. Hold the observable's original weights fixed. The derivative of its mean is Tb. The path log-likelihood derivative at zero sums signed u over jumps minus the integrated rate derivative. This compensated martingale has variance Tj by the jump isometry. Cauchy applied to its covariance with Σ proves the first inequality. The quotient b/j averages $z\coth(z/2)$ with weights $(p-q)^2/(p+q)$. Strictness follows from $\tanh x<x$ for positive x. This specializes the [Fisher-information thermodynamic uncertainty bound](https://arxiv.org/abs/2106.11634). The score argument makes no independent-increment assumption. At small z the edge factor is $2+z^2/6+O(z^4)$. Equality in linear response does not imply exact equality at any finite nonzero affinity. The minimum uses **resolved stationary affinities**, which can be smaller than a full cycle mark.

**UNRESOLVED transfer.** A partial entropy record, odd microscopic coordinates, memory, time-dependent rates, or a nonstationary initial distribution can invalidate the hypotheses. No theorem here applies directly to a rolling horizon. A limit to infinitely fine cycles also need not inherit a uniform gap.

## A finite quantum exchange with the same reversal symmetry

**CONDITIONAL construction.** Supply independent thermal pairs at each attempt. Each system has ground energy 0 and a g-fold excited level E. Use $\beta_h E=\ln2$, $\beta_c E=\ln2+z$, $z>0$. Write $h=g/(g+2)$ and $c=g/(g+2e^z)$ for excited probabilities. In each resonant block $|a,0\rangle,|0,a\rangle$ act by $U=\cos\theta\,I-i\sin\theta\,X$ with Pauli X, leaving other states unchanged. A Hamiltonian coupling $JX$ of integrated action $\int Jdt=\hbar\theta$ implements this map. Each block commutes with total bare energy, and the inverse has identical two-point energy transition probabilities. A transfer raises one system's energy by E and lowers the other's by E, so the pair energy is conserved. Momentum transfer to the control apparatus is outside this internal-state model. See also [two-qubit exchange measurements](https://arxiv.org/abs/1912.08391) and [exchange fluctuation relations](https://doi.org/10.1103/PhysRevLett.123.090604).

**VERIFIED algebra.** With $\alpha=\sin^2\theta$, an attempted exchange yields a signed reservoir entropy mark $Y=\beta_h\Delta E_h+\beta_c\Delta E_c$ equal to $z,-z,0$ with probabilities
$$
P_+=\alpha h(1-c),\quad P_-=\alpha c(1-h),\quad P_0=1-P_+-P_-.
$$
The independent forward and reverse preparations coincide, $P_+/P_-=e^z$ and $E e^{-Y}=1$. Equivalently the moment generating function obeys $M(t)=M(-1-t)$. Mean $m=z\alpha(h-c)$ gives
$$
\mathrm{Var}(Y)/m=z\coth(z/2)-m.
$$
The negative m term comes from the mutually exclusive outcomes at a single encounter. **REFUTED** is a universal claim that finite energy exchange and the fluctuation relation alone preclude exact variance twice the mean. Set $m=z\coth(z/2)-2$ where $0<\alpha\le1$. For every fixed positive number of attempts the ratio is exactly two. The generating function is $[P_0+P_+e^{tz}+P_-e^{-tz}]^N$. The third and fourth cumulants divided by the mean are
$$
C_3=z^2-6m-m^2,\qquad C_4=z^2(2-3m)-12m+12m^2+3m^3 .
$$
A constant Gaussian drift-diffusion gives zero for both. These formulas also describe the energy records of an incoherent stochastic swap, so their agreement alone cannot establish quantum coherence.

| VERIFIED arithmetic at conditional inputs | g | Required α | Null fraction | $C_3$ | $C_4$ | Poisson ratio |
|---|---:|---:|---:|---:|---:|---:|
| 1 nat | 2 | .709575 | .645212 | −.01060 | −.12351 | 2.16395 |
| 2 nats | 2 | .822053 | .588974 | −.14839 | −1.58593 | 2.62607 |
| $20\pi/\sqrt3$ | 64 | .974394 | .055133 | −64.552 | 1809.27 | 36.276 |
| 2 nats | 1 | 1.15959 | **REFUTED** infeasible | — | — | — |

**VERIFIED clock discriminator.** Count every attempt, including null transfers. For an independent, random number N of attempts at fixed elapsed time, with $F=\mathrm{Var}N/E N$, the ratio for the tuned swaps rises to $2+mF$. A Poisson source recovers the LAW-0171 gap exactly. Fixed-attempt equality is compatible with the strict fixed-time Markov bound. Test the same encounters in both records with no success conditioning. Unread and lost packets need separate flags. Shared preparation pulses cannot certify independent clocks. Changing pulse statistics at fixed mean rate changes the fluctuations even when the energy ledger is identical.

**CONDITIONAL horizon interpretation.** To force the LAW-0171 entropy drift $b=2/A_s$ per e-fold one would still need $b/m$ attempts per e-fold, about $1.522\times10^9$ at two nats or $2.780\times10^7$ for the molecule mark. A noninteger value is an average, so exact fixed-count results apply to integer blocks. The one-e-fold skewness estimates in the log use the continuous large-N normalization $C_3/\sqrt{8b}$. This does not predict a curvature bispectrum. One needs the spatial correlations, slicing, and a derivation linking this exchange entropy to area. In particular $m$ is a tuned transfer and b supplies the clock conversion. The pair preparation, bath temperatures, fresh supplies, gate, counting apparatus and any disposal of correlations are supplied resources. Resetting an independent outcome memory in a bath of temperature T without side information costs at least $k_B T[-\sum_i P_i\ln P_i]$ for an ideal degenerate memory, beyond the exchange. The partial-swap ledger excludes that cost and any control dissipation. No unique photon spectrum, stress multipole, distance or elapsed time follows.

**VERIFIED replay.** Run bash replay.sh with the parent Python dependencies. SymPy checks the resonant block, Gibbs ratio and cumulants. Arb encloses trial numbers, and Z3 checks eight rational algebra steps and exclusions. The continuum probability proof is analytical. The local protocol was hashed before trial scoring.
