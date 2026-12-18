# An interacting 32-pair line protected by a finite-box energy bound

[Plan](bell-plan.md) · [Exact comparison script](bell.py) · [Results](bell.log)

**Analytical result with rational certificates.** On the one-layer, one-spatial-cell box twisted to any nonzero Wilson corner, for **either** original or repaired cap, the first excitation is a 64-dimensional charged multiplet for the entire interval $0\le g/t\le29$. Its gap and addition weight for each normalized A spinor obey

$$
0.999996 < \Delta/t < 1.0000005,\qquad W_{A,+}>0.49997 .
$$

The ground ray remains unique at least through $g/t=30.54$. The proof bounds all $2^{64}$ states. This was already a gapped box at zero coupling. One cannot use the line as evidence of interaction-induced mirror removal. The result shows how a substantial change to the cap can be nearly invisible in low charged spectroscopy.

## Which problem is being bounded?

Take $t=2,4,6$ in the parent's hopping units. Subtract the common energy g, divide by t and put $u=g/t$. The dimensionless operator is
$$
H=K-uP+uP_-,\qquad K=\sum_{i=1}^{32}(a_i^\dagger b_i+b_i^\dagger a_i).
$$
The projections P and $P_-$ act on B and select G and $G_-$ as defined in [LAW-0298](../LAW-0298/uniform.md). G is either the original even empty/full superposition or the repaired even quartet combination. Both G and $G_-$ have one-body density $I/2$ and zero pair expectation. The listed cap projectors preserve charge modulo four, Spin(10), spin SU(2) and the particle-hole transformation of the parent. No assertion of separate charge conservation at each momentum on a multi-site lattice is required.

## A compressed resolvent of the full box

On each pair the eigenbasis formed by $(|10\rangle\pm|01\rangle)/\sqrt{2}$ and $(|00\rangle\pm|11\rangle)/\sqrt{2}$ has energies $+1,-1,0,0$ in a suitable order. Products give free levels $-32+n$ of multiplicity $\binom{64}n$. After regrouping the A and B operators, each such product is still maximally entangled across A and B. Indeed each A occupation string occurs with equal magnitude paired to a unique B string, and reordering only introduces signs. For any unit vector v in the image of P and free level projection $\Pi_n$,

$$
p_n=\|\Pi_n v\|^2\le 2^{-32}\binom{64}{n},\qquad
p_n=p_{64-n},\qquad \sum_n (n-32)^2p_n=16.
$$

The first inequality adds the squared overlaps with product vectors in that basis. The second follows by B parity reversing K and fixing v. The last follows from $PK^2P=16P$ by contracting the two hops using the stated B densities, giving $\frac12\sum_i\{a_i,a_i^\dagger\}=16$.

Omit free levels $n<m$, with m equal to 1 or 2, and denote the remaining projection by Q. For $r>32-m$, the restricted $Q(K+r)Q$ is strictly positive. Let R be its inverse on Q extended by zero. For v as above, pairing the contributions at $\pm j$ gives an average kernel $r/(r^2-j^2)$ when both are retained. For an omitted negative-energy level its positive partner contributes at most the combined weight times $1/r$. On $0\le j\le L=26$ bound the excess over $1/r$ by $j^2/[r(r^2-L^2)]$. Apply this bound provisionally to **all** levels using the second moment and add the necessary positive corrections at larger retained j with the binomial weights. This gives

$$
\|PRP\|\le \frac{1}{r}\left[1+\frac{16}{r^2-L^2}
 +2\sum_{j=L+1}^{32-m}\frac{\binom{64}{32-j}}{2^{32}} j^2
 \left(\frac1{r^2-j^2}-\frac1{r^2-L^2}\right)\right].
$$

For $\psi\in Q$, Cauchy–Schwarz gives $\|P\psi\|^2\le\|PRP\|\langle\psi,(K+r)\psi\rangle$. If u times the displayed bound is strictly below one, H is strictly above $-r$ on Q by dropping the positive term $uP_-$. Min–max then limits how many exact levels can lie at or below $-r$. The following inclusive ranges are rounded inward using [rational arithmetic](bell.log).

| m | r | Certified u up to | Consequence |
|---|---:|---:|---|
| 1 | 31.1 | 29 | Second energy above −31.1 |
| 2 | 30.9 | 29 | Energy number 66 above −30.9 |
| 1 | 31.5 | 29.92 | Ground gap above 0.5 |
| 1 | 31.9 | 30.42 | Ground gap above 0.1 |
| 1 | 32 | 30.54 | Ground unique |

## Identifying the low multiplet

Let f fill all 32 negative-energy orbitals, the unique free ground. Its reduced B density is $I/2^{32}$. Its H expectation is −32 and its variance is $v=2u^2/2^{32}$. By the first row, for $u\le29$ the ground is unique, and its nonzero overlap with f makes it a neutral spin and Spin(10) singlet.

The next free shell consists of 32 additions and 32 removals with charges +1 and −1 modulo four. Every normalized addition within this shell fills one positive orbital in some rotated one-particle basis, so B has that orbital occupied with certainty and the other 31 modes maximally mixed. For a removal it has one orbital empty. In either case both cap projections have expectation $2^{-32}$ by the one-body densities. Hence H has mean −31 and variance v on either free excitation space. Distinct charge classes have no cross terms. The 65-dimensional free trial space therefore has maximum Rayleigh quotient −31. The second row proves that exactly 65 levels lie below −30.9.

Projection of the free trial space onto these 65 levels is injective by the Rayleigh bound and therefore a symmetry intertwining isomorphism. Each charged class is a single irreducible representation of spin and Spin(10), a spin doublet times the 16 or its conjugate. H must act as a scalar on each. Particle-hole symmetry exchanges them, so the two energies coincide. This establishes the line multiplicity without any numerical clustering. The same singlet argument for the ground uses only the single-level row, up to u = 30.54.

## Energy and weight

For a trial vector with expectation e, variance v and all levels except its lowest multiplet in its symmetry sector above $e+h$, the lowest energy is in $[e-v/h,e]$. To see this take the expectation of $(H-E_{\min})(H-e-h)\ge0$ on that sector. Its squared trial norm outside the lowest multiplet is at most $v/h^2$ by the spectral second moment. Use $h_0=0.9$ in the ground sector and $h_1=0.1$ in the addition sector. The interval for the exact charged gap is $[1-v/h_1,1+v/h_0]$.

Choose the phase of the exact ground Ω so $\|\Omega-f\|\le\sqrt{2v}/h_0$. For any normalized A spinor, the free vector $a^\dagger f$ has norm $1/\sqrt2$ and lies in the free addition shell. Thus the norm of $a^\dagger\Omega$ outside the exact line is at most $\sqrt{2v}/h_0+\sqrt{v/2}/h_1$. The total addition weight is exactly $1/2$ since the unique ground is symmetric, the A density is scalar by irreducibility and particle-hole symmetry takes its trace to its complement. Subtracting the squared leakage yields the quoted lower bound. The rational certificate uses $u=29$ in v, the worst endpoint.

These estimates have finite support in volume and coupling. The old one-cell calculation of [much smaller gaps](../LAW-0298/island.md) at u = 100 and 1000 concerned the **original** cell. The compressed estimate cannot establish a phase transition near its endpoint, or extrapolate the repaired gap at stronger coupling. The twists, hopping and Hamiltonian clock are imposed. The ratio of line energy to hopping can be measured as a ratio of phase frequencies, with a charge reservoir needed for an addition probe. The one-site box provides no calibration of spatial length.
