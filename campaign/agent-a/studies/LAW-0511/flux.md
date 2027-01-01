# Does the filled sea really produce a magnetic stiffness?

[Models](gate.md) · [Independent calculation](flux.py) · [Replay](flux.log)

The lead specified A, the square, and three hoppings. This audit derived the sign independently, then added the bulk response, a competing gauge coupling and an exploratory extension to B after seeing the revised gate. Every entry is computed with classical external links and quantum fermions. This tests the transverse response of the vacuum before quantizing the links. No fitted photon velocity is used.

## Gap and vacuum

Set M and the microscopic pitch to one. Write the two Hamiltonians in the β basis as blocks $(B,C;C^\dagger,-B)$, using B here for the mass matrix of either model. For arbitrary unitary links the mass matrix obeys

$$
B\ge \min(1/2-r,1-8r)\,I\ge .45I
$$

at the three positive r values. The 34 hopping in A has norm at most $7r$, and the 23 matrix element adds at most r to its row bound. Model B has fewer mass edges. For $|E|<.45$ the Schur complement $B-E+C(B+E)^{-1}C^\dagger$ is positive. Continuity from the uncoupled problem gives ten filled levels per site on average. Since the total trace vanishes, the sea energy is $-\operatorname{Tr}\sqrt{H^2}/2$. Local gauge neutrality requires the background charge convention and the dynamical Gauss constraint. A single-particle gap for arbitrary external links is weaker than a many-body gap.

### Leading square

A flux-dependent contractible path needs four spatial steps. Only orbitals 3 and 4 contribute at that order, with equal unit mass. Put $H=\beta+rV$, $L=\{\beta,V\}$. Expanding the square root, the fourth coefficient under the trace is

$$
V^4/16-3L^2V^2/32+5L^4/256.
$$

For A the hopping matrix on a positive link is $-\beta F+i\alpha_j P_4/2$, where F interchanges 3 and 4 on their span and is zero elsewhere. The mass-only terms cancel. Two kinetic insertions on neighboring perpendicular links give zero spin trace. Opposite kinetic insertions separated by a single mass hop give zero because $P_4 F P_4=0$. Four kinetic insertions give trace $-1/4$, from the anticommuting matrices on perpendicular edges. Thus one rooted oriented square contributes $-1/64$. Four roots and two directions give magnetic energy $-K\cos\Phi$, with $K=r^4/8$ at leading order.

For B each spatial matrix is $(-\Gamma+i\alpha_j)S/2$ with $S=F+P_4$. The spatial part of L vanishes. The spin trace around a square is $-1/2$, and $\operatorname{tr}S^4=7$. The same counting gives $K=7r^4/4$. The positive signs of K favor zero flux locally. They do not prove a global preferred flux at finite r.

### All bulk walks through eight steps

A separate computation expands $(I+rL+r^2V^2)^{1/2}$ on orbitals 1 through 4. Reaching orbital 0 and returning from 3 would already need six on-site steps in addition to a flux-sensitive walk. At each displacement the recurrence stores the matrix sum of path products weighted respectively by $1,A,A^2$, with A the signed projected area in an xy field. A step d from x adds $a=x_1d_2$ to A. Multiply each matrix by the next matrix on the left and update the last two moments by the binomial law. A displacement farther from the start than the remaining steps cannot close and is dropped. At order j in the square-root binomial series, append L or two successive V factors to order j−1. Closed second moments enter with $+\tfrac12\binom{1/2}{j}$ from the vacuum sign and the second flux derivative. The resulting static bulk coefficients, evaluated in floating point, are

$$
K_A=0.125r^4+23.0625r^6+937.05078125r^8+O(r^9),
$$

$$
K_B=1.75r^4+48.25r^6-10892.125r^8+O(r^9).
$$

These are local coefficients near zero hopping. The truncated sum has no certified remainder at the stated r.

## Independent finite-momentum and electric check

Take the occupied eigenvectors at k and the empty ones at $k+q\hat y$. For a transverse x link, let $J=\partial_{k_x}H$, $D=\sum_{k,n\,\mathrm{occ}}\langle n|\partial_{k_x}^2H|n\rangle/N_s$ and $\Delta=E_m(k+q\hat y)-E_n(k)$ with $N_s$ the site count. A global sign on J is immaterial here. The static response for the specified nearest links is $D-P(q)$ with

$$
P(q)=\frac2{N_s}\sum_{k,n\,\mathrm{occ},m\,\mathrm{empty}}\frac{|\langle n,k|J|m,k+q\hat y\rangle|^2}{\Delta}.
$$

The two transfer directions agree by symmetry. The code checks $|D-P(0)|<10^{-10}$ for finite grids. In the bulk a constant vector potential merely shifts the integration variable. We remove the small finite twist term and extrapolate $[P(0)-P(q)]/[4\sin^2(q/2)]$ quadratically in $4\sin^2(q/2)$ from the three smallest nonzero axial momenta. The independent square calculation uses the exact four-site subgraph with the same on-site terms and measures $[E(\pi)-E(0)]/2$, which also includes higher odd harmonics. Model B keeps the full on-site Wilson coefficient of three on this subgraph.

| Model | r | Square / leading | Bulk through eight / leading | Bulk extrapolation / leading | Electric / leading |
|---|---:|---:|---:|---:|---:|
| A | .010 | 1.002 | 1.01852 | 1.01853 | 1.00215 |
| A | .025 | 1.01333 | 1.11824 | 1.11832 | 1.01380 |
| A | .050 | 1.05385 | 1.50810 | 1.51392 | 1.06132 |
| B | .010 | 1.00271 | 1.00269 | 1.00270 | .99477 |
| B | .025 | 1.01561 | 1.01480 | 1.01495 | .96834 |
| B | .050 | 1.04576 | 1.03003 | 1.03848 | .88624 |

The 12³ and 18³ extrapolations agree within $3\times10^{-7}$ in these normalized units. This is a convergence check. The full q dependence matters near the zone edge. Treating an isolated square as the entire vacuum misses a large correction in A.

At Euclidean frequency ω the denominator factor $1/\Delta$ in P becomes $\Delta/(\Delta^2+\omega^2)$. At zero momentum the induced addition to the electric inverse cost $1/u$ is therefore the same positive sum with denominator $\Delta^3$. At leading order $\Delta=2$ for the active interband transitions. In A only the kinetic matrix connects opposite β levels with spin sum 2 and mean squared cosine 1/2. In B sine and cosine terms add, and $\operatorname{tr} S^2=3$. Restoring M, the leading additions are $r^2/(4M)$ and $3r^2/(2M)$ respectively. K in the table takes an overall M. The fractional electric corrections are small if $u/M=O(r^4)$. These calculations omit quantized-link fluctuations, interactions in the sea and any feedback from a finite density of real charges.

## A rival invisible in a uniform gauge field

In every hop replace the link by a weighted sum of the direct transporter with weight $1-4\lambda$ and the four three-edge paths around neighboring squares with weight λ each. This is gauge covariant and gives the same Hamiltonian for any spatially flat background, even a time-dependent uniform one. It spends a new path choice. At uniform weak xy flux, x and y hoppings each acquire the real factor $1-2\lambda(1-\cos\Phi)$. Their sea expectation per direction is $-D$ per site. Consequently $K$ increases by $4\lambda D$ at quadratic order in the field. With the exploratory choice $\lambda=r^2/16$ and $D\sim r^2$ in A, $6r^2$ in B, the leading coefficients become $3/8$ and $13/4$. At .05 the computed ratios to the original leading terms are 3.539 and 1.846. This changes the magnetic response while matching the uniform electric response, the entire zero-field spectrum and uniform current. An independently measured nonzero-momentum transverse susceptibility or flux-dependent vacuum energy distinguishes the couplings. Local charge conservation alone does not select the direct path.

Run **OPENBLAS_NUM_THREADS=1 python3 -B flux.py** with NumPy. The deterministic mode, ring and walk sums should regenerate [flux.log](flux.log).
