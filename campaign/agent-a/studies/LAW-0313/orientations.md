# Two local matter orientations without a gauge action

[Forecast](forecast.md) · [Exact contractions](gram.py) · [Fractions and values](gram.log) · [Independent Haar test](haar.py)

## A residual variable does survive

On each vertex take independent uniform unit vectors φ,ψ in complex dimension three. Each cover carries an SU(3) Haar link U and weight
$$(1+k\,\mathrm{Re}\,\phi_i^\dagger U\phi_j)(1+k\,\mathrm{Re}\,\psi_i^\dagger U\psi_j),\quad 0<k\le1.$$
The polynomial coupling is a new structural choice. Set $z_i=\phi_i^\dagger\psi_i$, $s_i=|z_i|^2$. The phase is uniform, the radial density is $2(1-s)$ in s and $m_h=\mathbb E s^h=2/[(h+1)(h+2)]$. A local gauge choice cannot eliminate z. Integrating a link gives
$D_{ij}=1+\lambda(z_i\bar z_j+\bar z_i z_j)$ with $\lambda=k^2/12$.

Take a simple loop of P links. Remove those links and normalize the remaining D factors to define $\mathbb E_0$. Then $Q=\mathbb E_0\prod_C D$ is the partition function ratio. With $a=k/6,b=k^2/24,c=k^2/32$, define

$$G_i=\begin{pmatrix}1&z_i\\\bar z_i&1\end{pmatrix},\qquad H_i=\begin{pmatrix}1-s_i/3&2z_i^2/3\\2\bar z_i^2/3&1-s_i/3\end{pmatrix}.$$

The mathematical reviewer obtained the following identities, with a harmless possible complex conjugation of the ordered trace.

$$3W_3 Q=a^P\mathbb E_0\mathrm{tr}\prod G_i+b^P\mathbb E_0\prod (1-s_i),$$
$$6W_6 Q=b^P\mathbb E_0\prod[(1+s_i)/2],\qquad 8W_8 Q=c^P\mathbb E_0\mathrm{tr}\prod H_i.$$

For the triplet, integrating U itself with the weight gives the two transported vectors times a, plus the conjugate cross product times b via the invariant epsilon tensor. The cross product is orthogonal to the plane. Symmetrized vector pairs give the sextet. The traceless outer products of φ with ψ and vice versa give the octet. Their Gram matrices give the expressions above. [Numerical check](haar.log) uses 648 determinant-one lifts of qutrit Clifford matrices, first checking all needed balanced moments through degree (2,2), the determinant third moment and the vanishing center-charged moments. The full projected matrices agree to 10⁻⁹ for both k values and four endpoint conditions. No assumption of exact design order above these moments is needed.

## Interior dependence without confinement

The angular expansion of products of D has nonnegative coefficients. Only balanced powers survive, implying $1\le Q\le(1+2\lambda)^P$. The all-diagonal trace terms in G contribute 2. In H they contribute at least $2(2/3)^P$. Surviving off-diagonal terms are nonnegative after phase integration. For the sextet, each balanced current raises the radial power, increasing the conditional mean of $(1+s)/2$ from 2/3 or leaving it fixed. Thus each loop has a strictly positive lower bound exponential in perimeter alone for every host. For upper bounds, G has operator norm ≤2, H has eigenvalues $1+s/3,1-s$, and the sextet factor is ≤1. Hence the numerators are bounded above by $2(2a)^P+b^P,b^P,2(4c/3)^P$. There is no asymptotic area law at fixed k when area/perimeter diverges. The bounds themselves do not exclude a transient area window.

On a cycle with no other edges $Q=1+2a^{2P}$ and $(3W_3,6W_6,8W_8)=(2a^P+a^{2P},a^{2P},2a^{2P})/Q$. On a tree the normalized matter-endpoint correlators from the plane, symmetric pair and traceless product give open rates $-\log a,-2\log a,-2\log a$ by successive contractions. The isolated cycle already has these perimeter channels.

**Fixed perimeter, exact.** Use two length-two arms as the Wilson loop and add n spectator arms between the same tips. Integrating each extra middle site gives $1+\rho X$ with $\rho=\lambda^2/3$ and $X=z_0\bar z_1+\bar z_0 z_1$. Expand $(1+\rho X)^n$ using the moments above, with denominator using n+2. For the normalized ratio $8W_8/(6W_6)$ the result is the weighted average over $0\le 2h\le n$ of
$$r_h=1+\frac{h+8}{2(h+2)^2},\qquad
w_h={n\choose2h}{2h\choose h}\rho^{2h}m_h^2[(h+2)/(h+3)]^2.$$
The off-diagonal average uses $2{2h\choose h}h\,m_{h+1}^2/(h+1)$. The r values decrease and the weight ratios on common support $(n+1)/(n+1-2h)$ increase. Pair opposite terms in the cross-multiplied averages to see strict decrease starting at n=1, including the new largest h when support grows. Lean checks the rational ordering and the two-term inequality. At fixed k>0 the mass below any fixed h tends to zero by comparing with one higher power of n. The limit is 1.

| Spectators | k=1 ratio | k=1/2 ratio |
|---:|---:|---:|
| 0,1 | 2 | 2 |
| 512 | 1.90727 | 1.99962 |
| 2048 | 1.30898 | 1.99385 |
| 8192 | 1.03687 | 1.90703 |

On rectangular grids the program expands all nonboundary links into three possible currents, conserves angular power at interior vertices and contracts the remaining matrices exactly around the perimeter. At k=1, the 1×3 and 2×2 triplets are $4.0429912\,10^{-7}$ and $3.9752691\,10^{-7}$. Their perimeters coincide. The 2×2 mean exceeds the fourth power of the one-cell mean by a factor 5,668,701. Both the pure area extrapolation and exact perimeter-only dependence fail. All six geometries and both couplings are retained. Standard Python fractions and FLINT rationals yielded identical logs. This distinguishes connectivity from an independent source of string tension.
