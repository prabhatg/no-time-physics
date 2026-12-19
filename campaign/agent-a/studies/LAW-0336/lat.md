# Calibrating the entropy estimator on an ordinary cubic vacuum

[Protocol](lat-plan.md) · [Calculator](lat.py) · [Means and paired contrasts](lat.log) · [All 288 rows](lat.dat)

The proper-time area coefficient is not a regulator-independent calibration. The cubic vacuum shows that even after accounting for its own planar coefficient, compressing each ball to a few measured modes changes the fitted response. The lattice control does not license subtracting a universal numerical bias from the order.

## Matched features and remaining differences

Take a nearest-neighbor equal-time scalar vacuum on the infinite cubic lattice with spacing a=ℓ=1. Set $M=m^2a^2$ to 0 and 1/16 in turn. The dispersion is $\omega^2=M+4\sum_i\sin^2(k_i/2)$. Compute X and P as the position-space kernels of $1/(2\omega)$ and $\omega/2$ by midpoint Fourier quadrature. Antiperiodic momenta avoid the singular point of the massless integral. Restrict the two kernels to each ball. Both masses share the same canonical commutator.

Use the six identical areas $A/a^2=\sqrt{24\pi n}$ at n=16,28,48 and 80,128,224, and exactly the same slope of the two-copy entropy difference with a free intercept. The n label sets each radius and each rank, not the number of sites in a ball. The sampling units are eight independent translations of the lattice origin, paired across all configurations. All uncertainty estimates are nominal 95% Student half-widths with seven degrees of freedom. They describe offset dependence only. They do not include regulator or shape error.

Let U diagonalize $X^{1/2} P X^{1/2}$ with eigenvalues $\nu^2$ in descending order. Sum $(1+b)\ln(1+b)-b\ln b$ with $b=\nu-1/2$. For rank k the position and momentum columns $X^{-1/2}U_k$ and $X^{1/2}U_k$ are dual. Freeze both at zero mass or reselect them for each mass. The code verifies duality and re-derives the retained reference entropy by restriction. Rules A and B keep floor(√(n/2)) and ceil(n^(3/4)/16) pairs as on the order. All singular values of the equal-time canonical commutator are equal, so there is no unique analogue of the order's leading commutator modes. Here the most entangled canonical pairs are used. The estimator and pair *counts* match, the observation map and global state preparation differ. No host projection is imposed.

## Independent planar coefficient

For the plane normal to one lattice axis, Fourier transform only in the transverse directions. Each channel is a half chain with $D=M+4\sin^2(k_y/2)+4\sin^2(k_z/2)$. Use the [harmonic-chain entanglement spectrum](https://arxiv.org/abs/0906.1663) with

$$
k=2/(2+D+\sqrt{D(D+4)}),\qquad
\epsilon_j=(2j+1)\pi K(1-k^2)/K(k^2).
$$

K uses the elliptic parameter convention. In each channel set $b_j=(e^{\epsilon_j}-1)^{-1}$ and sum 32 levels. At D=.25,1,4 compare to a direct 96-site interval embedded in a 1,024-point Fourier integration and divide the interval entropy by two for the two ends. All three checks agree within 5×10⁻¹² nats. Average over transverse modes and multiply by two for the complex field.

At 512² midpoint bins, the two planar coefficients are .04852347 and .04509441. Their **difference is −.00342906**. Doubling the last resolution moves that difference by .00000132. The proper-time comparator at Λa=1 gives −.00267438. Even a plane and a complete set of modes give different answers under the two specified ultraviolet prescriptions.

## Finite balls

|Estimator|Primary change|Secondary change|
|---|---:|---:|
|All modes|−.003504 ± .000176|−.003636 ± .000098|
|A, adaptive|−.002886 ± .000104|−.002745 ± .000047|
|A, fixed|−.002884 ± .000104|−.002735 ± .000047|
|B, adaptive|−.001937 ± .000078|−.002513 ± .000027|
|B, fixed|−.001938 ± .000078|−.002505 ± .000027|

All primary changes are negative and all miss the proper-time comparison. Only the uncompressed primary interval contains the cubic planar difference. The secondary uncompressed interval misses even this value. The distinction between axis-normal planes and curved lattice boundaries remains relevant. From 64³ to 128³ the largest primary mean drift is .0000241 or less. At fixed primary ranks A and B the paired shift relative to all modes is +.000620 ± .000080 and +.001566 ± .000100. The rank choice dominates the difference between adapting and freezing the local canonical vectors.

Removing the local compression recovers agreement with the lattice-specific plane in the primary window, but not in both windows. Thus a rejection specific to the order requires a comparison with a convergent local algebra and a regulator matched independently of the target. A time slice, dispersion, unit length and scalar Hamiltonian are inputs to this test.

As a post-score diagnostic [convert the fitted massless entropy coefficient](lat_diag.py) to $a/\ell_P=2\sqrt{\eta a^2}$ **if** $\eta=1/(4G)$ and $\ell_P^2=G$. [Primary results](lat_diag.log) are .4761 [.4608,.4910] for all modes, .3267 [.3162,.3370] for A, and .2439 [.2362,.2514] for B. Even the ordinary lattice fails to select one length from the low-rank fits. These are not measured Planck scales.

## Replay

Run `python -B lat.py >lat.log` and `python -B lat_diag.py >lat_diag.log` in a fresh directory. Numerical libraries use one thread for the main calculation. The data columns are quadrature size, center index, n, site count, rule (0 all, 1 A, 2 B), retained pair count, reference entropy, adaptive massive entropy, fixed massive entropy. In the log, 7 and 8 denote the last two columns indexed from zero. Offset and mass are paired throughout.
