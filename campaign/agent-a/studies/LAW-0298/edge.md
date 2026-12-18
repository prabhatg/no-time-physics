# An eight-chain gap and a four-chain counterexample to a finite-size claim

[Forecast](edge-plan.md) · [Exact spectral checks](edge.py) · [Results](edge.log)

**Finding.** Eight exposed Majoranas at one end can acquire a unique symmetric ground state. Four at a single isolated end retain a doublet. Four finite chains with **both** ends accessible can nevertheless have a unique gapped ground state at fixed length. A finite-box gap alone is insufficient evidence of mirror removal.

## Model and isolated ends

Use m flavors in each of L open cells, with Majoranas $A_{j,i},B_{j,i}$ squaring to one and anticommuting for distinct labels. Time reversal is antiunitary, fixes A and negates B. On the full chain it squares to +1 in the representation pairing A and B into ordinary complex modes. Impose fermion parity. With supplied energy coefficients take

$$
H=i\sum_{i=1}^m\left(u\sum_{j=1}^L A_{j,i}B_{j,i}
+v\sum_{j=1}^{L-1}B_{j,i}A_{j+1,i}\right)+w[W(A_1)+W(B_L)].
$$

Use the 14 signed quartics of [Fidkowski and Kitaev, Eqs. (8) and (14)](https://arxiv.org/pdf/0904.2197#page=3) for m = 8, reproduced as signed index tuples in the script. For m = 4 take $W(c)=c_1c_2c_3c_4$. The overall scale convention is fixed by the displayed H. All results count both parity sectors unless otherwise specified.

**Exact integer spectra.** Pair consecutive isolated Majoranas as $f_j=(c_{2j-1}+i c_{2j})/2$. The characteristic polynomials and energies at w = 1 are

| m | Characteristic polynomial | Energies (multiplicities) | Gap above ground space |
|---|---|---|---:|
| 4 | $(x^2-1)^2$ | −1 (2), 1 (2) | 2 |
| 8 | $(x+14)x^8(x-2)^7$ | −14 (1), 0 (8), 2 (7) | 14 |

For eight, the real even ray $(|0\rangle-|1111\rangle)/\sqrt2$ achieves −14. The Hamiltonian preserves parity and time reversal, so uniqueness ensures symmetry of the ground ray. For four the entire Hermitian even algebra has basis identity, six $i c_i c_j$, and the quartet. All six bilinears are odd under this antiunitary at **one** end. Every symmetric Hamiltonian confined to these four modes is therefore a constant plus a real multiple of W. Even at fixed end parity there are two states in the selected sector. Adding compensating degrees of freedom changes the premise.

At $u=0,v=w=1$ the end Hamiltonians and all $m(L-1)$ dimers are disjoint even operators. Each dimer contributes energies ±1. Exact convolution counts every Fock state, including $2^{24}$ states at m = 8 and L = 3. For all L ≥ 2, the eight-chain ground energy is $-28-8(L-1)$, unique with gap 2. The four-chain value is $-2-4(L-1)$ with four ground rays and a gap of 2 above that multiplet. The script checks L = 2 and 3.

## A certified path with moving fermions

As an additional check after the forecast, take two adjacent groups of eight Majoranas of opposite time-reversal signs and use the original pair interpolation

$$
H(s)=(1-s)(W(A)+W(B))+s\sum_{i=1}^8 i A_i B_i,\quad 0\le s\le1.
$$

**Certified full interval.** The gap exceeds $83663/64000>1.3072$ throughout. To reproduce the bound, represent $A_i$ and $B_i$ by Jordan–Wigner X and Y operators with the same preceding Z string. The 256-dimensional matrix at $s=j/64$ becomes integral after multiplication by 64000. Split by graph connectivity and compute the characteristic polynomial of each real symmetric block exactly. Floating-point eigenvalues only propose rational cuts. For a characteristic polynomial P and a cut a off its zeros, sign changes of the coefficients of $P(a-x)$ count eigenvalues below a exactly by Descartes' rule since all roots are real. Check the numbers below and above both proposed levels, allowing excited degeneracy. The least grid gap is enclosed by $[119663,119669]/64000$. The operator norm of the derivative is at most $28+8=36$ by the triangle inequality. Each ordered eigenvalue moves by at most 36 times the parameter displacement. The nearest sampled point is within $1/128$, so the gap loses at most $72/128$.

On a periodic chain start with disjoint intercell pairs, go to the product of individual W terms, then return using intracell pairs. Reversing the order of the two groups only changes the hopping sign, unitarily removable by changing the signs of all eight Majoranas in one group. The product path has the same uniform lower bound for every size. This is an exact certificate for a known construction. It uses a deliberately chosen path of disjoint blocks. Positive Hamiltonian transfer for any imposed Euclidean step follows by exponentiation.

## Finite-size challenge

**Certified interacting counterexample.** At m = 4, L = 2, $v=w=1,u=1/2$ the full 256-state Hamiltonian has a unique ground ray. Integer characteristic-polynomial counts enclose its first gap in $[0.1644254645,0.1644254675]$. The intracell hopping allows the opposite ends to communicate through the dimers. This Hamiltonian still preserves both symmetries.

**Length control.** Switch off w only, retaining the same nonzero u and v. The first Fock gap is twice the smallest singular value of the bidiagonal hopping matrix, equivalently the least singular value of $D=I-2\,\mathrm{shift}_{\rm lower}$. All singular values are positive by triangularity. The vector with entries $1,2,\ldots,2^{L-1}$ in geometric progression gives the bound $\Delta\le\sqrt{3/(4^L-1)}$. The leading principal submatrix of $D^T D$ omitting the last coordinate has diagonal 5 and off-diagonal −2, with spectrum above 1. Interlacing and rational bisection of the exact polynomial isolate the smallest root. The gap falls from 0.414213562373 at L = 2 to 0.000022888183 at L = 16, each lower endpoint accurate to $10^{-12}$. This length control uses free chains. It gives no extrapolation for the interacting two-cell gap.

**Transfer to the slab.** Both settings require checking the actual symmetry, the ground multiplicity, a size-uniform energy bound and the location of the low modes. The BDI result describes a specific 1+1 dimensional real-fermion symmetry. It cannot certify a four-dimensional chiral gauge regulator, predict a right-handed neutrino by itself or convert the imposed hopping into an absolute scale. The chain length and Hamiltonian time are inputs. Spectral ratios can be read with a calibrated external phase reference, and a fundamental metric is allowed.
