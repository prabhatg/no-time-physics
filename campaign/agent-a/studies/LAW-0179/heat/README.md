# A displacement measurement does not identify the heat contact

**Result.** For one Abelian generator on the proposed 64³ array at N=1, the normal displacement gives a contact weight **−23.90661** against −4. A local change of the meter preserves its charge calibration and changes the weight to −20.37422. Even with an arbitrary spectrum at the prescribed mode density, the two heat readings cannot agree simultaneously. A selected canonical subsystem in the same vacuum carries .12095 nats per mode.

Internal physical review. Received the [Hamiltonian and constraints](../protocol.md), the proposed displacement and [earlier comparison](../../LAW-0178/contact/README.md). No current-generation code or scores were shared. [Prospective design](protocol.md) · [Gaussian calculation](boundary.py) · [numerical outputs](boundary.log) · [exact checks](guards.py). All units, the plane and the regulator are inherited conventions. The contact bridge to gravity is a hypothesis. No Einstein equation, thermal bath, horizon geometry or material detector is derived.

## Which displacement?

Let g be the site gradient on the lattice, E restriction of a site scalar to the four vertices of every ring, B the oriented difference there, and R extraction of oriented lattice edges. Then $Rg=BE$, $L_f=B^\dagger B$ and $R^\dagger R=4N$. Use the phase-space sign of the parent protocol. Eliminating A gives
$$
 A=R^\dagger B\theta/(4N),\qquad P=R^\dagger B L_f^+ n.
$$
The superscript + denotes the inverse on zero-sum vectors, zero on constants. The divergence $g^\dagger P=E^\dagger n$ holds since each n has zero sum. Internal ring charge continuity therefore gives a natural electric displacement. **Its normalization differs from that of a canonical momentum.** Let U map each oriented edge field to the sum around each spatial face once, before copy replication. Since $B L_f^+ B^\dagger$ removes the constant circulation on each face, the unreduced commutator matrix, divided by i, is
$$
 K=I-U^\dagger U/16.
$$
For a closed contractible current j, a Weyl impulse $\exp(i j^\dagger A)$ shifts P by Kj even after reduction. For a plaquette boundary divided by two, $j^\dagger j=1$ and $j^\dagger K j=9/16$. A null pulse shifts it by zero. Thus a charge calibration on a longitudinal source cannot be used to infer unit transverse shift. The local meter $P'=(I+U^\dagger U/16)P$ has the same divergence and infrared normalization, yet differs in the ultraviolet. Measuring both the scalar-potential response and the transverse impulse shift can reject one such meter.

**A failed check retained.** Zero-mode projection must be applied with the closed current on the A leg of the commutator. An initial assertion required the removed term to vanish when multiplied by $U^\dagger$ on the right. It failed. [Exact witness](guards.log) at Fourier phases (−1,i,1) gives an entry $(1+i)/6$. On nonzero momentum the gauge zero vector in the coordinates below is $v=\Lambda^{-1}F^\dagger g$, up to normalization. Its A image is proportional to g and vanishes under U. Its P image need not be longitudinal. P already obeys the Gauss identity on physical states. The corrected assertion checks left multiplication by U at every momentum. No score uses an open A leg alone.

## Ground-state calculation

Work in J=1 units. Use edge Fourier phases measured from primal base sites. Each momentum has three faces. For one copy let C collect the orthonormal edge-gradient patterns on each ring, in order $(1,0,-1,0)/\sqrt2$, $(0,1,0,-1)/\sqrt2$, $(1,-1,1,-1)/2$. Let $\Lambda$ be diagonal with entries (2,2,4) per ring. Define V on ring sites by $BV=C\sqrt{\Lambda}$. Explicitly $V=B^\dagger C\Lambda^{-1/2}$. For the symmetric copy coordinate, use $\theta=V\sqrt{2\Lambda}\,q$, $n=V(2\Lambda)^{-1/2}p$. Thus the kinetic energy is $p^\dagger p/2$. With $F=R_1^\dagger C$ for one copy,
$$
 \Omega^2=\Lambda(I-F^\dagger F/4)\Lambda,\quad
 A=F\Lambda q/\sqrt{8N},\qquad
 P=\sqrt{N/2}\,F\Lambda^{-1}p.
$$
The orthogonal copy differences decouple and are invisible to both sums. One eigenvalue vanishes at nonzero momentum and three vanish at zero. Indeed $FF^\dagger/4=K$ has eigenvalue 1 exactly on curl-free edge fields. The constraint and fixed harmonics remove those directions. The remaining vacuum has covariances $\Omega^+/2,\Omega/2$ on q,p respectively, and zero symmetric mixed covariance. A second calculation on the 12 site coordinates at L=8 uses the kinetic square root including its kernels. The induced edge covariances agree to 1e−9. Numerical null threshold 1e−9 in squared frequency separates the modes on these finite grids. These are continuous oscillators. A one-particle microscopic Hilbert space need not realize this vacuum.

## A heat obstruction independent of spectral normalization

For every transverse momentum pair, average the x component of the P covariance over all x momenta. This gives the eigenvalues of the restricted normal covariance on one yz plane. The single zero is removed. With one primal unit of area per site, $s_0=1/(4\pi)$, and $E_1(x)=\int_x^\infty e^{-u}du/u$,
$$
 D(s)=L^{-2}\sum_{\lambda>0}e^{-s\lambda},\quad
 C_h=-\tfrac12 L^{-2}\sum_{\lambda>0} E_1(s_0\lambda),\quad
 W=2+12C_h.
$$

| L=64 | D at s₀ | D at 2s₀ | Cₕ | W |
|---|---:|---:|---:|---:|
| Target | 1 | .5 | −.5 | −4 |
| P, N=1 | .991814 | .983939 | −2.158884 | −23.906606 |
| P, N=16 | .880398 | .776092 | −.830658 | −7.967890 |
| P, N=64 | .605092 | .373347 | −.300502 | −1.606024 |
| Improved, N=1 | .984924 | .970330 | −1.864519 | −20.374222 |

**Exact exclusion.** At positive-mode density d per area, Cauchy–Schwarz yields $D(s_0)^2\le d D(2s_0)$. Within the 1% tolerances this forces $d\ge .99^2/.505>1.94$. The normal meter has $d=1-L^{-2}$ and even the thermodynamic limit fails. Increasing N rescales eigenvalues but adds no resolved normal modes. Counting extra measured channels would change the model. Even ignoring the second scale the [earlier convexity exclusion](../../LAW-0178/analysis.md) still applies to the D and C pair. Neither argument excludes a different microscopic route to gravitation.

## Entropy with a noncanonical sensor

Select yz plaquette boundaries every second transverse site and divide by two. They have disjoint edge supports. Denote their Fourier current by $j=U^\dagger e_x/2$. For each coarse momentum average $j^\dagger X j$ over all x momenta and the four transverse aliases. For $X=\mathrm{Cov}(A),\mathrm{Cov}(P),K$ call these real averages Q, Pₛ and k respectively. With $d_y=\cos k_y,d_z=\cos k_z$, the averaged commutator is
$$
 k=(10-d_y^2-d_z^2)/16.
$$
In particular $1/2\le k\le 5/8$. The selected pairs admit a canonical basis by multiplying the momentum coordinates by the inverse of their restricted commutator matrix. This leaves the selected algebra unchanged. A dense restricted matrix check on L=8 agrees to 1e−9 in squared symplectic eigenvalues. The symplectic eigenvalue $\nu=\sqrt{Q P_s}/k$ is N independent because the variances scale oppositely. Each mode contributes $(m+1)\log(m+1)-m\log m$ nats with $m=\nu-1/2$.

| L | Selected modes | Total nats | Nats per mode |
|---|---:|---:|---:|
| 8 | 16 | 1.931630 | .120727 |
| 16 | 64 | 7.739942 | .120937 |
| 32 | 256 | 30.963147 | .120950 |
| 64 | 1024 | 123.853428 | .120951 |

The last step changes the density by less than .000001 nat. This supports area scaling over these sizes for this particular subsystem. The earlier .11534 per Gaussian mode and 2.10565 per full fan arm are different measurements. This calculation does not partition space into two halves. A coherent Weyl displacement changes means alone, preserving this entropy even when the work is nonzero. A proposed entropy–energy relation must specify the subsystem and include the source.

Run **bash replay.sh** with the parent requirements. [Z3](guards.log) checks nine exclusions and one feasible density control. The corrected projector witness uses exact symbolic matrices. The guards do not verify special-function arithmetic, the continuum limit or the physical interpretation of W. No time or distance inference is used here. Momentum labels diagonalize an assumed periodic graph, and the energy normalization presumes continuous Hamiltonian evolution.
