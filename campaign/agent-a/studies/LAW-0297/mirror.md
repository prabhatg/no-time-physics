# Two positive mirror controls

The [forecast](mirror-plan.md) applies to the 1+1 dimensional test. The Spin(10) cell is exploratory. Both are Hamiltonian constructions with a spatial chain or cubic spatial lattice as appropriate and Euclidean time steps. The spatial spacing, time step, kinetic normalization and ℏ are supplied. [Exact checks](mirror.py) and [results](mirror.log) cover the integer transformation and finite spectra. The continuum identification and volume-uniform arguments below are analytical.

## 1. A tuned 3-4-5-0 mirror

Use four compact chiral bosons φ of period $2π$ with equal-time commutator convention $[φ_i(x),∂_yφ_j(y)]=2πi K_{ij}δ(x-y)$, $K=\operatorname{diag}(1,1,-1,-1)$. The shift charge vector is $q=(3,4,5,0)^T$. The gauge anomaly $q^T K q=0$ and the two chiralities balance. No ordinary opposite-moving bilinear mass carries zero charge. Use gradient Hamiltonian density $∂_xφ^T V∂_xφ/(4π)$ and mirror perturbations $-g_j\cos((Lφ)_j)$. The charge assignments and six-field interactions follow the [Wang–Wen model studied by Zeng, Zhu, Wang and You](https://arxiv.org/abs/2202.12355). The lattice implementation here uses a different basis.

$$
L=\begin{pmatrix}1&-2&1&2\\2&1&-2&1\end{pmatrix},\qquad
T=\begin{pmatrix}
1&-1&0&1\\
1&1&-1&0\\
0&1&-1&-1\\
-1&0&1&-1
\end{pmatrix}.
$$

The two cosine arguments commute by $L K L^T=0$ and are neutral by $Lq=0$. Their lattice is primitive since the gcd of all two-column minors is 1. In particular they do not require choosing between disconnected pinning minima. Doubling the first row changes that gcd to 2. Changing the last charge to 1 gives $Lq=(2,1)^T$, so that neither perturbation then preserves the proposed symmetry.

**Why a gap is possible at one exact point.** Take $V=T^T T$. The change $χ=Tφ$ preserves the compact lattice and the equal-time form since $\det T=1$ and $TKT^T=K$. Fermion parity is preserved because each row has odd norm mod 2. The charges become $(-1,2,-1,2)^T$, the kinetic matrix is the identity, and the arguments are $χ_1-χ_3$ and $χ_2-χ_4$. In standard compact-fermion bosonization with consistent Klein factors these are ordinary Dirac masses of the two composite pairs. The original six-field products use point splitting for repeated charges. Their scaling dimensions at the original free point $V=I$ were both 5. At the chosen kinetic matrix both are 1. This tuning is a substantive hypothesis. Anomaly cancellation alone does not enforce it.

**Regulator and spectrum.** Define the microscopic spatial chain in the composite frame. Give each pair the nearest-neighbor Bloch Hamiltonian

$$
h_m(k)=\sin k\,σ_z+(m+1-\cos k)σ_x .
$$

Here m is the renormalized mass in lattice units. A relation to a bare normal-ordered cosine strength depends on the operator normalization. The Wilson term removes the extra zero at π and preserves the charge of each pair. For $m\ge0$,

$$
E^2=m^2+2(1+m)(1-\cos k).
$$

At $m=1$ for both pairs, filling the negative bands gives a unique symmetric ground ray. Its charge is measured relative to the filled reference. The single-particle or hole gap is 1 for all periodic lengths. The neutral gap is 2 since an excitation carries charge ±1 or ±2 and two opposite charges of equal magnitude can reach that energy. The Euclidean transfer $\exp[-δ(H-E_0)]$ is positive for any supplied step $δ>0$. Reflection about a time slice gives a norm square by taking the adjoint and reversing the time-ordered product. The spatial Hamiltonian is local, though the exponential at finite step need not be finite range.

On three periodic sites one pair has characteristic polynomial $(z-1)(z+1)(z^2-7)^2$. The code enumerates the 4096 Fock occupation vectors of the two pairs. The ground multiplicity is 1. Setting one mass to zero gives two zero modes and ground multiplicity 4, with a gapless dispersion in infinite volume. A decoupled opposite-chirality target with both masses zero stays gapless by construction, with $E=2|\sin(k/2)|$. A target mass perturbation in this frame is also symmetry allowed.

This proves a positive gapped regulator for the **dual** pairs, plus a tuned continuum identification of the mirror interaction. The microscopic chain starts in the composite frame. It does not prove a finite-depth transformation of bare lattice charges 3,4,5,0, selective gapping in a single microscopic chiral gauge regulator or stability of the target against every allowed perturbation. The decoupling is imposed. The critical 1+1 dimensional test carries no four-dimensional mod-16 conclusion.

## 2. A finite Spin(10) cell with mobile excitations

As a separate check, impose two spin components of a 16 of Spin(10) at each cubic spatial site. The cell has 32 complex modes. Both the empty state and the completely filled state are singlets of Spin(10) and of the spin SU(2), since the representations have unit determinant. The central phase i on every creation operator multiplies the filled state by $i^{32}=1$. Use the deliberately high-order on-site term

$$
H_x=-g(|F\rangle\langle0|+|0\rangle\langle F|),\qquad g>0 .
$$

It preserves fermion parity and this center, and does not conserve a continuous total occupation number. The states $(|0\rangle\pm|F\rangle)/\sqrt2$ have energies $\mp g$, with $2^{32}-2$ remaining states at zero energy. The unique local ground state G has one-body density $I/2$ and zero pairing expectation. These facts use the two-state block, without diagonalizing a matrix of dimension $2^{32}$. Replacing 16 labels by 15 would instead give $i^{30}=-1$ and forbid this particular term. A chemical potential could still empty such a finite cell. The cell does not by itself diagnose a spacetime anomaly.

Let $P_x=1-|G\rangle\langle G|$ and $X_x^a=|a\rangle\langle G|$, where a ranges over the 32 one-occupation states. Add the even bond term $-J\sum_a(X_x^a X_y^{a\dagger}+\text{h.c.})$ using graded local operators and $J\ge0$. This transports an odd excitation into a neighboring ground cell. It acts by two-state swaps of magnitude J and vanishes elsewhere. Each bond is bounded below by $-J(P_x+P_y)$. The product of G states remains an eigenstate, and on a periodic cubic lattice of degree six,

$$
H+gN_{\rm sites}\ \ge\ (g-6J)\sum_x P_x .
$$

At $g>6J$ the symmetric ground state is unique and gapped, with positive Euclidean transfer. A single mobile excitation has energy $g-2J\sum_i\cos k_i$, saturating the bound at zero momentum. At imposed $g=1,J=1/12$ this gap is 1/2. At $J=g/6$ it closes. The two couplings are independent inputs and would cost 4 if both fitted. For the first toy two free mirror masses would likewise cost 4, in addition to any adjustable kinetic parameters.

The second toy has a prescribed symmetric product sector and projector-assisted hopping. It does not start from a dispersing Weyl mirror boundary. It provides no adiabatic connection from that boundary, proof of anomaly cancellation, confinement mechanism, sterile mass prediction or generated absolute scale. For the broader chiral-lattice proposal see [Wang and Wen](https://arxiv.org/abs/1809.11171). The decisive unresolved test is to generate the gapped mirror in a common microscopic model while retaining the desired chiral pole and the relevant gauge and reflection properties.
