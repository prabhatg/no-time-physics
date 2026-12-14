# Replaying the L pivot from PR 325 in C++

**Result.** The order-three L pivot at row 10 and column 52 is $3\theta$ for $\theta^3=2$. On the repaired truncated 0111 jet the charged ranks through order three are $(4,2,2)$ in $(L,Q,Q^c)$ order. This is a statement about a finite jet. It gives no spectrum on a full vacuum.

The original [charged audit](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/charged/charged3.py) used Python. The C++ source supplied here is a new implementation. The target from the Python calculation was known in advance. This is an internal cross-check. Both implementations share the underlying resolution, coordinate choices and End splitting.

Run **bash replay.sh** here with Python 3.12 and GNU C++ 14.2 in C++17 mode. The Python standard library suffices. [export.py](export.py) and [ambient.py](ambient.py) export the neutral representatives and neutral primitive pivots in the same order as LAW-0149. [charged.cpp](charged.cpp) generates the charged bases, reconstructs the bundle coefficients, transfers the charged differential and computes both rank tests. It uses the shared [cochain kernel](cochain.hpp). The executable reads no charged data. The driver checks signed integer overflow, requires exact divisions and compares the complete [output](charged.log).

## Jet and controls

Let $a=a_{16}+3a_{21}+a_{24}$, $b=a_2+a_4$ and $h=5a_7/2+a_{17}$. Take $A_1=a$ and at orders two and three add the negative primitive of $\sum A_i A_{n-i}$ to the respective closed additions $Xb+Th$ and $U a_{23}$. Nonzero entries in the table use $X=3\theta/2$, $T=-3\theta^2/2$, $U=-3\theta/2$. The repaired jet is mode 2. The other jets test the mechanism through degree three only. Each coefficient equation is checked on the full cochains.

| Mode | Nonzero additions | L block ranks for lengths 1 to 4 | L positive pivots at orders 1, 2, 3 |
|---|---|---|---|
| 0 | None | 4, 9, 15, 21 | 1, 1, 0 |
| 1 | $X,T$ | 4, 9, 16, 24 | 1, 2, 1 |
| 2 | $X,T,U$ | 4, 9, 16, 24 | 1, 2, 1 |
| 3 | $T$ | 4, 9, 16, 23 | 1, 2, 0 |
| 4 | $X$ | 4, 9, 15, 22 | 1, 1, 1 |

Every colored block gives ranks $2,6,10,14$. Both first and last vertex contractions give the displayed results. Holding the bundle splitting fixed is essential. The cubic addition matters for other equations but removing it alone preserves this pivot. Modes 3 and 4 separate the second-order and third-order gains.

## A direct cochain witness

Use zero-based ambient charged labels before removing the degree-zero image. The degree-one column $e_{52}$ is the mixed section $x_1y_0$. Column $e_1$ is target summand 3 with exterior mask 6 and Laurent monomial $1/(y_0 y_1 y_2 y_3)$. In degree two the target $e_{10}$ has summand 10, mask 6 and monomial $x_2 x_3/(y_0 y_1 y_2 y_3)$. All three are invariant.

Let $I$ denote ordinary ambient inclusion, $H$ the Čech contraction, $d$ the undeformed full charged differential and $\delta$ its internal part. Lift $e(t)=e_{52}+t e_1$ by solving
$$
v_n=I e(t)_n-H\left(\delta v_n+\sum_{j=1}^n A_j v_{n-j}\right).
$$
The same recursion with $A=0$ gives the undeformed lift $i(e_{10})$. For both contractions the function **witness** checks the equality of Laurent cochains
$$
(d+A)v=2X\,t^3 i(e_{10})\pmod {t^4}.
$$
It verifies both the projected and unprojected equalities. Since the input through first order is independent of $X,T,U$, both sides through order three are affine in those three variables. Products of two variable-dependent terms would require order at least four. Modes 0, 3 and 4 fix the constant, $T$ and $X$ terms. Subtracting modes 1 and 2 fixes the $U$ term. Thus the witness identity extends to arbitrary $X,T,U$ with the displayed choice of closed additions. The full pivot count is asserted only for the five tested modes.

## Why a lower pivot cannot absorb this column

For every one of the 64 degree-one inputs, transfer the charged differential to obtain matrices $D_0,\ldots,D_3$ with 22 rows. Check character preservation and the composition with the preceding map at order zero. The preceding rank is 33. Removing the corresponding unit directions leaves 31 input columns. Within each character block compute two quantities.

1. For each length $k=1,\ldots,4$ take the rank of the lower triangular block matrix with blocks $D_{i-j}$, both on all columns and on the retained columns. These two ranks agree.
2. Starting with the retained columns, eliminate one lowest-order pivot at a time by series column operations. The order-three surviving column in modes 1, 2 and 4 is exactly $e_{52}+t e_1$. The leading output on its surviving rows is $3\theta e_{10}$. If $m_j$ is the number of pivots of order $j$, including units at zero, require the measured block rank to be $\sum_{j<k}(k-j)m_j$ at each length.

On the repaired L block, the fourth rank is 24. The lower pivots alone account for $4\cdot4+3\cdot1+2\cdot2=23$. The remaining unit of rank certifies an additional pivot. The C++ kernel scales the series argument by 12 to keep cochains integral. It removes that scale before field elimination in $\mathbb Q[\theta]/(\theta^3-2)$.
