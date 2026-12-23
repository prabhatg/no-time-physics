# Why equilibrium rejects uniform three-dimensional growth

[Matrix constructions](graphs.py) · [Exact ball counts](graphs.log) · [Counting examples](stability.log)

## Equal-energy competitors

Use a bipartite matrix $A=\left(\begin{smallmatrix}0&B\\ B^T&0\end{smallmatrix}\right)$ for examples, without imposing it on the search. The only requirement for a ground graph here is $BB^T=16I$ with entries 0 or ±1. A 16 by 16 Sylvester Hadamard matrix gives an isolated complete bipartite cell of 32 vertices. Disjoint unions are exact minimizers.

There are connected minimizers as well. Take two ports per cell on each side, H the unnormalized two by two Hadamard block repeated at every cell and $S_v$ a permutation shifting the second port by v while fixing the first. On a periodic lattice take

$$
B=H S_{v_1} H S_{v_2} H S_{v_3} H .
$$

Each H multiplies the squared norm by two. For fixed endpoint ports the three intermediate binary choices give distinct subset displacements when the periods are sufficiently large. Each row has 16 entries of modulus one. Choose shifts (1,2,4) in one dimension, $(e_1,e_2,2e_1)$ in two, or $(e_1,e_2,e_3)$ in three. These coordinates describe competing witnesses only. None are supplied to the energy law.

A step moves at most a bounded number of cells. Two steps can realize any positive or negative coordinate unit and the zero displacement. Both ports are reachable. Before wrapping, graph balls are sandwiched between ordinary lattice balls at two constant multiples of the radius. Hence the infinite covers have volume growth exponents 1, 2 and 3 at the same energy and degree. The signed quantum walk itself is trapped in all three. For the unsigned support random walk the acoustic branch has a nondegenerate quadratic maximum, giving the same return exponent d/2 in dimension d by Gaussian scaling, with a lazy step to remove bipartite parity. This is a different probe.

|Example|Total sites|Components|Vertices within 2 hops|Within 6|
|---|---:|---:|---:|---:|
|Complete cells|2048|64|32|32|
|Line|2048|1|46|158|
|Plane|2304|1|58|458|
|Space|2048|1|70|1118|
|Permuted layers, one seed|2048|1|102|2048|

These are exact integer counts for the specified finite matrices, not estimates with sampling errors. The last row illustrates competition. The proof below does not assume that a single draw is typical.

## Many connected minimizers without lattice structure

Take N = 32L. On each side index vertices by a four-bit type and one of L copies. Multiply four layers of unnormalized Hadamard switches. Layer j pairs types differing in bit j, with **an arbitrary bijection of copies** on each of the eight type pairs. Each two-wire switch has the two by two Hadamard matrix. Finish with an independent permutation of the L outputs within each type.

There is precisely one path from an input to each output **type**. The target type fixes which of the four bits change. No amplitudes add or cancel in the product. Hence each row has exactly 16 signed entries and $BB^T=16I$. This construction injects $(L!)^{48}$ choices into labelled supports. The sixteen output permutations can be recovered from unchanged-type paths. After undoing them, single-bit paths recover all thirty-two inter-type bijections. No internal circuit descriptions are counted twice.

Connectivity costs little. Contract unchanged-type edges and keep single-bit edges. This contains a lift of the four-cube. Fix the bijections on a spanning tree provisionally to identify copy labels by transport from the root. On one non-tree edge require that the resulting root permutation be a single L-cycle. There are $(L-1)!$ choices instead of $L!$, ensuring connectivity. This leaves at least $(L!)^{48}/L$ connected minimizers. Their log count is at least $\tfrac32 N\log N-O(N)$. No randomness theorem on expanders is needed.

## Counting the proposed geometric phase

Fix constants C and p independent of N. Test the condition $|B(v,r)|\le C(1+r)^p$ for **all vertices and graph radii**. This includes uniformly bounded-growth cubic geometries. It bounds the degree by a constant K. For any fixed small δ > 0 repeatedly remove balls of bounded size with at most δ times their size edges leading outside.

To see why this works, take an induced remainder and any vertex. Its intrinsic balls still satisfy the same upper bound. If every successive radius through R grew by more than $1+\delta/K$, the exponential eventually exceeds $C(1+R)^p$. Thus some ball has next shell of size at most δ/K times its volume. Every edge leaving it ends in that shell. R is a constant independent of N. Remove the ball and continue. At most δN edges cross the resulting parts.

Encode a graph by listing vertices in block order, marking cuts, specifying signed internal edges within the bounded blocks and listing the at most δN crossing edges. This costs at most

$$
N!\exp[O_{C,p,\delta}(N)]\,N^{2\delta N}
$$

possibilities, with signs included. Thus the log count is at most $(1+2\delta)N\log N+O(N)$. Every such graph has Boltzmann weight no larger than a minimizer for b ≥ 2. The lower count of minimizers wins. For $0\le b\le2$ the log weight relative to a degree-16 witness is at most O(N), uniformly over this bounded-degree class, since each energy and entropy per vertex is bounded. The same asymptotic conclusion holds at all temperatures, including temperature sequences.

For any fixed $\eta>0$, for sufficiently large N divisible by 32, the probability is at most

$$
\exp[-(1/2-\eta)N\log N]
$$

by taking δ small enough. This also holds conditioned on connectivity. No claim about a useful small-N crossover follows from these asymptotics. Even if additional graph energies are allowed, a bounded O(N) advantage at fixed positive temperature cannot by itself offset this counting deficit. One needs a comparable log weight or a change of measure, support or growth criterion.

**Scope.** The probability statement assumes equal counting of labelled switch states at equilibrium and the chosen coupling ratio. It does not rule out approximate dimensions on a finite interval, nonuniform growth with exceptional vertices, a different prior, irreversible growth, correlated edge dynamics or an extra interaction whose low-energy advantage becomes decisive as temperature vanishes. Uniformly bounded polynomial growth is stronger than measuring a spectral exponent near three in one band.

## Unsigned control

For nonnegative graphs the cancellation $A^2=16I$ is impossible since a length-two walk between distinct endpoints has positive weight. The signed optimum does not automatically transfer to unsigned matter. In a separate degree-six regular comparison the [van Dam–Haemers–Koolen theorem](https://arxiv.org/abs/1210.8273) maximizes mean absolute eigenvalue at disjoint incidence graphs of projective planes of order five. This minimizes our zero-chemical-potential ground energy at equal edge count. The [replay](unsigned.py) constructs the plane over the field of five elements. Its mean is $(6+30\sqrt5)/31=2.35748514$, compared to 2 for a side-six cubic torus and 1 for complete 6-by-6 cells. Compare at equal total size by replication. This is an established extremum, not an unrestricted solution for irregular positive graphs.
