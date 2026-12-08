# When balancing recoil reveals the emission site

**Analytic companion to the finite-source detector experiment · 6 December 2026**

Consider four orthogonal traveling modes distinguished by their emission contacts. A finite source releases 40% of the remaining mode population at each of its first three contacts and releases the remainder at the fourth. Its one-photon distribution and normalized quiet amplitude are

$$
p=(2/5,6/25,18/125,27/125),\qquad f_i=\sqrt{p_i}.
$$

At receiving contact $i$, a passive number-conserving coupler mixes the incoming mode into a single stored excitation with probability coefficient $\beta_i=p_i/(p_1+\cdots+p_i)$. If previously stored amplitude is $\sqrt{p_1+\cdots+p_{i-1}}$ and the incoming amplitude is $\sqrt{p_i}$ with the same phase, the new amplitude is $\sqrt{p_1+\cdots+p_i}$ and the bypass amplitude vanishes. Induction proves unit capture of this quiet mode. An arbitrary input wave is captured with probability $\langle f|\rho_L|f\rangle$. These statements describe an ideal, calibrated four-port receiver. Reception efficiency, recoil, and local phase slip are treated separately in the mechanical runs.

## Opposite photons and an inaccessible record

Let the left and right photons each have bin marginal $p$. Two physically distinct preparations have equal mean directional energies. Independent photons in the product state $|f\rangle_L|f\rangle_R$ give unit quiet capture on the left. A pair always created at one common contact can have state $\sum_i\sqrt{p_i}e^{i\alpha_i}|i\rangle_L|i\rangle_R$. The escaping right photon carries an orthogonal bin record even if no observer measures it. The left density matrix is diagonal. Quiet capture is exactly

$$
P_{\rm pair}=\sum_i p_i^2=4453/15625=0.284992.
$$

Even optimizing the receiver to choose any single normalized four-bin mode gives at most $\max_i p_i=0.4$ in this case. A multimode broadband photon counter measures a different observable. Partial overlap between the escaping states, additional channels, or retrieval of the partner change the premise.

### Maximum capture with imperfect pairing

Let $s$ be the probability that the opposite photons occupy the same emission bin. Let $X_{ij}$ be the joint probability for left bin $i$ and right bin $j$. Its row and column sums are both $p$, and $\sum_iX_{ii}=s$. Dephasing the right subsystem in its bin basis preserves all these constraints and the left capture probability. For fixed $X$, positivity bounds each conditional left coherence by $\sqrt{X_{ij}X_{kj}}$. A coherent conditional vector with real positive components saturates all these bounds. The exact optimization over arbitrary two-photon density matrices therefore reduces to

$$
F_{\max}(s)=\max_X\sum_j\left(\sum_i\sqrt{p_i X_{ij}}\right)^2 .
$$

| Same-bin probability | Maximum quiet capture by the matched mode |
|---:|---:|
| 0.284992 | 1 exactly |
| 0.50 | 0.947887 |
| 0.75 | 0.775089 |
| 0.90 | 0.590953 |
| 0.95 | 0.497003 |
| 0.99 | 0.376052 |
| 0.999 | 0.312962 |
| 1 | 0.284992 exactly |

For each interior point a feasible rational $X$ supplies a lower bound. The upper certificate uses fixed positive rational $h_{ij}$. Weighted Cauchy–Schwarz bounds each squared column sum by $(\sum_i h_{ij})(\sum_i p_iX_{ij}/h_{ij})$. Rational Lagrange multipliers for the specified row sums, column sums and diagonal sum dominate these linear coefficients entry by entry. Their objective is an upper bound on every admissible wave. The widest certified interval in the table is below $4\times10^{-8}$. At $s=0.99$ the verified bounds are 0.3760518470652 and 0.3760518601423, rounded outwards. The optimum is concave in $s$ because mixtures interpolate between feasible quantum states and the objective is linear in the density matrix. It peaks at 1 for independent bins. Consequently the upper bound for $s=0.99$ also bounds sources with $s\ge 0.99$.

If the forward photon is available, a Fourier-basis measurement on it yields one of four correctable phases on the stored left photon. Ignoring the outcome preserves the unassisted value. Using that outcome with an ideal local memory recovers unit quiet capture in the explicit circuit. With partner recovery efficiency $\eta$ and a uniform surviving off-diagonal visibility $d$, the simplified channel predicts $P=P_{\rm pair}+\eta d(1-P_{\rm pair})$. Reaching 99% requires $\eta d\ge0.98601415$ rounded upwards. This is an ideal-memory threshold, separate from the material detector results.

## Sequential emission with finite source mass

A source with three internal rest masses $H>K>L$ can emit the two photons at distinct local events. In its instantaneous rest frame a single transition $A\to B$ radiates $(A^2-B^2)/(2A)$ with $c=1$. Write its two null momenta as $(Mq,M/q)$. Rightward emission changes $q$ by the factor $B/A$, and leftward emission changes it by $A/B$. Starting at $q=1$ and emitting right then left gives $q_{\rm final}=K^2/(HL)$. Either order restores the initial momentum exactly if and only if $K=\sqrt{HL}$. In that case both photons have energy $(H-L)/2$ in the initial rest frame. This identity follows from local energy and momentum conservation at the two vertices.

For $H=2,L=1$, linearly spaced masses with $K=3/2$ give photon energies $7/16$ and $5/9$ and final Doppler factor $9/8$ for right-first emission. Choosing $K=\sqrt 2$ gives two equal energies $1/2$ and final factor 1. Between emissions the source still moves at speed $1/3$ in the initial rest frame. Distinct intervals between emission events can leave distinguishable positions. Final momentum recovery alone therefore does not establish recovery of interference. The full flight calculation in the report uses mean directional recoil for independent modes. This isolated cascade calculation enforces the mass shell separately in both emission orders.

## Can the record return before readout?

In the quiet geometry, put a perfect mirror at the final converter, one strip width from the receiving face. A $0.95c$ carrier passes four equally spaced converters at fractions $(1,3,5,7)/8$. Left-going emission immediately follows a fixed null label to the receiving face. The initially right-going partner travels to the mirror and returns. In units of strip width the gate closes at null label $39/19$. The four reflected arrivals reach the receiver at $(305,307,309,311)/152$. All precede closure. Echo spacing is $1/39$ of the spacing of the direct arrivals, and the last echo precedes closure by just $1/152$ of a strip width. Capturing the return coherently in finite material at this bandwidth is the next experimental question.

The literature on matched photon absorption motivates the mode-overlap benchmark. The bounded optimization and the finite-source examples above concern this particular four-mode apparatus. [Stobińska, Alber and Leuchs, *EPL* 86, 14007 (2009)](https://doi.org/10.1209/0295-5075/86/14007)
