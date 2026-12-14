# Charged map on the repaired 0111 jet through order three

The reported ranks through degree two reproduce. Degree three adds a fourth L pivot. The truncated calculation leaves **six pairs**, two in each sector. The [order-seven obstruction](../README.md) prevents this fixed second coefficient from giving a full family.

Run from this directory with the LAW-0147 audit directory on the Python search path.

```sh
PYTHONPATH=../inputs python charged3.py
PYTHONPATH=../inputs python charged3.py first
```

The logs agree except for the choice of contraction. The script shares the resolution, degree bases, character assignments, initial Čech inclusion, internal differential, invariant End representatives, End product and End primitive solver. It does its own charged action, Čech contraction, transfer, Schur reduction and independent block rank check. It uses no charged solver, charged rank outputs or stored traces. The End primitives and their splitting are shared because changing them could change the jet.

Write $a=a_{16}+3a_{21}+a_{24}$, $b=a_2+a_4$, $h=5a_7/2+a_{17}$, $X=3\theta/2$, $T=-3\theta^2/2$, $\theta^3=2$. With $P$ the shared primitive and braces denoting the anticommutator, use

$$
A_1=a,\qquad A_2=-z+Xb+Th,\qquad
A_3=P\{a,z\}-X(P\{a,b\}+a_{23})-TP\{a,h\},\qquad z=P(a^2).
$$

For each degree-one ambient generator $u$, let $v_0=i(u)-H\delta v_0$ and $D_0u=p\delta v_0$. At order $n>0$ compute
$$
R_n=\sum_{j=1}^n A_j v_{n-j},\quad v_n=-H(R_n+\delta v_n),\quad D_nu=p(R_n+\delta v_n).
$$
The finite descending Čech degree solves these implicit equations. The first run uses the last available vertex on each factor. The control uses the first available vertex.

The constant differential has shape $22\times64$ and rank 8. The preceding differential has rank 33. Its pivot minor remains a unit over the truncated power series ring. Since the composite vanishes through degree three by the bundle equation, keeping the 31 complementary columns preserves the image. The eight origin pivot inputs have zero constant component for any lifted kernel element in that complement. The first run skips their cubic tails. The control includes them.

Eliminate the origin unit block by its series Schur complement, divide the remaining map by $t$ and repeat over $\mathbb Q(\theta)$. As an independent rank check, for $k=1,2,3,4$ build the lower triangular Toeplitz matrix with block $(i,j)$ equal to $D_{i-j}$ for $i\ge j$. Its rank must equal $\sum_{j<k}(k-j)m_j$ with $m_j$ the number of pivots of order $j$.

| Sector | Toeplitz ranks | Pivots by degree 0, 1, 2, 3 | Charged pivots through degree 3 |
|---|---|---|---|
| L | 4, 9, 16, 24 | 4, 1, 2, 1 | 4 |
| Q | 2, 6, 10, 14 | 2, 2, 0, 0 | 2 |
| Qc | 2, 6, 10, 14 | 2, 2, 0, 0 | 2 |

The L order-two Schur minor on rows 13,20 and columns 16,49 is $3\theta^2/2$. The order-three Schur pivot on row 10 and column 52 is $3\theta$. Row and column labels retain the original zero-based indices in degree two and degree one of the ambient basis. With $X=T=0$, the L Toeplitz ranks revert to 4,9,15,21 and there is no degree-three pivot. This control is a lower-order jet only.

Subtracting the cumulative charged pivots from the initial pair counts $(6,4,4)$ gives $(2,2,2)$ through degree three. With no further lifts or additional thresholds, the stated C,L,R convention gives $b=(12,12,12)$ and the ideal normalized color weight is $21/63=1/3$. Equal slope differences and this normalized mark do not distinguish different equal pair counts. An absolute slope could distinguish them under the same assumptions. The calculation gives no physical mass scale or threshold.
