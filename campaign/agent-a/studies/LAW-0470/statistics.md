# Recovering a transfer distribution from remainders

## Claim and assumptions

Consider one scattering trial. There are finitely many independent incoming boson modes, labeled by integer charges $q_i$. Their occupations are geometric with fugacities $0<r_i=\exp(-b-Aq_i)<1$. For the droplet $b=\mu\nu/T$ and $A=(\mu w-\mu_{\rm bath})/T$. All modes in one block have the same rotating energy $\mu\nu$. A passive, number-conserving linear unitary S mixes them. Assume reciprocity in a basis where $S^T=S$ up to input and output phases. Perform ideal incoming and outgoing number measurements. Let $J=Q_{\rm out}-Q_{\rm in}$, including all modes. Repeated trials reset to the same state. The incoming number measurement does not change the diagonal thermal ensemble.

This model includes arbitrarily many bosons in one packet. A train with an unknown number of unresolved packets, an occupation-dependent scatterer, a lost port, a squeezed source or a reservoir carrying correlations need not obey the following rule.

## Why inversion simplifies the problem

Let $Z=\mathrm{diag}(z^{q_i})$ and $R=\mathrm{diag}(r_i)$. The boson Fock trace of the number-preserving lift of M is $\det(I-M)^{-1}$ for spectral radius below one. This follows by summing geometric occupations in a diagonal basis and continuation, or by the [trace identity](https://arxiv.org/abs/cond-mat/0209642). On the unit circle the measured characteristic function is

$$
G(z)=\frac{\det(I-R)}{\det(I-S^\dagger Z S Z^{-1} R)}.
$$

The numerator is the thermal normalization. The denominator cannot vanish on this circle because the matrix product has norm at most $\max r_i<1$. Expand the reciprocal by principal minors and Cauchy–Binet. With $Q_I=\sum_{i\in I}q_i$, $r_I=\prod_{i\in I}r_i$,

$$
D(z)=\frac1{G(z)}
=\frac{\sum_{|I|=|K|}(-1)^{|I|} r_I\,|\det S_{K,I}|^2\,z^{Q_K-Q_I}}
{\prod_i(1-r_i)}
=\sum_{k=-L}^L d_k z^k .
$$

Empty minors contribute one. Reversing I and K preserves the squared minor and replaces $r_I$ by $r_I\exp(-Ak)$. Consequently $d_{-k}=h^k d_k$, with $h=e^{-A}$. The full probabilities satisfy $P(-j)=h^jP(j)$ as well. A direct proof pairs number transitions with their reverses at fixed total occupation. A product of independent blocks at different b with the same A has the same coefficient symmetry with spans added.

For n sorted charges the largest absolute difference L of equally sized subsets is the sum of the largest $\lfloor n/2\rfloor$ charges minus the sum of the smallest $\lfloor n/2\rfloor$. Extending the subsets adds a nonnegative difference up to this midpoint. Larger sizes correspond to complementary subsets. Degeneracies or zero minors can reduce the actual degree.

## Three channels

When $q_i\in\{+1,0,-1\}$ with one of each, the two-row minors have the same squared magnitudes as their complementary entries by unitarity. Pairing the one- and two-row terms leaves a factor $1-r_{\rm unused}$. With $n_i=r_i/(1-r_i)$,

$$
D(z)=1+\sum_{k=1}^2 [a_k(1-z^k)+b_k(1-z^{-k})],\quad
a_k=\sum_{q_j-q_i=k}|S_{ji}|^2 n_i(1+n_j),\quad b_k=e^{-kA}a_k .
$$

This positive decomposition need not persist for more modes. A two-channel pair with charge gap one uses only the first term. With $p_j=P(J\bmod4=j)$ measure

$$
G(-1)=p_0-p_1+p_2-p_3,\qquad G(i)=p_0-p_2+i(p_1-p_3).
$$

Put $U=(D(-1)-1)/2$ and $V=(\mathrm{Re}\,D(i)-1-U)/2$. These are the sums $a_1+b_1$ and $a_2+b_2$. For $U>0$,

$$
\tanh(A/2)=-\frac{\mathrm{Im}\,D(i)}U,\qquad
a_k=\frac{a_k+b_k}{1+e^{-kA}} .
$$

All coefficients now follow. Invert G on the circle to recover every integer probability. For a mean M and variance W,

$$
M=U\tanh(A/2)+2V\tanh A,\qquad W=M^2+U+4V .
$$

With V zero, $W-M^2=M\coth(A/2)$ for nonzero bias. When U vanishes, the odd transfers are absent and a four-class detector cannot recover the missing asymmetry of the even sector. With very small U inversion is unstable. Negative inferred U or V, or a hyperbolic tangent outside its physical range, requires an uncertainty analysis or model rejection. A few finite observations can give such values even with correct physics.

## General finite-channel reconstruction

This extension was derived after the three-channel forecast. Take $m=L+2$ and $L\ge1$. The residue histogram gives all m samples of G at roots of unity. **Invert each sample before Fourier transforming.** The resulting coefficients $c_j$ equal the sums of $d_k$ with $k\equiv j\pmod m$. Positions 1 and $m-1$ are free of aliases, so $h=c_{m-1}/c_1$ whenever $d_1\ne0$. The constant is $d_0=c_0$. For $2\le j\le L$,

$$
c_j=d_j+h^{m-j}d_{m-j},\qquad
d_j=\frac{c_j-h^{m-j}c_{m-j}}{1-h^m}.
$$

The formula also handles the self-paired bin. It proves sufficiency when $0<h<1$. At zero bias both coefficients in a folded pair have the same weighting. Use $2L+1$ samples for ordinary interpolation instead. No universal lower bound on measurements is asserted.

[compression.py](compression.py) checks the determinant on 251 additional phases in each of eleven examples including repeated blocks and seeded symmetric unitaries through eight channels. All absolute errors in G and A were below $10^{-8}$. At 2.5, the original scatterer and a second symmetric unitary with A changed from 0.49410 to 0.70 share the three-bin probabilities $(0.932048,0.041297,0.026655)$. Their modulo-four class 2 probabilities are 0.00259 and 0.00876. This is an explicit failure of three classes to identify the general three-channel law. [Inversion tests](compression.log).

## Predictions and independent checks

At q=12,375 the B stationary solution has $A=\mu w/T=0.49409693$. [counts.py](counts.py) evaluates the determinant, reconstructs from remainders alone, and separately builds each fixed-number scattering matrix by applying one transformed creation operator at a time. This enumerates occupation transitions, without the minor expansion. The omitted thermal mass at total occupation above 45 or 36 is below $10^{-10}$ at the respective frequencies. Independent moment formulas use $L_Q=S^\dagger Q S-Q$ with Q the diagonal charge matrix,

$$
M=\sum_i (L_Q)_{ii}n_i,\qquad W=\sum_{ij}|(L_Q)_{ij}|^2 n_i(1+n_j).
$$

|Rotating frequency|Four residue probabilities|Inferred A|M|W|
|---:|---|---:|---:|---:|
|1.5|0.579271, 0.196634, 0.087121, 0.136975|0.494097|0.242742|1.061402|
|2.5|0.931945, 0.040609, 0.002594, 0.024852|0.494097|0.018416|0.076437|

At 1.5 the held-out $G(e^{i\pi/3})$ is $0.653306+0.091483i$. The two held-out phases at each frequency, affinity, mean and variance passed the $10^{-7}$ absolute tolerance. Independent Poisson arrivals with the same incident means and transition probabilities give instead 0.65524 for the first variance. Two unresolved copies of the first experiment give an impossible V of −0.532 if treated as one three-channel trial. In the unordered A interior odd changes vanish. The same inversion properly reports no affinity. [Detailed log](counts.log).

## A rival stronger than the four-bin calibration

At frequency 1.5 keep the thermal input and each total-number sector fixed. Keep the entire single-particle map. For sectors 2 through 16 replace the occupation probabilities by symmetric stochastic matrices. This enlarges the class to a hidden randomized operation depending on occupation. A doubly stochastic matrix is a mixture of permutations. Pairing a permutation and its inverse restores reciprocal implementation of a symmetric kernel. A reversible controller requires additional records and a reset mechanism. No such device is derived from the droplet.

[rival.py](rival.py) uses one nonnegative variable per unordered off-diagonal pair. Complete the diagonal by normalization. Impose equality of three independent residue probabilities and the first two raw moments, then minimize or maximize $P(|J|\ge4)$. Reversibility preserves the full exchange fluctuation relation. Outside the edited sectors the original distribution is unchanged. The finite-sector verification uses a cutoff 45 for the unedited tail check. [Results](rival.log) range from 0.008294 to 0.013522 around 0.011566. The constraints agree within $10^{-8}$. This is why remainders identify the passive model's prediction but cannot establish the microscopic law by themselves.
