# How the repair could propagate

[Full configuration check](repair.py) · [Outputs](repair.log) · [Bound](bound.md)

## Balance is a final condition

For source i, $x_i=0$ selects i and $x_i=1$ selects i+1. An initial cut forces $x_0=1$ and keeps it fixed. The total number of incoming links is N regardless of all other choices. If each receiver must end with one link, $1+x_{i-1}-x_i=1$ requires equality around the entire ring. A frozen switch rule with one local reassignment preserves the same total and leaves two defects forever. One can conserve the total energy in either example by including the clamp and replacing drives by batteries. In particular after the clamp a diagonal Hamiltonian can leave every switch fixed at constant energy. Neither energy conservation nor the number of links forces relaxation. Even a cat state of the two balanced configurations gives unit mean load everywhere. Equal mean load alone also allows a uniform mixture of all strings with many defects.

## One local, time-independent implementation

In this separate control example set ℏ = g = 1, use N even, and represent the two-defect energy by $2\Delta$. Clamp the first bit and start with the prefix of k = 1 ones followed by zeros. Let j run from 1 to N−1. Flip bit j with amplitude $2\sqrt{j(N-j)}/N$ when the bit to its left is 1 and the bit to its right is 0. At the last site require the left neighbor and the pin both to be 1 instead. Each term is Hermitian because it never tests the bit it flips. Without a seed, the all-zero configuration stays frozen.

The legal prefix subspace is invariant. At k only shrinking and growing the prefix are possible. Until completion there is a hole at receiver 0 and a double occupation at receiver k. Add the diagonal term $\Delta D+2\Delta x_{N-1}$. The last term stores the released energy at completion and is an engineered compensation. The subspace diagonal is constant. The free Hamiltonian thus conserves energy and has the symmetric-spin transfer couplings of [0427](../LAW-0427/occupation.md). The rate profile, boundary and compensation are inputs. The earlier fermion calculation motivates a cost but does not derive these controls.

Restoring g, $T=\pi N/(4g)$ and $u=\sin^2(2gt/N)$ give

$$
P(k)=\binom{N-1}{k-1}u^{k-1}(1-u)^{N-k},\quad
\langle D\rangle=2(1-u^{N-1}).
$$

At receiver 0 the mean loading is $P(N)$, and at j > 0 it is $1+P(j)$. At $N=12,t=T/2$ the zero-site short-time curvature ratio is 1/2048 and receivers 6 and 7 have ratio 1.22558594. With the switches held fixed during interrogation this supplies the [local spreading test](matter.md). At completion every local rate returns to baseline although the source partners have all changed. This is a direct counterexample to a necessary permanent clock-rate shift.

The integrated exposure is $2gT[1-\binom{2N-2}{N-1}/4^{N-1}]$ in action units. For N = 12 it gives 15.6793 against the universal floor 3.7082. In the replay the full configuration Hamiltonian is assembled before extracting the invariant subspace. For the monitored version the no-alarm generator has the extra term $-\kappa D/2$.

## Attempted violations

|Protocol after seeding, N = 12|Joint success at κ/g = 1|Interpretation|
|---|---:|---|
|Controlled prefix at T|.000000860|Two imbalances persist until completion|
|Parallel drives on the remaining eleven switches at $gT=\pi/2$|.006384|Quicker, with many simultaneous defects|
|Direct coupling from the seed to all ones at $gT=\pi/2$|.265078|Violates the one-bit transition restriction|

The last line is a deliberate counter-control. It supplies an eleven-switch matrix element. Distributed drives triggered by an external schedule do not demonstrate propagation of a fresh bit. The prefix model uses a pre-existing control adjacency distinct from the instantaneous matter links. No instantaneous action at a distance or propagation in an order without a physical interaction has been derived.
