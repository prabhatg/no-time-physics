# One bond, two ports and a field that can take recoil

## Generating rule

Place a two-level excitation on the vertices of a regular cubic exchange graph. The two labels are ports of a local bond. Let $X,Y,Z$ be Pauli matrices in the port basis, $L$ the positive nearest-neighbor graph Laplacian and $P_i$ the projector onto vertex $i$. A local canonical pair obeys $[q_i,p_j]=i\epsilon\delta_{ij}$. Its coordinate changes the exchange strength and its conjugate momentum changes the exchange phase. Use the **same** field for the static response and the decay. The dimensionless Hamiltonian is

$$
H=JL\otimes I+\frac{1}{2\epsilon}\left(\sum_i p_i^2+\sum_{\langle ij\rangle}(q_i-q_j)^2\right)+
\sum_i P_i\otimes h_i,\qquad
h_i=g e^{q_i/2}(I-X\cos p_i+Y\sin p_i)e^{q_i/2}.
$$

Both signs in the two-port coupling are part of the hypothesis. Each internal term is positive as a quadratic form because the middle matrix is $I$ minus a Hermitian involution. Take the natural positive form in a finite regulated system. A time-independent closed Hamiltonian conserves its own total energy. Neither a continuum existence theorem nor the removal of a field regulator follows. For a pair of sources, add their hopping and local terms with the same field. No particle creation is assumed.

**Inputs.** A spatial dimension, uniform adjacency, a time-translation generator, the canonical algebra, unit excitation number, an orientation of each port pair, and the exponential and unit phase slope are supplied. Let $K$ be the energy unit and $a$ a link-length calibration. Time units are $\hbar/K$. The low-frequency field speed $c=aK/\hbar$ is matched to light only when making SI benchmarks. Use weak coupling about the field vacuum, a fixed boundary at infinity or omit the mean mode as a stated control. There is no independent stochastic clock process.

## Rest energy, inertial mass and internal time

At zero background the lower, symmetric state has $X=1$ and the upper, antisymmetric state has $X=-1$. Call them dark and bright for their scalar charges. With $D(k)=4\sum_i\sin^2(k_i/2)$ for dimensionless crystal momentum,

$$
E_d/K=JD,\quad E_b/K=JD+\Delta,\quad \Delta=2g,
\qquad m_I=\hbar^2/(2JKa^2).
$$

The co-moving state $|{\rm left}\rangle$ returns with probability $\cos^2(\Delta Kt/2\hbar)$ for a free bare bond. A phase reference or both ports are needed. A pure bright eigenstate has no oscillating observable by itself. One return period reads $2\pi\hbar/(\Delta K)$. The gap beats at the rest-frequency scale **only if** $4Jg=1$. Impose equal intra- and inter-site coefficients, $J=g$, and demand bright rest energy equal inertial energy. This selects $J=g=1/2$. The positive rival $J=1/4,g=1$ also matches the mass condition when equality of the two links is dropped. No elementary mass in kilograms follows. A single grain with the frozen coefficients gives a single bright mass.

The one-particle identity has three serious limits.

* Both bands have the same inertia and different rest energies. Their ratio of gravitational charge to inertia is respectively zero and one. In a static gradient two separately prepared branches would have $|\eta|=2$ if the comparison were realizable.
* With the same momentum distribution on both branches the hopping phase cancels exactly. The beat does not slow in motion. Even a continuum Lorentz-invariant bound clock must deal with recoil, but an ideal clock following one trajectory should tick more slowly by $1/\gamma$. With conventional optics, at $\beta=.338$ the missing factor is 6.25% relative to the dilated rate. The [stored lithium clock test](https://arxiv.org/abs/1409.7951) verifies the special-relativistic relation at 2.3 parts per billion. H13 contains no actual lithium spectrum or laser interaction.
* The matter group speed reaches $\sqrt3$ while the field speed is at most one. At $k=(\pi/2,\pi/2,0)$, $JD=2$ and $\sqrt D=2$. A bright excitation can radiate and end bright at rest, even in a four-cell periodic box at leading resonance. The diagonal vertex is nonzero. Energy in the field need not record a port flip.

## How attraction appears

To first order in small field operators,

$$
h_i=g(I-X)+gq_i(I-X)+gp_iY+\cdots .
$$

At fixed bright occupancy $n_i$ the coordinate source is $\Delta n_i$. Minimizing the quadratic field energy gives $q=-\epsilon\Delta L^{-1}n$. Removing the self terms leaves the two-body energy

$$
V_{12}/K=-\epsilon\Delta^2(L^{-1})_{12}
\sim-\frac{C}{R},\qquad C=\epsilon\Delta^2/(4\pi),
$$

where $R$ is separation in link units. The bright gap responds as $\Delta e^q$ for a constant classical background, giving a clock redshift $\delta\nu/\nu=q$ at first order. The same energy derivative attracts two sources. Restoring units at the lock gives $\epsilon=4\pi Gm_I^2/(\hbar c)$. This calibrates the coupling. A model with free $\epsilon$ does not derive Newton's constant.

This is a scalar force. Free field characteristics do not bend in the sourced static background of the linearized wave equation. If that is the entire light sector it misses gravitational lensing and Shapiro delay. It does not generate the two transverse tensor polarizations, gravitational self-energy coupling or the metric constraints of [0442](../LAW-0442/README.md). The static limit is for held, slowly changing bright sources. An excited source that decays cannot be treated as stationary forever.

## Can the system hold itself up?

The homogeneous coordinate is a physical problem. On a finite unpinned graph with $N$ field sites and total field momentum $P_0=\sum p_i$, uniform translation of all $q$ multiplies the whole bond term by the same exponential. The exact Heisenberg equation and Cauchy bound give

$$
\dot P_0=-\epsilon H_{\rm bond},\quad
|\langle P_0\rangle|\le\sqrt{2N\epsilon\langle H\rangle},\qquad
\frac1T\int_0^T\langle H_{\rm bond}\rangle\,dt
\le\frac{2}{T}\sqrt{2N\langle H\rangle/\epsilon}.
$$

Here $T$ is in Hamiltonian time units. The derivation assumes finite expectations and the common operator domain for the commutator. **An unpinned finite universe of these positive bonds cannot sustain nonzero mean bond energy indefinitely.** Stabilizing the mean requires an extra term, an imposed boundary, or a thermodynamic limit before long times. Those choices matter. An infinite graph with outward flux evades this finite-volume bound. Fixing the mean discards a degree of freedom.

Adding $\mu^2\sum q_i^2/(2\epsilon)$ gives a second check. At equilibrium $\mu^2 N\langle\bar q\rangle=-\epsilon\langle H_{\rm bond}\rangle$. The static kernel becomes $(L+\mu^2)^{-1}$, approximately Yukawa at long distance and small $\mu$. Emission obeys $1=\omega+(\omega^2-\mu^2)/2$, $\omega\ge\mu$. Blocking rest decay by the gap needs $\mu\ge1$ at threshold, destroying the long range. A weak pinning mass cannot solve both problems. See [emission and rulers](waves.md) and [atomic tests](data.md).
