# Every finite periodic slab with the original determinant

**Analytical extension, exploratory.** Retain the [Wilson Hamiltonian](../LAW-0298/dynamics.md), arbitrary positive integer periods and depth N, periodic boundary conditions, zero background connection, the original determinant cap and any finite g > 0. After factoring the exact free $A_1(0)$, **the ground state is unique**. It has nonzero overlap with the Fock vacuum of the interacting modes defined below. In particular it is an SU(16) singlet and neutral modulo 32. The proof includes momenta with nonzero spin hopping. It gives no volume-independent or depth-independent gap and makes no claim about a repaired cap.

## Which modes communicate with the cap?

At zero momentum the $N-1$ free dimers $(A_{j+1},B_j)$ decouple, each with one negative and one positive band per component. Filling the negative bands gives a unique ground state and changes charge by a multiple of 32. Set these dimers and the factor $A_1(0)$ aside. Write W for the remaining one-flavor Hermitian one-particle hopping and $m=2[2N(V-1)+1]$ for its dimension at spatial volume V. W commutes with spin reversal $J=i\sigma_y$ times complex conjugation in the position basis, since complex conjugation reverses momentum and spin reversal changes the sign of all three Pauli matrices. Here $J^2=-1$.

For every nonempty open real interval I the spin pair vectors
$$
e^{-sW}e_{B_N,x,\alpha},\qquad x\text{ any site},\quad \alpha=\uparrow,\downarrow,\quad s\in I
$$
span the one-particle space. To see this, orthogonality on I implies orthogonality to every power of W applied to each cap vector by analyticity. Fourier summation isolates each k. At zero momentum only $B_N$ remains. At nonzero momentum, $t(k)=\sum_i(1-\cos k_i)>0$. On B, $W^2$ acts by $|\sin k|^2 I+D^\dagger D$, with $D_{ij}=t(k)\delta_{ij}-\delta_{i,j+1}$. This tridiagonal matrix has nonzero entries $-t(k)$ between adjacent layers. Successive powers on the last layer reach every B layer by triangular elimination. One more action of W followed by subtraction of the B part gives all A layers because D is invertible.

## Sixteen identical words

Use the exterior Fock space of this one flavor, with empty vacuum v and dimension $d=2^m$. Write $c_x=b_{B_N,x,\uparrow} b_{B_N,x,\downarrow}$. In flavor order the vertex has no inter-flavor parity strings because each factor is even. Dropping the additive constant, the Hamiltonian on all flavors is
$$
H=\sum_{i=1}^{16}d\Gamma(W)_i-g\sum_x\left(c_x^{\otimes16}+(c_x^\dagger)^{\otimes16}\right).
$$
Ordering the filled cell by spin instead of flavor changes the sign by $(-1)^{\binom{16}2}=1$. The exterior lift of J is antiunitary, fixes v and commutes with both pair insertions and the free transfers $\Gamma(e^{-sW})$. Its square is fermion parity. In particular every product B of these operators has real trace and real vacuum amplitude, even though B can have complex matrix entries. The finite-dimensional Dyson expansion of $S=e^{-H}$ converges absolutely and integrates $B^{\otimes16}$ against a positive measure on words with ordered times in a unit interval. This is the point of retaining the spin pair within one copy.

Call a normalized determinant on a J-invariant occupied subspace a paired Slater, allowing any overall phase and including v. These form a compact set in finite dimension. A free interval sends a paired Slater to a nonzero scalar multiple of another. The insertion $c_x$ contracts by a Kramers pair. If the first vector has nonzero projection on the occupied subspace, the two projections are orthogonal with equal nonzero norm. The result removes that pair of directions. Otherwise it vanishes. Pair creation gives the corresponding statement using the unoccupied subspace. These facts apply equally to conjugated pairs from free evolution.

## Reaching the vacuum

Move all free intervals in a word to the left. An annihilator at time s now contracts by $e^{-sW}e_{B_N,x,\alpha}$. The two spins at the same x and s are partners under J up to sign. For a paired Slater of rank $2r>0$, divide the time interval into r disjoint ordered open subintervals. The spanning result gives a nonzero projected pair in the first subinterval, then one for the new Slater in the second, and so on. Thus a word of r annihilation pairs reaches the vacuum with nonzero amplitude. Continuity in the times gives a set of positive measure. Adjoint time reversal of a word exchanges annihilations and creations and preserves its weight.

In particular one can go from v to the fully occupied Slater and back in one unit interval. Words of $m/2$ creation pairs followed in physical order by $m/2$ annihilation pairs kill all other inputs and have only vacuum output. Their integrated contribution is a strictly positive multiple of $|v^{\otimes16}\rangle\langle v^{\otimes16}|$. Subtract a sufficiently small positive fraction so that
$$
S'=S-\epsilon |v^{\otimes16}\rangle\langle v^{\otimes16}|
$$
remains positive definite. The positive measure on words remains, including all words using only annihilations or only creations.

Let $\mu$ denote the original one-interval measure restricted to annihilation-only words A, including the zero-insertion word. Set $u_A=A^\dagger v$. Reachability and compactness give a constant
$$
c=\min_{z\ \mathrm{paired\ Slater}}\int |\langle u_A,z\rangle|^{16}\,d\mu(A)>0 .
$$
This function is continuous since only up to $m/2$ insertions contribute. No assertion that paired Slaters exhaust all states is needed.

## The norm on unrestricted Fock space

For each nonzero product B there is a paired Slater z attaining its full operator norm, even allowing odd states in the maximization. Here are details because restricting the trace to a paired subspace could miss a competing sector.

Introduce a fresh ancillary spin pair for each insertion. Exchange the site pair with its ancillary pair by a one-particle swap respecting J, lifted to the exterior space. Taking the ancillary input empty and output full realizes pair annihilation up to a fixed sign. Taking input full and output empty realizes creation. The sign is constant because a full pair crosses any number of spectator fermions with even parity. Each ancillary pair is touched only once. Thus on the enlarged Fock space, up to a sign,
$$
M=P_{\rm out}\Gamma(U)P_{\rm in}= B\otimes |\mathrm{out}\rangle\langle\mathrm{in}|,
$$
where U multiplies the one-particle swaps and free maps, and the P's fix only the designated ancillary occupations. Each P is a norm limit as $R\to\infty$ of
$$
R^{-q}\Gamma\big(I_{\rm system}\oplus(R\Pi_{\rm occupied}+R^{-1}\Pi_{\rm empty})\big),
$$
with q occupied ancillary orbitals and complementary ancillary one-particle projections. Consequently M is a norm limit of positive scalars times $\Gamma(U_R)$ with $U_R$ commuting with J.

The norm of $\Gamma(U_R)$ is the product of singular values greater than one, attained by filling the corresponding right singular subspace. This follows by exterior lifting a singular value decomposition. That subspace is J-invariant since $U_R^\dagger U_R$ commutes with J. By compactness a subsequence of maximizing paired Slaters yields a maximizing paired Slater for M. Since $M\ne0$, any maximizing vector is in the range of $P_{\rm in}$. Its occupied space contains every prescribed full input orbital and is orthogonal to every prescribed empty input orbital, by the one-orbital occupation expectations. Removing the input ancillas therefore leaves a paired system Slater z with $\|Bz\|=\|B\|$.

## Trace comparison

For any B from the expansion of $S'^n$, choose the maximizing z above when B is nonzero. Since z is a top right singular vector, $\|Bu_A\|\ge\|B\|\,|\langle z,u_A\rangle|$. Each nonzero $Bu_A$ is a multiple of a paired Slater. Applying the definition of c twice gives
$$
\iint |\langle u_C,Bu_A\rangle|^{16}d\mu(C)d\mu(A)
\ \ge\ c^2\|B\|^{16}
\ \ge\ c^2 d^{-16}|\operatorname{Tr}B|^{16}.
$$
The amplitudes are real because each is a vacuum amplitude of a word. The left side uses only annihilation words C on the left and adjoint creation words $A^\dagger$ on the right. All other outer words contribute nonnegative sixteenth powers as well. Integrating over B proves
$$
\operatorname{Tr}(S'^n)\le d^{16} c^{-2}
\langle v^{\otimes16}|S'^{n+2}|v^{\otimes16}\rangle.
$$
Divide by the largest eigenvalue of $S'$ to power n and take $n\to\infty$. The top eigenspace has nonzero vacuum overlap. If the top eigenvalue of S were degenerate then the rank-one subtraction would leave that eigenvalue unchanged, and every maximizing vector of $S'$ would have zero vacuum overlap by the Rayleigh inequality. This contradiction proves uniqueness. The same trace comparison before subtraction proves vacuum overlap for S itself. Symmetry of that vacuum fixes the ground ray's symmetry character.

This is a strict finite-system result. Neither c nor the subtraction size is controlled uniformly. A vanishing thermodynamic gap, including collapse through symmetry breaking, remains possible. Spatial periods and Hamiltonian time were inputs throughout.
