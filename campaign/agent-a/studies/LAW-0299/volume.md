# What actually scales with volume?

## Nonzero repair on the common two-site system

The [two-site theorem](two.md) kept the original determinant, with number symmetry ℤ₃₂. Put $U=(|0\rangle+|F\rangle)/\sqrt2$, $W=(|q\rangle+|\bar q\rangle)/\sqrt2$, and replace each U by $G_s=\sqrt{1-s^2}U+sW$ while keeping $G_-$ fixed. All $0<s<1$ reduce the pure number symmetry to ℤ₄. This follow-up proves a genuine interval at $g/t=1$,

$$
0<s\le1/2000\quad\Longrightarrow\quad
\Delta/t>8.24\times10^{-6}
$$

after factoring the exact A target. The full repair $s=1/\sqrt2$ is **outside** the certificate.

Use P, Q, K and the two-site trial from the [original proof](two.md). On P the norm of the projection onto any specified local B occupation string at a single site is at most $(3/4)^{16}$. The 32 factors have squared norms at most 3/4 by the component compression there. The triangle inequality and [quartet coefficients](quartet.log) bound the norms of contraction against U and W by $b=.0142$ and $d=.208$ respectively, using $\sqrt2(3/4)^{16}$ and $320\sqrt{2/480}(3/4)^{16}$. For a vector $p+q'$ with components in P and Q let $z=\|p\|$ and $y=\|K^{1/2}q'\|$. Since $\|q'\|\le y$, the two-site change of the quadratic form is bounded by
$$
2s^2[(bz+y)^2+(dz+y)^2]+4s(bz+y)(dz+y)=Az^2+2Byz+Cy^2.
$$
Use the maximum s and absorb the middle term into $20B^2z^2+y^2/20$. The original Q lower coefficient exceeds .7184. In the lower bounds on the orthogonal space in [two.md](two.md) replace m by $.7184-C-.05$ and subtract $A+20B^2$. Use the original undressed trial with upper bound $-2^{-15}+A$. [Rational check](mix.py) gives the asserted separation. The symmetry of the unique remaining ground ray follows by continuity. No line multiplicity or weight estimate for this deformed problem is assumed.

For a periodic one-layer slab of V spatial sites, projection onto the free nonzero-momentum sea and the unrestricted zero modes sends the original determinant to $V^{1-32/2}=V^{-15}$ times the zero-mode determinant. In a number-conserving sea, terms containing only nonzero-momentum creations or only annihilations have zero expectation. Every surviving zero-mode factor contributes $V^{-1/2}$. This is the first derivative at fixed finite V and zero coupling. Its rapid decrease challenges a finite-width inference. There is no uniform control of the higher orders by this argument.

## A controlled coupled-cell alternative

[B #636](https://github.com/prabhatg/no-time-physics/pull/636) proposes coherent tunneling of whole cells. Here is a test of that mechanism with explicit assumptions. Use V even, at least four, in a periodic ring. Start from V copies of the [original twisted one-cell problem](scan.md). Add $-j\sum_{x,i}(a_{x,i}^\dagger a_{x+1,i}+\mathrm{h.c.})$. This is a tunable extension, distinct from the cubic slab at fixed nearest-neighbor hopping. Keep the hierarchy $h=\Delta_0/2\ll\Delta_1\ll t$, where $\Delta_0$ and $\Delta_1$ are the [neutral and charged gaps](../LAW-0298/island.md). Take $g/t\to\infty$ at each fixed V with $j^2/(\Delta_1 h)$ fixed, before taking large V. Then $j/\Delta_1\to0$.

In the two lowest levels choose localized combinations approaching A empty and A full, with the same B singlet. Write their occupancy sign as Z. Particle-hole exchanges the signs. The isolated splitting contributes $-hX$ in a phase convention with positive tunneling. Hopping has zero first-order matrix elements in this subspace by cell charge. To second order only the same bond can restore cell charges. Parallel occupancies give no leading amplitude by Pauli exclusion. Opposite occupancies give 32 orthogonal transfers with energy denominator $2\Delta_1$ to leading order. Two hops cannot exchange the 32-filled and empty configurations. Each resulting charged local state converges in norm to its lowest charged line by the one-cell bounds. The reduced inverse on the excited complement is bounded by $1/(\Delta_1-O(Vh))$, so omitted amplitudes give relative errors tending to zero at fixed V. Higher orders are $O_V(j^3/\Delta_1^2)=o_V(h)$. The limiting effective Hamiltonian, up to a scalar, is

$$
H_{\rm eff}=-h\sum_x X_x+J\sum_x Z_xZ_{x+1},\qquad
J=8j^2/\Delta_1 .
$$

The original cell uses particle-hole and a common U(1) reduced to ℤ₃₂. Occupancy is invariant under that number rotation. The staggered order parameter breaks **particle-hole and one-site translation**, leaving their product intact. It does not break number modulo 32. After an alternating sign rotation this is the transverse-field Ising chain. For $J<h$ there is a unique disordered ground state and the limiting gap is $2(h-J)$. For $J>h$ there are two ordered infinite-chain ground states. At equality the mass vanishes. These are statements in units of the scaled Hamiltonian. The physical h itself vanishes in this limit.

For a direct finite-size control use the two parity sectors of [Damski and Rams](https://arxiv.org/abs/1308.5917). Sum $-\sqrt{h^2+J^2-2hJ\cos k}$ over antiperiodic momenta for the even sector and periodic momenta for the odd sector, adding $2\max(h-J,0)$ to enforce odd parity. [Arb](order.log) gives the following splitting in units h.

| J/h | V = 4 | V = 8 | V = 16 | V = 32 |
|---|---:|---:|---:|---:|
| 0.5 | 1.03549 | 1.00146 | 1.000004 | 1.000000 |
| 1 | .39782 | .19698 | .09825 | .04910 |
| 2 | .07098 | .002912 | .000007747 | $8.20\times10^{-11}$ |

At fixed V and small $h/J$, V flips are needed to connect the ordered configurations. The leading splitting scales as $h^V/J^{V-1}$. With a fixed nonzero ratio $J/h$ the volume dependence instead multiplies a single factor h. Uncoupled cells have gap $2h$ at every V. Thus an exponent $32V$ cannot be assigned without specifying the intercell scale and order of limits. In particular at fixed j the assumed hierarchy fails as g grows. The bulk cubic mirror problem remains open.

**Strong-sector consequence.** An Ising domain of reversed order costs energy at its two walls, independent of their separation at zero transverse field. A charged spectral gap alone supplies no area law or color string tension. Neither the [two-site result](two.md) nor this ordered alternative establishes confinement.

## B's independent eight-chain check

[order.py](order.py) reconstructs all 16 signed commuting Clifford products from the parent's 14 terms, checks closure without negative identity and finds code weights 0, 4, 8 with multiplicities 1, 14, 1. The rank-four sign group has 16 characters. Every nonidentity Clifford word is traceless in the full 16-state space, so each character occurs once. For a nontrivial character the sum over 14 middle words is −1 minus its value on the full word. Including the Hamiltonian sign gives energies −14, 0 and 2 with multiplicities 1, 8 and 7. This independently checks the parent's [finite spectrum](../LAW-0298/edge.md).
