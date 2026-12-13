# What the calibration leaves free

At N=1, start with the [weak coefficients](derivation.md). Let $X=2t$ and add a radial term h to the normalized full-superspace potential. With $D=t\partial_t$, write $K=D^2(D+1)h$. The induced shifts are

$$\delta A=K+DK,\qquad \delta B=-K',\qquad \delta C=(DK-K)/t^2.$$

Each contribution obeys $\delta A+2t\delta B+t^2\delta C=0$. The inputs are a canonical neutral hyper and vector with the same scale weight. In the on-shell free patch $\det Q/(W\bar W)$ has zero weight and charge. The real dimensionless primary action principle in [Kuzenko, Raptakis and Tartaglino-Mazzucchelli, §§2 and 7](https://arxiv.org/pdf/2211.11162) motivates such local deformations. We assume the corresponding leading on-shell multiplets. This construction does not prove a global off-shell completion or that a given correction arises in the microscopic theory.

## Two smooth attacks on protection

1. Add $h=X(2X+9)/(X+3)^2$. In the probe slice this is $2Z(4Z+9V)/(2Z+3V)^2$. It is smooth away from the simultaneous origin, including either axis. The real Coulomb Weyl reflection, free translation and quaternion rotations are preserved. Replacing V by $|W_0|^2+|W_1|^2$ gives a permutation-invariant extension at rank two. Additional non-Abelian constraints at other loci remain open. Its effect is
$$\delta A=\frac{1944t(4t^2-12t+3)}{(2t+3)^6},\quad
\delta B=\frac{-972(2t-3)(6t-1)}{(2t+3)^6},\quad
\delta C=\frac{15552(t-1)}{(2t+3)^6}.$$
The origin changes from $(14,16,32)$ to $(14,12,32/3)$. Both photon endpoints, the leading tails, total mixed integral and radial anomaly agree. The sign flips from −2 to +2. The derivative at the origin changes from −32 to −24. A finite-displacement photon observation can discriminate.

2. Even preserving the pure hyper calibration fails to protect the split. Let $u=X/(1+X)$ and take $h=(3u+3u^2-2u^3+6u^4-4u^5)/4$. This exploratory attack uses only the pre-existing complex pole location with a higher order. It gives $(14,13,32)$ at the origin and preserves the same leading tails. The sign is +1.

For both deformations [exact root counting](identity.log) gives positive A, B, C and $AC-B^2$ everywhere on the real nonnegative axis. Positive definiteness of this array is an extra stress test. It is insufficient to establish all-channel unitarity or UV causality. Interpolation by a coefficient between zero and one preserves this positivity. For instance a multiplier $g^2/(1+g^2)$ on the first deformation leaves the weak one-loop result intact and shifts the next mixed coefficient at the origin by −4 in this expansion convention. It merely demonstrates freedom in the stated class. To evade any finite perturbative check a multiplier exponentially small at the weak cusp is also possible. Neither shape is a calculation of the gauge coupling dependence. A global duality test could reject both.

## Finite precision

For finitely many positive settings $t_i$, the function $t\prod_i(1-t/t_i)^5/(1+t)^m$ at sufficiently large m vanishes with four derivatives at each setting. It changes $B(0)$ while leaving all calibrated A values unchanged. The code checks two nodes. The simple construction makes no positivity promise.

An initially stronger attack, $h=2t/(1+kt)^5$, lowers $B(0)$ by 4. It gives $C(0)=32-120k$ and fails the positive C test for $k\ge2$. This is why a one-sided finite certificate can work near the weak profile.

There is still no uniform inversion on the larger positive contact class. Define an atom with entries $(1,s,s^2)/(1+st)^2$. Add the vector contribution $(6,0,0)$ to either of the following positive combinations.

* Eight units of the $s=3/2$ atom.
* $8-\epsilon$ units of that atom plus $\epsilon$ units of the $s=3/2+4/\epsilon$ atom, $0<\epsilon<8$.

The photon profiles differ everywhere by at most $\epsilon$ in absolute value. The origin mixed responses are 12 and 16. Both give positive monotone channels and the same radial invariant. In the second case $C(0)=30+16/\epsilon$ diverges as the profiles approach each other. These are admissible profile models for the transfer equations. They are not two determinants with the same microscopic masses. This example cannot invalidate a local sign certificate whose actual photon records exclude one of the profiles.

## Gravity and physical interpretation

The projector relates rigid on-shell amplitudes. The [previous curved calculation](../LAW-0139/gravity.md) supplies a separate leading AdS limit with no normalizable constant four-dimensional graviton. A universal heavy tensor adds $(2k,k)$ to the photon and hyper coefficients. Such an unremoved shift changes the profile test including its origin slope. In the physical DD minus ND comparison both scalar stresses shift by k, so that common term cancels. One must subtract universal exchange or independently calibrate the DD leg before using A as its proxy. A scalar-specific Ricci shift, a light modulus, a nonlocal absorptive part or noncanonical residues may invalidate the inference. No new Einstein or compactification matching is assumed. The five-dimensional bulk, four-dimensional metric source and rigid S-matrix remain distinct.
