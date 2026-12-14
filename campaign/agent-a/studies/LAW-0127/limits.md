# A small local perturbation exposes a hidden timing assumption

The frozen defect adds $J/2$ to the energy of a charged dump at $S_0$. The following order-of-limits analysis is exploratory. Set the shift to $\delta J$ and work in the nominal 280-vertex active graph. Let H be the scalar Hamiltonian and $P_0=|S_0\rangle\langle S_0|$.

In the [transported basis](theory.md), the only new term is $\delta P_0\otimes T^\dagger |1\rangle\langle1| T$ with identities on the other registers. Split the payload in this fixed eigenbasis. The two scalar operators are $H_0=H$ and $H_\delta=H+\delta P_0$, with input amplitudes $\sqrt{1-q},\sqrt q$. Write their evolving R tails as $r_0,r_\delta$ and squared norms as $G_0,G_\delta$. For the real symmetric pointer the conditional R dump reading is

$$\frac{q(1-q)\left(G_0+G_\delta-2v\operatorname{Re}\langle r_0,r_\delta\rangle\right)}
{(1-q)G_0+qG_\delta}.$$

For a mixed ensemble average numerator and denominator separately. On S the analogous expression is $qF_\delta/[(1-q)F_0+qF_\delta]$. The frozen defect thus changes both the transfer and the charge estimate. [Full matrices](defect.csv) and [reduced calculation](splitting.csv) agree.

## The first proof attempt failed

It would suffice for $S_0$ to generate all 280 dimensions by powers of H. The full Krylov determinant vanished. There are exactly two dark directions. Deleting $S_0$ gives an isolated stem and the symmetric and antisymmetric return chains with energies $-2\cos(l\pi/125)\mp1/2$. For the negative common energy $-\sqrt5/2$ use modes $l=50$ on the symmetric leg and 25 on the antisymmetric leg. For the positive energy use 100 and 75 respectively. Each pair has nonzero first samples. Combine the modes to cancel their S entrance sample. With zero stem and junction amplitude these are eigenvectors for every δ. Both are orthogonal to the launch.

For the other direction of the proof, form B with rows $\langle S_0|(-2H)^j$, $j=0,\ldots,277$. [Integer elimination](split.py) gives

$$\det(BB^\mathsf T)\bmod 1000003=663045.$$

The integer determinant is nonzero, proving at least 278 independent directions. The two explicit dark states give the matching upper bound. Reducing after each multiplication and pivot keeps the signed integer intermediates within range. This certificate concerns the nominal size. The dark space carries no launch weight.

## Disjoint spectra on the reachable sector

On the orthogonal complement of the dark states, the junction is cyclic by construction. Eigenvalues are simple there and each normalized eigenvector has a nonzero junction component. A repeated eigenvalue would allow a vector orthogonal to that component. The same cyclic subspace works for a rank-one shift by induction on powers. If f is the characteristic polynomial on this sector and h its junction cofactor, the shifted characteristic polynomial is $f-\delta h$. At a root λ of f, $h(\lambda)=f'(\lambda)|\langle S_0|\lambda\rangle|^2\ne0$. Thus every nonzero shift separates the two reachable spectra. Their infinite uniform cross average vanishes exactly. Common dark roots cannot contribute.

Scalar dephased tail weights vary continuously at zero within the reachable sector by simplicity. At q=1/4 or 3/4 and k=.8 this gives two distinct results for the ratio of ensemble weights

$$\lim_{\delta\to0,\ \delta\ne0}\frac{\overline{P(R,D1)}}{\overline{P(R)}}=2q(1-q)=0.375,\qquad
\left.\frac{\overline{P(R,D1)}}{\overline{P(R)}}\right|_{\delta=0}=2q(1-q)(1-v)=0.15.$$

R here denotes a completed return. The probabilities at each fixed finite parameter are continuous by the matrix exponential. In fact $\|e^{-iH_\delta\tau}-e^{-iH_0\tau}\|\le|\delta\tau|$ by integrating the product derivative. The two orders of limits disagree. At $\delta=10^{-7}$ the computed smallest active splitting is around $1.8\times10^{-13}$, below the numerical grouping threshold. We use the exact separation argument for the infinite average, never a numerical resolution of that gap. The finite values at 48 and 96 remain near .15.

This is a caution about inferring autonomous evidence from infinite averaging. It supplies no physical deadline to resolve a splitting. The apparatus never performs a pinching operation.
