# One hopping rule, two different path lengths

[Decision before scoring](gate.md) · [Bands and tags](phase.py) · [Output](phase.log) · [All orders in the static stiffness](bulk.py) · [Bounds](bulk.log) · [Radiation audit](stiff.md)

## What could be different from known emergent photons?

[Quantum spin ice](https://arxiv.org/abs/cond-mat/0305401) already has mobile charges and low-energy transverse waves. [Chadha and Nielsen](https://doi.org/10.1016/0550-3213%2883%2990081-0) and [Anber and Donoghue](https://arxiv.org/abs/1102.0789) study convergence of unequal velocities under scale evolution. [Recent ion experiments](https://arxiv.org/abs/2602.13796) and [superconducting circuits](https://arxiv.org/abs/2303.02170) study interference and localization. Here the target is a specific algebraic cancellation of every short open path that survives a *quantum* link on that very path, while a closed path still changes the vacuum. Fixing the order of two effects is weaker than deriving the equality of their coefficients. A periodic crystal realizes exactly the same algebra. I claim no priority for the constituent mechanisms.

Work on a periodic cubic graph, L divisible by eight and larger than eight. Give each oriented edge a compact U(1) transporter $U=e^{iA}$ with integer conjugate n. Gauss law equates divergence to the local U(1) generator, with orientation chosen for positive transport. There are N=512 complex oscillators per site. In units with pitch and $\hbar$ one, take

$$
H=\pi^\dagger\pi+M^2\phi^\dagger D(U)\phi+\frac u2\sum n_e^2,\qquad
D=1-d|b\rangle\langle b|-r\sum_{j=1}^3(T_j(U)\otimes P_j+\mathrm{h.c.}).
$$

Here $b_a=1/\sqrt N$, $P_j(a)=\exp(2\pi i a_j/8)$, $a\in\mathbb Z_8^3$, $T_j$ shifts one site forward with parallel transport, $d=1-t^2$, and $t=1/2$. The two real components per complex field have frequencies given by $M\sqrt D$. The distinguished on-site oscillator (bright) has frequency tM. The remaining orthogonal oscillators (dark in this basis) have frequency M and **all carry charge**. No magnetic term is inserted. The graph, on-site spectrum, rotor algebra, constraint and conventional Hamiltonian time are substantial inputs. Only the off-site interaction is shared. The model has no electron spin or Pauli principle.

## Exact transport filter

For a fixed spatial word of net displacement v, sandwich the internal rotations between b states. The result is

$$
\prod_j \frac18\sum_{q=0}^7 e^{2\pi i qv_j/8}
=\mathbf 1_{v\in 8\mathbb Z^3}.
$$

The field operator for that word is common to all channels, so it factors out even if field operators at different steps do not commute. On-site bright insertions split the word into separately filtered segments. In the Fourier basis c of the internal indices, $P_j$ simply shifts c by one. The invariant tag $c-x\bmod 8$ labels 512 disjoint hopping graphs. The bright orbital has c=0. The full coupled Hamiltonian preserves an independent net charge for each tag. Gauge fluctuations can exchange energy and momentum between them. They cannot change a single uncompensated tag into another. They **can** create a neutral pair within any tag, as can be seen directly by expanding the scalar bilinear into oscillator creation and annihilation operators.

Thus one can reach arbitrarily distant bright sites along a sublattice. At order eight there is just one path to $8e_j$. In the static small-r expansion each of seven intermediate sites has dimensionless squared-frequency cost d. The projected squared frequency has matrix element $-M^2r^8/d^7$ times the product of eight links. Taking the positive square root gives an energy hopping magnitude $h=M r^8/(2t d^7)$ at leading order. Equivalently, this is positive tunneling in a superlattice. No fundamental sign structure distinguishes the two descriptions. Indefinite repetition gives a dispersive band. This result does not prove deconfinement of the full compact gauge theory. Removing all nonzero return displacements, for example with a nonperiodic infinite shift register with one distinguished origin, makes the projected endpoint immobile.

Replace the uniform probability $|b_a|^2$ by $(1+2\epsilon\cos(2\pi a_1/8))/N$. The first harmonic becomes ε. The new hop is of order $M r\epsilon/(2t)$. For its bare curvature contribution to stay below the intended one requires $|\epsilon|<64(r/d)^7$, about $2.93\,10^{-9}$ at .025. The amplitude criterion is 64 times tighter. This is a leading perturbation diagnostic, with other orders to be included near cancellation. Environmental channel records cause a different leakage [calculated here](cage.md). Perfect cancellation of two spatially distinct routes encounters electric-flux uncertainty. Sharing a single transporter avoids that particular obstruction.

## A minimum cost for exact delay

Suppose the internal steps are unitaries, with backward steps their inverses, and *every* word of length at most seven ending at nonzero displacement has zero projected amplitude. Apply paths to b reaching every integer site within Manhattan radius three of the origin or its nearest neighbor. For sites only in the second ball, apply a word of length at most three for the relative displacement and then the same forward step. Distinct resulting vectors are orthogonal. The inner product follows one word then reverses the other. Its length is at most seven, because if both were length four their common step can be canceled **by choosing the shared step last** in the applied words. This last-step convention is required for noncommuting rotations. The union contains 88 points. Thus the internal dimension is at least 88 even for noncommuting steps. This argument concerns internal words with arbitrary spatial routing factored out. It implies no general lower bound on *light species* without further structure.

For an additive tag initially zero, suppose each axial period is eight, the kernel respects signed cubic permutations, and no nonzero return has length below eight. Reduce modulo eight. If v returns, subtracting its reflection puts $2v_i e_i$ in the kernel. Hence each component is 0 or 4. Divide by four. The binary subgroup H cannot include weight one. It must take the entire weight-two orbit or none, and combining any weight-two element with 111 produces weight one. This exhausts the possibilities. The reachable tag index is $512/|H|$. With one bright oscillator per site and all translated tags retained, translations give that many equivalent low bands in a reduced zone. They are exactly degenerate in the free model. This counting does not follow for generic nonadditive labels.

| Additional returns in binary units | Low branches | Shortest directions | Bare coefficient of $M^2r^8/d^7$ in $E_0 E''_x$ |
|---|---:|---:|---:|
| None | 512 | 6 | 64 |
| 111 | 256 | 6 | 64 |
| 110, 101, 011 | 128 | 18 | 4544 |

A face diagonal (4,4,0) has 70 shortest paths. Eight signed diagonals contain x, each contributing $70\cdot16/2$. Their fluctuating transporters can differ, so the last column refers to flat links. The table assumes exactly one copy of the reachable tag group. Extra copies need separate accounting. [Z3](checks.log) checks all 256 binary masks after the reflection reduction. [Lean](Work.lean) verifies the character cancellation, arithmetic reduction, orbit and index implications, and selected coefficient identities. The complete operator argument is analytic.

## Static spectrum and vacuum

At flat links the lowest eigenvalue λ of D solves the rank-one secular equation

$$
\frac dN\sum_a\frac1{1-2r\sum_j\cos(p_j+2\pi a_j/8)-\lambda}=1 .
$$

Below the first denominator pole the left side increases strictly. The real-space tag representation has nonpositive off-diagonal elements at zero flux. Taking absolute values in the quadratic form bounds the ground value at any phases below by its flat value, attained at zero Bloch momentum. Positive λ at .05 ensures stability there and at smaller r, since the ground eigenvalue decreases with r in this representation. For a direct bound, the zero-flux average at λ=0 obeys $d[1+6r^2/(1-6r)]<1$, using zero mean cosine and second moment 6. A stable quadratic vacuum with conserved charge still need not yield stable atoms.

For complex scalars the zero-point energy is $M\operatorname{Tr}\sqrt D$. Equivalently integrate $M\operatorname{Tr}\log(\omega^2+D)$ over $d\omega/(2\pi)$ up to a constant. Expand the logarithm in oriented closed walks. A plaquette has four cyclic roots per direction, canceling the fourth-order divisor. In the tag basis four sectors visit one bright corner and all others visit none. The energy contains $-K\sum_\square\cos(\operatorname{curl}A)$ with

$$
K=M C r^4+O(Mr^6),\quad C=2[(N-4)5/32+4 I(t)],\quad
I(t)=\int\frac{d\omega}{2\pi(\omega^2+t^2)(1+\omega^2)^3}
=\frac{3t^2+9t+8}{16t(1+t)^3}.
$$

Partial fractions or differentiating the two-propagator integral twice in the dark squared frequency gives the last equality. Quadrature and a twisted isolated square independently check $C=162.675926$. The much larger number of dark oscillators dominates the photon stiffness. A single extra occupied bright mode also changes local curl response, included in [the harmonic audit](stiff.md). Its seven-step virtual propagation cannot be replaced by a low-energy mobile dark particle.

### How large are longer loops?

Use the static energy curvature per site in a uniform weak xy flux, defined through infinite-volume contractible walks. Each length-n walk enters with squared signed projected area and factor $r^n/n$. With i positive x and j positive y steps and equally many negative ones, the mean squared area over permutations is $ij/3$. Write area as the sum of signed x-y pairs with x earlier. In its square, identical, x-shared, y-shared and disjoint pairs carry ordering probabilities 1/2, 1/3, 1/3 and 1/4. The balanced signs yield $4ij(1/2-1/3-1/3+1/4)$. Direct enumeration checks lengths four and six.

For any walk let $m_a$ count visits to the bright site in sector a. Their sum is n and each is at most n/2. At fixed frequency divide by the all-dark product. Each replacement factor is between 1 and 4. By convexity the sum of relative weights lies between N and $N-2+2\cdot2^n$. Integrate the all-dark product to obtain $\binom{2n-2}{n-1}/(2\cdot4^{n-1})$. Use exact length four, the two bounds through length 100, then majorize omitted terms by $\sum_{n\ge101} N n^3(12r)^n$ using $|A|\le n^2$. This also justifies termwise differentiation for these r. [Rational evaluation](bulk.py) uses a decreasing ratio upper bound on this tail. It addresses a static background, excluding photon self-interactions and frequency-dependent response.

| r | Rest gap / M | Bare curvature product / leading | Isolated square / leading | Bulk static stiffness / leading |
|---:|---:|---:|---:|---:|
| .010 | .499199 | 1.02338 | 1.00033 | 1.00310–1.00388 |
| .025 | .494958 | 1.15546 | 1.00204 | 1.01973–1.02489 |
| .050 | .479296 | 1.77735 | 1.00820 | 1.08369–1.11105 |

The curvature column uses $E_0 E''_x=M^2\lambda''_x/2$ from the secular equation at 60 decimal digits. The script checks periodicity by shifting p by π/4. A provisional numerical expectation that the largest relative curvature would stay below 1.6 failed at .05. The log retains the larger result. A one-plaquette approximation misses the bulk correction. Holding the measured coupling fixed, even the upper static value squared divided by the actual curvature ratio is below one at all three points. This sensitivity test does not give an all-orders quantum limit.

## Remove the copies as a constructive rival

Keep only one invariant tag sector. This gives a period-eight crystal with one low branch and a dilute lattice of preferred sites. Its flat bright band is identical. The induced square coefficient now alternates between .3125 and .981481 in units of $Mr^4$, with mean .317726. The mean is **not** generally the homogenized wave coefficient. Move a local flux probe across a unit cell. The one-sector crystal predicts a maximum to minimum curl contrast of 3.14074, against 1 in the uniform construction. It has explicitly chosen the spatial origin and cell. This rival pays for eliminating copies in local inhomogeneity, and gives an independent laboratory discriminator before any continuum extrapolation.
