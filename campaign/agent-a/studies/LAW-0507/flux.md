# Why the sign and magnitude of a quantum exchange favor different fields

[Protocol](gate.md) · [Exact moment code](moments.py) · [Rational certificate](moments.log) · [Independent Bloch check](momentcheck.py) · [Output](momentcheck.log) · [Response](response.md)

## Rule and motivation

An amplitude can be separated into a rotation and a positive magnitude. Consider a single gauge-covariant hopping matrix $B$ and compare using only the rotation with keeping its magnitude as well. On an even 4D torus with unit pitch write $T_i$ for the forward link shift, $P_i^\pm=(1\pm\gamma_i)/2$ for spin projectors, and

$$
 B=3I-\sum_i(P_i^-T_i+P_i^+T_i^\dagger),\qquad
 R=(B^\dagger B)^{1/2},\quad H=\gamma_5 B,\quad
 Q=B R^{-1}=\gamma_5\operatorname{sign}H .
$$

Take $D_m=aI+bQ$ where $a=1+m/2$, $b=1-m/2$. The proposed weight on the phases is $\det D_m$ times product Haar. All four directions are treated alike. Invertibility of B holds almost surely at finite volume. The sign rule is [Neuberger overlap](https://arxiv.org/abs/hep-lat/9707022) at height one, used here without an independent gauge action. Chiral kinematics is an input. Unlike the operator of 0506, B has negative Wilson mass and the real part need not control the covariant gradient. Thus [0506's bound](../LAW-0506/decay.md) cannot simply be applied. The [review](kernel.md) checks its endpoints and extends it to a neutral exchange contraction in the old model.

On a flat field $B(p)=3-\sum_i\cos p_i+i\sum_i\gamma_i\sin p_i$. The only zero of $D_0$ occurs at zero momentum. All fifteen other corners give $D_0=2I$. These are cutoff values of a symbol, not fifteen measured rest masses. The identity $\{\gamma_5,D_0\}=D_0\gamma_5D_0$ follows from unitarity and $\gamma_5$ Hermiticity. It leaves the one-flavor Jacobian and vacuum to be checked separately.

## A strict comparison independent of volume and twists

Let F be any flat field and P any field with every elementary plaquette equal to −1. Use any flat holonomies in either background. For **every even side $L\ge50$ and $0\le m<2$**, putting $V=L^4$, the following lower bound holds when the flat determinant is nonzero.

$$
 \frac1V\log\frac{\det D_m(P)}{\det D_m(F)}
 >0.02(1-m^2/4).
$$

For a zero flat determinant the ordering is automatic. The analogous bounds on the normalized Brillouin integrals follow by the same moment calculation. At $m=2$ both determinants are constant. Thus the configuration realizing the free light electron cannot be the global determinant maximum. This is a pairwise comparison, not a theorem of spontaneous flux order. Each configuration by itself has Haar measure zero.

### A finite computation that suffices on arbitrarily large tori

Put $A=B^\dagger B$. The hopping norm gives $A\le49 I$. On F the squared singular value is $1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j)$, at least one. On P the Hermitian parts of different shifts anticommute. Their sum has norm at most two, so $\operatorname{Re} B\ge I$ and again $A\ge I$. An example is $U_i(x)=(-1)^{\sum_{j<i}x_j}$. In particular for a normalized Q eigenvector with eigenvalue z,

$$
 \operatorname{Re}z\,\langle R\rangle=\operatorname{Re}\langle B\rangle\ge1
$$

on P, so $\operatorname{Re}z\ge1/7$. There are no light modes there even at m=0. The same conclusion holds locally around this field with a weakened gap.

Define $\tau=\operatorname{Tr}/(4V)$ and $\mu=\operatorname{Re}\tau Q$. To bound it without extrapolation, put $X=(25I-A)/24$ and use the Legendre generating function at $r=3/4$,

$$
 A^{-1/2}=\tfrac14\sum_{j=0}^\infty r^j P_j(X),\qquad
 \left|\mu-\tfrac14\sum_{j=0}^{24} r^j\operatorname{Re}\tau[B P_j(X)]\right|
 \le 7r^{25}.
$$

Indeed $16(1-2rX+r^2)=A$ and $|P_j(x)|\le1$ on the spectral interval $[-1,1]$. The omitted tail is below .005268. A degree-j word has at most $2j+1$ hops. For $L\ge50$ none of these closed words with $j\le24$ can wind. Their values are independent of global holonomies and lattice size.

[moments.py](moments.py) enumerates translations $T_1^{x_1}\cdots T_4^{x_4}$ and the 16 ordered real Clifford words. Their normalized trace inner product is the ordinary dot product of coefficients for the non-winding words used here. A shift on axis i picks up $(-1)^{f\sum_{j<i}x_j}$ with f=0 on F and f=1 on P. Left multiplication by $\gamma_i$ toggles bit i with sign given by the number of preceding occupied bits. Signed permutations of the coordinates act simultaneously on the Clifford words and translation ordering. Store only sorted nonnegative absolute displacements and multiply dot products by their exact orbit sizes. Equivalently take $v_j=(100I-4A)^j$, $w_j=2Bv_j$. The traces for powers $2j$ and $2j+1$ of X are the respective dot products of $v_j$ and $v_{j+1}$ with $w_j$, divided by $2\cdot96^{2j}$ and $2\cdot96^{2j+1}$. Cyclicity is enough. B need not commute with A.

| Background | Degree 24 mean before tail | Bound used | Independent $L=52$ mean using exact matrix function |
|---|---:|---:|---:|
| Flat | .833474403306 | $<.84$ | .833474009166 |
| All π | .910762144188 | $>.90$ | .910754428598 |

The first column uses integer walks and rational polynomial coefficients. [momentcheck.py](momentcheck.py) uses a separate 16-site cell, Bloch spin matrices, spectral decomposition and Clenshaw recursion. It verifies 16 polynomial traces, including the rational degree-24 values. Lean verifies the tail arithmetic and resulting rational comparisons. The walk implementation, trace argument and analytic approximations are outside Lean.

### Turn the mean into a determinant inequality

Set $x=\operatorname{Re}z$ and $t=(1-m^2/4)/2\in(0,1/2]$. Each squared determinant factor divided by four is $1-t(1-x)$. Subtract the common $4\log2$ from the log weight per site. On F use $\log(1-u)\le-u$ to bound the remainder by $-2t(1-\mu_F)<-.32t$. On P all x lie in $[0,1]$. Twice using the chord bound for the concave logarithm gives

$$
 \log[1-t(1-x)]\ge(1-x)\log(1-t)\ge-2t(1-x)\log2 .
$$

Thus the remainder on P exceeds $-.28t$ since $\log2<.7$ and $\mu_P>.90$. The difference exceeds $.04t$, as claimed. The proof covers more masses than the original numerical plan. This extension followed the first score and has an independent calculation of its central traces.

## Three different limitations

1. The comparison rules out the flat global maximum. The [entropy argument](gauge.md) separately shows that having even 60% of faces within a common sufficient smoothness tolerance is exponentially unlikely. Neither identifies the thermodynamic state.
2. The [period-two stripe](kernel.md) has a projected overlap tail of order $1/n$. This defeats one exponential estimate valid on all backgrounds of nonzero probability, including finite-volume determinant support. It does not preclude localization around a typical source.
3. The [revised action](response.md) keeps R once. It reverses the two numerical signs. It also allows a new small singular value where B itself is nearly singular. The all-mass inequality above applies only to the original sign projection.
