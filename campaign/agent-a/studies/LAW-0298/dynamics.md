# Does the boundary really disappear?

[Initial tests](forecast.md) · [exact kernels and intervals](slab.log) · [strong-coupling proof](uniform.md) · [one-cell counterexample](island.md) · [magnetic test](field.md)

## One Hamiltonian

Use an even periodic cubic lattice of linear size at least four, internal depth $N\ge1$, two fields A and B per layer, each a two-component spinor in a 16 of Spin(10). The depth is an internal regulator coordinate. With the hopping unit set to one, write

$$
H=K+g\sum_x d_x,\qquad
K(k)=\begin{pmatrix}h&D\\D^\dagger&-h\end{pmatrix},
\quad h=\sum_i\sigma_i\sin k_i,\quad
D_{ij}=t\delta_{ij}-\delta_{i,j+1},\quad t=\sum_i(1-\cos k_i).
$$

K denotes the corresponding second-quantized operator. The scalar cell term $d_x=1-P_x+|G_-\rangle\langle G_-|$ acts only on $B_{N,x}$, with $P_x=|G\rangle\langle G|$ and $G_-=(|0\rangle-|F\rangle)/\sqrt2$. The original $G=(|0\rangle+|F\rangle)/\sqrt2$ recovers the [parent interaction](../LAW-0297/mirror.md) up to a constant. Replace its independent projector-assisted hopping by the actual dispersing slab. A [quartet repair](symmetry.md) changes G. Both models have finite-range Hermitian Hamiltonians and positive transfer $e^{-\delta(H-E_0)}$ for positive imposed Euclidean step. The norm-square reflection argument uses Hamiltonian time and the full Fock space. Gauge fields are external. For context on boundary localization see [Kaplan](https://doi.org/10.1103/PhysRevLett.132.141603). The conclusions here concern this explicit lattice.

## Projection and its trap

At zero momentum $A_1$ commutes with H for **all** g. This mode alone does not prove a mobile chiral pole at finite g. At fixed volume sending g to infinity replaces the cap by its ground state, so the surviving hopping deletes column N of D. The missing column leaves one normalized A vector per component,

$$
w_j=t^{j-1}/\sqrt{S},\qquad S=\sum_{j=0}^{N-1}t^{2j}.
$$

It annihilates the adjoint of the rectangular hopping by the recursion $t w_j=w_{j+1}$. The remaining squared singular values are $1+t^2-2t\cos(\pi l/N)$ for $1\le l<N$ by the tridiagonal sine transform. Thus the exact unpaired branch has spin Hamiltonian h and vanishes at **all eight** corners. At g=0 the original square D has determinant $t^N$ and both surfaces are present at the origin. The strongly interacting cap has changed where the low states live.

| π entries | multiplicity | velocity determinant sign | first A weight, N=4 | last A weight |
|---:|---:|---:|---:|---:|
| 0 | 1 | + | 1 | 0 |
| 1 | 3 | − | 1/85 | 64/85 |
| 2 | 3 | + | 1/4369 | 4096/4369 |
| 3 | 1 | − | 1/47989 | 46656/47989 |

The signed sum is zero. A first-layer detector can easily miss compensators. The seven nonzero corners have net sign −1. At one unit of external flux the [rank calculation](field.md) finds four exact channels at the symmetric holonomies on a 6×6 transverse torus. The largest first-layer weight is 0.9926490. At fixed plaquette flux changing two Wilson lines removes all exact crossings in that example. The lattice and inversion hypotheses matter.

## An explicit bound with finite g

The following proof supplies conservative constants independent of the volume, N and ground state. It works for either cell. Let $q_x=\langle Q_x\rangle$, $Q_x=1-P_x$. Write the entire hopping star touching one cap as $S_x=b^\dagger\eta+\eta^\dagger b$. Here b is the vector of 32 cap annihilators and η includes the $3A_N$ term, six A neighbors with coefficient −1/2, and six B neighbors with spin matrix of modulus 1/2. The canonical anticommutator matrix of η is $12I$ by $9+6/4+6/4=12$. Dividing by $\sqrt{12}$ gives 32 orthogonal modes outside this cap. Each pair exchange has norm one after this division. Thus

$$
M=\|S_x\|\le32\sqrt{12}<111,\qquad
C=\|S_xP_x\|=4\sqrt{12}<14.
$$

The second equality follows from $P_x S_x^2P_x=16\cdot12 P_x$, using the one-body density $I/2$ and zero pairing. Reset this cap alone to G, retaining the reduced state on the rest. All untouched expectations are unchanged and the new star expectation vanishes. Variational comparison with an unrestricted ground state gives $0\ge gq_x+\langle S_x\rangle\ge(g-M)q_x-2C\sqrt{q_x}$. Thus $\sqrt{q_x}\le s=28/(g-111)$ for $g>111$.

Let a annihilate the normalized A vector w at a nonzero corner with a fixed spin and flavor. The exact relation $[H,a]=-c b_k$ has $c=t^N/\sqrt S\le6$, and $b_k$ the corresponding normalized cap Fourier mode. For the selected local component define $X=Q bP-P bQ$. The odd states reached from G cost one unit, so $[d,X]=Q bP+P bQ$. Write $a'=a+(c/g)X_k$. Then

$$
[H,a']=-c(QbQ)_k+(c/g)[K,X_k].
$$

Use $\|Y\|_\Omega^2=\langle Y^\dagger Y+YY^\dagger\rangle$. Both $\{X,X^\dagger\}\le I$ and $\{QbQ,Qb^\dagger Q\}\le Q$ follow by compression of the canonical anticommutator. Disjoint odd operators anticommute. Thus $\|X_k\|_\Omega\le1$ and $\|(QbQ)_k\|_\Omega\le s$.

For clarity, $\|S_x bP\|\le\sqrt{12}+C$ by commuting S through b. The other piece has $\|S_x P bQ\|\le C$. The two domain projections are orthogonal, giving $\|S_x X\|,\|S_x X^\dagger\|\le\sqrt{492}$. Hence $\|[K,X_x]\|\le2\sqrt{492}$. Its support has radius one. In the Fourier anticommutator sum each translated star can overlap at most 25 others including itself. Thus $\|[K,X_k]\|_\Omega\le\sqrt{50}\,2\sqrt{492}<314$.

For the total normalized addition and removal spectral weight μ of the **original** a above energy δ, restrict the two state vectors of the dressed field to high energies, use their second moment and add the norm of the dressing. This gives

$$
\sqrt{\mu((\delta,\infty))}\le \frac6g+\frac6\delta\left(\frac{28}{g-111}+\frac{314}{g}\right).
$$

At imposed $g=10^6,\delta=0.01$, the [rational lower bound](slab.log) inside the window exceeds **95.78%**. Lean checks the scalar implication above 95%. The [higher-order argument](uniform.md) gives the stronger asymptotic window $O(g^{-3})$ at fixed desired weight with unspecified constants. Its proof uses local commutator bounds, a reset in the dressed frame and two discrete symmetries. The [one-cell solution](island.md) shows why a finite-g exact zero cannot be inferred from such concentration.

These calculations do not exclude a useful gap at intermediate g. They reject the strategy of making a uniformly clean chiral spectrum simply by increasing the cap coupling. A gauge-invariant experiment in a fluctuating field requires dressing the charged insertions and enforcing Gauss law. This charged spectral theorem assumes a global symmetry.
