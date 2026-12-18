# What the connection buys, and what it costs

## Spectrum and exchange

**Analytical with [exact symbolic checks](spectrum.py).** In a local flat patch put $X^i=x^i,\ \Phi=0$. Affine winding is supplied on a periodic cell. Work to leading order in weak gravity, as the homogeneous stress precludes global Minkowski space at finite G. In the free charged test set the gauge background to zero. For momentum k let $t_i=k_i^2,\ s=\sum t_i,\ P=\sum t_i^2,\ Q=\sum t_i^3$. The squared frequencies are eigenvalues of $sI+M_b^2+\sum A_i^TA_i-2i\sum k_i A_i$. Eliminating the satellites of the component with central amplitude at rest gives

$$y=E^2-s-4=\sum_i\left[\frac{t_i}{y+2}+\frac{t_i(y-3)}{(y-2)(y-3)-t_i}\right]
=-P/12+sP/24-Q/72+O(s^4).$$

The first equality defines y, the sum is its implicit equation and the last expansion is on the root through zero. The numerator after combination is $t_i[2y(y-3)-t_i]$. The order-s terms cancel. Nearest neighbors give $-P/12+Q/360$, hence a strictly **larger** sixth-order term in the connection model along every nonzero ray ($sP\ge Q$). Axial coefficients are 1/36 against 1/360. Cubic symmetry permits a different slope. Increasing only the upper coupling by 10% changes it to 179/200. Loop stability is unknown.

The central squared overlap Z is the reciprocal derivative of y minus the sum with respect to y. It is $1-s/2+O(s^2)$, with $s/4+O(s^2)$ in each of the lower and upper groups by first-order eigenvector mixing. These are squared projections, before any $1/(2E)$ normalization. A central linear readout misses transverse states. For a unit eigenvector v,
$$J_i=E\partial_{k_i}E=k_i-i v^\dagger A_i v,\qquad
|J|^2\le\sum_i\|(ik_i+A_i)v\|^2\le E^2-3/2.$$
This uses Cauchy–Schwarz and the exact bare row bound. At degeneracy take directional eigenvectors. Quantizing the free waves gives precisely $i v^\dagger A_i v$ in the integrated shift charge per quantum from $\pi_\Phi\cdot A_i\Phi$. In a dilute state with homogeneous rod velocity U the total shift charge is $VF^2U+\sum(k-J)$ at leading order. Total physical momentum is $\sum k-Q_X=\sum J-VF^2U$ with the sign convention of [LAW-0289](../LAW-0289/rods.md). This permits the current change at fixed crystal momentum. The shift charge is conserved. Uniform mechanical energy starting at rest costs $|\Delta J|^2/(2VF^2)$ to leading order in inverse volume with fixed few-particle data. Including this energy can detune the nominal swap.

**Arb.** For $u=2\pi/L$ the incoming pair is $(2u,u),(0,u)$ and outgoing is its axis interchange. The x change δ is the incoming y total minus the incoming x total, with y change −δ. [Intervals](boxes.log) use 160 sign bisections in [−1,0], no poles there and derivative of the residual at least one. With $D_i=(y-2)(y-3)-t_i$, use $J_i=k_i[1+Z(1/(y+2)+(y-2)(y-3)^2/D_i^2)]$.

| L | δ | δ/u³ | nearest δ | axial energy deficit |
|---:|---:|---:|---:|---:|
|8|0.15304924|0.315909|0.41421356|0.006065865|
|12|0.08237129|0.573826|0.13397460|0.001385524|
|16|0.04380307|0.723311|0.05826008|0.000462141|
|24|0.01546221|0.861719|0.01763809|0.000094861|
|32|0.00695363|0.918590|0.00749721|0.000030425|
|48|0.00215893|0.962548|0.00223334|0.000006069|
|64|0.00092605|0.978668|0.00094396|0.000001927|

Entries rounded. Absolute interval errors before rounding are below $10^{-10}$. The log includes the direct real-field contact matrix element divided by λ, $Z_aZ_b/(4VE_aE_b)$ for distinct normalized external momenta. Rod exchange and self-energy are omitted in that column. These are finite-mode matrix elements, with no assertion of an asymptotic stable S-matrix for the middle mode.

## A decay hidden from the central readout

**Analytical leading tree calculation.** Take infinite volume, negligible e and G, canonical $\chi_i=F(X_i-x_i)$. At order $1/F$ the vertex is
$$-\frac{\partial_\mu\chi_i}{F}
(\partial^\mu\Phi+\delta^\mu_j A_j\Phi)\cdot A_i\Phi.$$
For a final particle of momentum $q n$ and a rod wave of momentum $-q n$, two orthogonal C polarizations transverse to n have $E'^2=2+q^2$ exactly. They have zero central projection. The term with two matrices has zero C-to-central entry. The derivative contractions give the squared mass difference times $|A_{0C}|/F$. At parent rest mass m=2, $q=1/2,\ E'=3/2$, each polarization gives amplitude magnitude $1/F$ into its corresponding rod polarization. Neither particle has a uniform shift-charge difference and a nonzero momentum rod wave integrates to zero at linear order. The final particle carries the parent's electric charge in the doubled version. Summing the two channels gives

$$\Gamma_T=\frac{2q}{8\pi m^2F^2}=\frac{1}{32\pi F^2}.$$

This is the simplest falsifier of stability. Freezing the references removes this channel and the mechanical recoil. It changes the theory. Finite volumes discretize q and need not have exact resonance. No exponential survival law for a small closed box follows.

**Additional bright channel, analytical and Arb.** Also test modes with nonzero central amplitude. On shell $E'=2-q,\ y=-4q$. Write $u_i=n_i^2,\ D_i=(2+4q)(3+4q)-q^2u_i,\ b_i=(3+4q)/D_i,\ c=1/(4q-2),\ d_i=q^2u_i/D_i$, and use angle brackets for $\sum u_i(\cdot)$. Up to a central factor the daughter has $(B_i,C_i,D\text{-component}_i)=(-iq n_i b_i,-iq n_i c,-d_i)$. The root satisfies $q(c+\langle b\rangle)=4$. Below 1/2, $b_i\le1/2$ and $c\le-1/2$. Above it $qb_i\le4/15$, excluding $q\ge0.536$. In the remaining interval $(qc)'<-96$ and $(qb_i)'<1$ by direct differentiation. At q=1/2 only the transverse pair solves the equations. Uniform endpoint signs put the unique bright root in [0.5345,0.5346].

$$Z^{-1}=1+q^2(c^2+\langle b^2+d/D\rangle),\quad
F^2\sum|\mathcal M|^2=q^2 Z\langle[2q(b+c)-1-d/2]^2\rangle.$$

The last two terms inside the square arise from the second part of the vertex. For $\lambda=E'^2-q^2$ at the root, eigenvalue differentiation gives $\lambda'=-2Z(4+q\langle bd\rangle)$. Canonical two-particle phase space gives the angular average of $q\sum|\mathcal M|^2/[16\pi(2+\lambda'/2)]$. Each weighted average lies within its component range for $u_i\in[0,1]$. [Arb](boxes.py) encloses the leading sum

$$0.01520<F^2(\Gamma_T+\Gamma_{\rm bright})<0.01532.$$

This interval covers directional variation and arithmetic in these channels only. No estimate of higher orders, radiative corrections to the dispersion, additional interactions or UV matching is included. A diagnostic is the axial energy deficit relative to $\sqrt{4+u^2}$ divided by this **rest** width. At F=1 it is about 0.40 at L=8 and 0.000126 at 64. It scales like $F^2 u^4$ at small u. These are resolution benchmarks using the continuum width, without a claim about a moving lifetime, a hard spectroscopic limit or perturbative accuracy at F=1.

## Can one tune away the decay?

Let upper, lower and spectator squared gaps be a,b,d>0 with b below $m^2$, and the three entries of $2A$ be g,r,h. At unit slope require $g^2/a=r^2/b$. The quartic coefficient is then $-g^2h^2/(a^2d)$. Nonzero curvature requires nonzero r in this family. With $q=b/(2m)$ one obtains

$$\Gamma_T F^2=\frac{r^2 b^3}{32\pi m^3}=\frac{b^5}{32\pi m^3}\lim_{s\to0} W_C(s)/s,$$

where $W_C$ is the lower group's central squared projection. This connects a measured leakage to an independent partial width, conditional on this vertex. At a=b=2,d=3 and fixed quartic take $x=g^2=r^2,\ h^2=1/x$. The B bare diagonal requires $x+1/x<24$, so $x>1/24$. The exact BC determinant requires $32x^2-193x+8<0$. At its smaller root $x_*=16/(193+\sqrt{193^2-1024})$ the other block is still positive by $28x>1$ and $168x^2-451x+16<0$ ([symbolic blocks](spectrum.log), [Z3](gates.log)). Thus $F^2\Gamma_T>0.00041519$ with infimum about 0.000415192.

In the canonical homogeneous unit-strain background the isolated rod contribution to $-\dot H$ is $4\pi GF^2$. So $\Gamma_T(-\dot H)_X=Gx/8>G/192$ in benchmark units. This compares two local coefficients and presumes the same strain and normalization, negligible backreaction on the decay, and no entrainment. Reducing b to one with $r^2=1/2$ preserves positivity, slope and quartic while reducing the benchmark transverse width by 16. The fixed-gap bound cannot be promoted to a universal cosmological law.
