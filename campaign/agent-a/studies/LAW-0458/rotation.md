# Which rotational transitions see a tide?

## Model and calibration

Start from the occupied [0457 wall](../LAW-0457/wall.md). Use a fixed radius R, a real scalar mass that changes sign, a constant conjugate pseudoscalar mass $tP$ with tag $t=\pm1$, conserved tag numbers and a thin profile. Set $\hbar=c=1$. With outward surface normal $\mathbf n$, angular momentum $\mathbf L$ and Pauli matrices, let

$$
RH=K-tx\boldsymbol\sigma\!\cdot\!\mathbf n,\quad
K=\boldsymbol\sigma\!\cdot\!\mathbf L+1,\qquad x=PR .
$$

The two terms anticommute. The states with $j=n-1/2$ have $K=\pm n$, so the energies are $\pm e_n/R$ with $e_n=\sqrt{n^2+x^2}$. The positive state in the basis with orbital angular momenta $n-1,n$ is $(c_n,t s_n)$, $c_n=\cos(\theta_n/2),\,s_n=\sin(\theta_n/2),\,\theta_n=\arctan(x/n)$. This convention uses the second spinor harmonic equal to $-\boldsymbol\sigma\cdot\mathbf n$ times the first. The equal-gap conjecture x=1 comes from 0457. The spinor, its quantization, the causal cone and the radius are inputs.

For a lapse perturbation $\epsilon C_{2q}$ use $V_q=\{H,C_{2q}\}/2$ with normalized spherical harmonics $C_{2q}=\sqrt{4\pi/5}\,Y_{2q}$. For q=0 this is the tidal part of an axisymmetric potential, $P_2(\cos\theta)$, evaluated on the wall. A real drive contains the corresponding conjugate components. A uniform lapse merely rescales the energies. An isolated mass dipole can be removed by choosing the center of energy as in 0457. A rank-two irreducible operator has no matrix element within the ground doublet since $2>1/2+1/2$. This forbids a first-order static quadrupole shift. Energy still gravitates through its monopole if a metric coupling is given.

## Two lines, with a measurable distinction

For spin up and q=0, multiplication of the upper $l=0$ harmonic by $P_2$ gives the $l=2$ harmonics with amplitudes $-\sqrt2/5$ at $j=3/2$ and $\sqrt3/5$ at $j=5/2$. Since multiplication commutes with $\boldsymbol\sigma\cdot\mathbf n$, interchange the two components for the other column. The amplitudes into the positive levels are therefore $-t\sqrt2(s_2c_1+c_2s_1)/5$ and $\sqrt3(c_3c_1+s_3s_1)/5$. More generally for initial $s=2m=\pm1$, final $m'=m+q$ and band sign b,

$$
|M_{2b}|^2=\frac{2-sq}{50}\left[1-\frac{2-x^2}{b e_1 e_2}\right],
\quad |M_{3b}|^2=\frac{3+sq}{50}\left[1+\frac{3+x^2}{b e_1 e_3}\right],
\quad R^2|V_{nb}|^2=\frac{(e_1+b e_n)^2}{4}|M_{nb}|^2 .
$$

This is a specific energy-weighted coupling. Similar angular selection rules alone do not imply it. An ordinary scalar potential proportional to the same angular shape measures $M$.

|Final state at x=1, q=0|Gap × R|Squared scalar overlap|Squared energy-weighted amplitude × R²|
|---|---:|---:|---:|
|Positive 3/2|0.821854|0.027351|0.091110|
|Positive 5/2|1.748064|0.113666|0.595161|
|Negative 3/2|−3.650282|0.052649|0.008890|
|Negative 5/2|−4.576491|0.006334|0.004839|

For equal integrated weak resonant envelopes the first positive line carries **0.153084 times** the second, against **0.240626** for the scalar potential. The higher level dominates. At x=0 the positive 3/2 line is dark. For spin up, $q=+2$ also extinguishes it at all x, while $q=-2$ multiplies the positive ratio by six. Plane waves along the quantization axis are transverse and have helicity ±2, not q=0. Reversing t flips an amplitude but leaves intensities equal. Hermiticity gives equality of each transition strength with its reverse under conjugate drive. Spin-averaged strengths require the respective degeneracies 2 and 2n. A filled sea blocks the negative final levels. They enter single-particle completeness, not the positive absorption forecast.

At q=0, the sum over both bands of both lines is $1/2+x^2/5$ for the squared energy drive in units $1/R^2$, and $1/5$ for the unweighted probe. Second-order perturbation of the **linear** single-particle Hamiltonian gives

$$
\frac{\delta E_1}{E_1}
=\epsilon^2\sum_{n,b}\frac{R^2|V_{nb}|^2}{e_1(e_1-b e_n)}
=-\frac{14+5x^2}{60}\epsilon^2 .
$$

This is the quadratic part only. [Finite diagonalization](bench.log) gives −0.316669 at amplitude 0.005 with both signs, approaching −19/60. A direct term $\xi\epsilon^2H$ changes the answer without changing either line. A higher-derivative linear drive proportional to $z(z-d_3)$, $z=(\omega R)^2$, $d_3=(e_3-e_1)^2$, also preserves the static and second-line calibrations and can erase the first line. It has an added response coefficient. No finite number of measurements rules out arbitrary frequency kernels.

[Angular quadrature](angular.py) checks both spins, both tags, five spherical components, both band signs, n through six and four mass choices on 10×20 and 16×32 grids. All 832 allowed magnetic overlaps on each grid and the forbidden projections satisfy the tests to $10^{-9}$, including reversal. [Per-channel results](angular.log). A separate time evolution in [bench.py](bench.py) uses Dirac spinors built from Legendre polynomials. Its unitary pulse exchanges energy with the driver. In a closed apparatus the drive loses the absorbed gap plus recoil and any dissipated energy. The drive carries the angular momentum change q in units of $\hbar$.

## Free objects and energy accounting

In the single-occupant membrane approximation the energy in mode n is
$M_n=4\pi\sigma R^2+\sqrt{n^2/R^2+P^2}$. At fixed P, pressure balance gives $8\pi\sigma R^3 e_n=n^2$. For the ground state at x=1 the wall supplies 20% of the total, $M_1R=5/\sqrt8$. Excitation contributes a calculable mass difference at rest if the state can be made. It does not create its own initial rest energy. Exchange of labels or phases at fixed populations supplies no additional mass. Holding the initial radius fixed gives gaps of 436.2 and 927.8 MeV at the proton scale. If instead the wall relaxes to minimize each energy while P and tension remain fixed, $r=R_n/R_1$ obeys $r^3\sqrt{n^2+r^2}=\sqrt2 n^2$. Gaps become 352.2 and 668.9 MeV. The difference must reside in wall motion or outgoing radiation. The rearranged states need their own transition overlaps.

A free initial target at rest absorbs one massless quantum at $\omega=(M_f^2-M_i^2)/(2M_i)$. Emission from rest uses denominator $2M_f$. Frozen-radius absorption gives $\omega R=1.012899,2.612355$, relaxed 0.788069,1.709315. These do not justify a long-wavelength expansion. The relativistic carrier also samples spatial and mixed metric components. A real gravitational calculation needs the total conserved stress including traction and wall motion. The ratio above is a supported spectroscopy prediction. There is no calculated free gravitational-wave cross section.

## Separate emergence tests

Two internal clocks can compare gap cycles, predicting $\Delta_2/\Delta_3=0.470151$ in the fixed shell. A stationary eigenstate or a tag flip has no beat. Preparation, continuous phase records, ordering, missed cycles and the energy reservoir are physical inputs. Independently, in the underlying radial model the settled tail has inverse length $\sqrt{m_\infty^2+P^2-E_n^2}$, after removing the radial factor. Compare relative attenuation with the angular ruler $R^2=3/(E_2^2-E_1^2)$ using separately calibrated work measurements. For two materials, hold out the ratio of their measured work per cycle as a test of common h. Quantum dynamics and the value of $\hbar c$ are supplied. Rescaling all lengths and durations by b, energies by $1/b$ and tension by $1/b^3$ leaves these dimensionless records invariant. Neither absolute time nor absolute distance is selected.
