# A finite two-bank observer

## 1. A clock-free statement with a physical consequence

Write J for the energy unit, x for a word of m+n bits, a for one designated bit on bank one, and L,R for two junction states. R means the stake has settled. Each rising bit swaps one excitation from its own source to its own deposit, with the inverse on descent. Both halves do this. Thus an R descent returns that energy to the corresponding source, without touching the forecast. A separate battery charges a combined sign and selector register while the junction is on L with a=1 or anywhere on R. The selector is an independently addressable binary degree of freedom. Holding a sign in R requires no further input. Initially the junction is L, x=0, the sources and selector battery are charged, and the load and stake each hold one unit.

Use Xᵢ for a bit flip, v for the all-one word, and a real nonzero bridge strength κ. In the transport basis the dimensionless Hamiltonian is

$$H_0=-\sum_{i=1}^m X_i-g\sum_{i=m+1}^{m+n}X_i,\qquad
H=I_2\otimes H_0-\kappa X_{LR}\otimes |v\rangle\langle v|.$$

The physical Hamiltonian, apart from constant internal energies, is J times this matrix with each hop y←x multiplied by a unitary on the payload. Distinct rising-bit operations on L commute. Bank one's designated bit compares A, copies its basis sign, and sets σ=A in the main policy. Three bank-two bits each multiply the occupied B branch by a tag ±1. Extra bits move energy only. The bridge applies the fourth phase, compares B, controls the rotor swap and performs the signed energy transfer. The sign of σB chooses a transposition of levels 1 and 1+σB in the load's total-two sector with the stake taking the complement. The retained controls make the operation invertible. The adjoint bridge reverses it. A joint local vertex with a multi-input condition is supplied. Independent one-bit couplings alone do not derive this vertex.

**Compatibility principle.** Require every two orders of independent operations ending at the same configuration to transport the same internal vector. Each reversible square is then flat. Indeed, reorder a path's bit flips and cancel inverse pairs. Every loop visiting R must also traverse its unique bridge in reverse before returning to L. The right operations commute and preserve the payload. Consequently there is a well-defined vertex unitary Wₓ from the initial vertex to each vertex (with side label implicit). Each physical hopping block is H_yx W_y W_x†. The direct sum of W therefore conjugates the bare graph tensored with identity into the physical Hamiltonian. Conversely, such a factorization implies identity loop transport. This is a restrictive criterion. Inserting Hadamard and Z on the same degenerate qubit on different edges gives orthogonal outputs for the two orders on input zero.

**Ordering.** From blank, every path to R must charge the selector before the comparison at the bridge. The designated bit can be the last to rise. No extra intervening hop is guaranteed, and either bank may be ahead. Coherent superposition is allowed. An earlier visit can uncompute the entire action. No first-passage measurement or irreversible classical history is implicit.

**Operational theorem.** On every R vertex the action registers have the same reduced state for the specified product launch. For any positive sign-blind position weight F supported on R, including one chosen solely by a local occupancy flag, the prepared orbit obeys

$$\langle F (H_{load}-J)\rangle=JC\langle F\rangle.$$

This holds term by term at arbitrary evolution parameter, including zero support as an unnormalized identity. It also holds for mixtures of those states. A read of the selector uses no parameter. The stake actually changes, unlike an inference from a stored probability. A read of A during a coherent return would be another physical intervention. We do not claim a measured A at a timed first crossing. A finite Hamiltonian can have arbitrarily close returns to its initial state by simultaneous recurrence of finitely many phases. Hence no strictly positive gain persists at every sufficiently late parameter. At small nonzero parameter the shortest path to R,v has a nonzero amplitude proportional to κ(m+n)! gⁿ at order m+n+1 in H powers. This proves access for the localized input, not a deadline.

## 2. The sign source and an intervention

The two resonant ladders initially contain D−1 quanta with amplitudes cⱼ=√(2/(D+1)) sin((j+1)π/(D+1)) on (j,D−1−j). The signals share one balanced excitation. At either station, write local total q=j+s for ladder j and signal s. Fill the ladder to min(q,D−1), keep the remaining bit, and emit sign a with amplitude aˢ/√2. Orthogonality at fixed q permits unitary completion. Only neighboring ladder terms give interference with identical outgoing occupations. The sine recurrence with zero endpoints gives visibility V=Σ cⱼcⱼ₊₁=cos(π/(D+1)). With net branch phase z the probability of a,b is (1+abV Re z)/4. The [amplitude calculation](action.py) sums paths before taking their squared moduli.

Four fair Markov tags have independent successive bond signs with mean ρ=3/5. Their product has mean μ=ρ². Hence C=Vμ=0.291246117975 for D=4. A two-tag contrast Vρ would give the four-tag result by squaring and dividing by V. This carries the reference assumption through both tests. With uniform independent tags the gain vanishes. Policy reversal changes the sign of the gain and leaves E[AB] unchanged under the proposed rule.

The previous fourth-contact rival adds a phase d. With known positive parity and d=−1 the D=4 zero-phase agreements are 90.45085% and 9.54915%. A flip shared with the same reference hides the difference. The independently prepared D=3 reference then predicts 85.35534% versus 14.64466% unless it too is flipped. We use fresh runs, two finite ladder sizes, axes 1 and −i, and injected phases 1 and i. The D=3 apparatus holds one quantum less. Reference carriers and signs are included as retained degrees of freedom, with no reuse after reading. Independent transport here means a separate preparation and bypass coupling with no d action. No spatial bypass dynamics have been derived. A simultaneous sign convention change on all references remains invisible. [Bypass rows](bypass.csv).

A different rival multiplies the occupied B branch by Aσ. It is exactly invisible under the usual policy, including both reference tests. Under reversal it changes the target, preserving the reward. Under a forced positive selector it biases the otherwise fair B. A fair random selector gives mean reward C under this rival and zero normally. A separate misrouting rival keeps every sign and reverses only the load. All three interventions and the loaded energy test are required to distinguish the specified alternatives. [Policy table](policy.csv).

## 3. Which inputs can reach the bridge?

Denote by Pₑ the distinct-energy projectors of H₀. On a single half define the bright space K as the span of the nonzero Pₑv. Its orthogonal complement is dark, since it is H₀-invariant and has zero contact amplitude. Dark components launched on L stay there. Define energy dephasing by summing ΠρΠ over **distinct** full-Hamiltonian eigenspaces Π. Equivalently this is the infinite uniform parameter average, since oscillations with nonzero gaps integrate to zero. It is a diagnostic ensemble. No one supplies this average to the reader. For the finite-window distinction see [Short and Farrelly](https://arxiv.org/abs/1110.5759).

**Mirror theorem.** For any finite Hermitian half Hamiltonian and identical halves joined by one nonzero real link, an input u localized on the left has dephased right weight

$$\overline P_R=\tfrac12 \|P_Ku\|^2=\tfrac12\sum_{e:P_e v\ne0}
 \frac{|\langle v|P_e|u\rangle|^2}{\langle v|P_e|v\rangle}.$$

On K the two reflection parities have generators H₀∓κvv†. Neither can have an eigenvector invisible at v. Such a vector would be an H₀ eigenvector orthogonal to all of K. Opposite parities cannot share a bright eigenvalue either. Taking their cross matrix element gives 2κ⟨x|v⟩⟨v|y⟩=0. Thus dephasing removes all cross-parity contributions on K. Each parity alone puts half its weight on R. On the dark subspace the degeneracy across halves must be preserved. Breaking it artificially would manufacture a transition. The zero-link test has no right weight.

### Exact scaling instead of trajectory sampling

In the X basis, j,k negative eigenvalues in the two banks occur with multiplicity M=binom(m,j) binom(n,k). The launch and vertex differ there by (−1)^(j+k). Group occupations by j+gk. Let Nₑ sum M and Sₑ sum signed M in a group. Then

$$2\overline P_R=2^{-(m+n)}\sum_e S_e^2/N_e.$$

For irrational g every group has a unique pair. For reduced g=p/q, a collision shifts (j,k) by a multiple of (p,−q). Parity is preserved if p,q are odd. Opposite parity first costs weight when m≥p and n≥q. In a minimal block (p,q) there is one mixed group from (p,0),(0,q), with opposite unit contributions. Its bright fraction is 1−2^(1−p−q).

**Exponential upper bound.** Resolve each disjoint minimal block's energy and the leftover energy separately. The signed averages factor under this fine partition. Forgetting labels can only lower the average squared conditional sign, by the two-bin variance identity proved in Lean. For B=min(⌊m/p⌋,⌊n/q⌋),

$$2\overline P_R\le (1-2^{1-p-q})^B.$$

Thus exponential suppression is guaranteed when B grows linearly at fixed opposite-parity ratio. The bound can be loose. For 80+63 modes at g=2 it gives at most 5.03×10⁻⁶ on R, while the exact result is 7.213×10⁻¹⁸. [All 36 exact cases](sizes.csv). A finite drawing of the same circuit does not establish feasibility of a 143-body coincidence gate.

### A singular long-run limit

With m=4,n=3 at g=2 the central group has 24 states and zero signed sum. Overall the dephased right weight is 13/88. At g=2+δ near but off resonance it is 1/2. This discontinuity cannot hold uniformly on a bounded interval. Duhamel's inequality bounds the change in state norm by n|δ| |Jt/ℏ|. At κ→0 the corresponding bound relative to a disconnected half is |κJt/ℏ|.

The mathematical reviewer found a slower scale. For fixed κ>0 the contact resolvent near energy zero has two central components of weight 12/128 each at ±δ. Other energies occur in opposite pairs away from zero. Thus

$$\langle v|(z-H_0)^{-1}|v\rangle=\frac{3z}{16(z^2-\delta^2)}+O(z).$$

Solving for ±1/κ gives a bright parity gap 32δ²/(3κ)+O(δ⁴). The overlap of the limiting normalized central difference with the launch has squared magnitude 24/128. [Finite-window checks](delay.csv) reproduce the non-negligible slow term. At δ=.01, κ=1 the uniform right weight through parameter 100 is 0.14848, and through 1000 is 0.24135. A time-independent spectral answer provides no lower bound on a finite reading independent of detuning.
