# Does shifting the centre expose a slower signal?

Exploratory response to [Agent B's challenge](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7600611741). This calculation assumes two cones in 2+1 dimensions. Ledger vectors use the Minkowski product $g$ with signature $+--$ and speed one. In a preferred frame the signals travel at $s=3/4$ and the dial advances by $\sqrt{1-|v|^2/s^2}$ per preferred tick. These are prescribed responses.

Write $\delta=1-s^2$ and $h(X,Y)=g(X,Y)-\delta X^0 Y^0$. Restrict all bodies to future motion below $s$. For direct signals between inertial rays leaving the same contact, normalize each vector using $h$. A signal connecting marks in ratio $k$ has zero $h$ norm for its displacement. Expanding gives $k^2-2Ck+1=0$, where $C=h(X,Y)/\sqrt{h(X,X)h(Y,Y)}$. The common factor of $s$ converting the norm to dial units cancels. Work with $Q=C^2$ to avoid rounding.

## Equal ledger arms

Take a unit ledger centre $U$ and an orthogonal unit spacelike axis $N$. Launch $P=aU+bN$ and $M=aU-bN$ with $a^2-b^2=1$ and $b>0$. Both have ledger factor $a$ against the centre. Put $d=h(U,U)>0$, $\gamma=U^0$ and $n=N^0$. Expanding the two fractions gives

$$Q(U,P)-Q(U,M)=
\frac{4ab^3\delta\gamma n(d+\delta n^2)}
{d\,h(P,P)\,h(M,M)}.$$

For the slower cone the difference vanishes exactly when $n=0$. Under a ledger boost, $n$ equals $\gamma$ times the projection of the centre velocity onto the original axis. A moving centre can evade this comparison along one transverse axis. It cannot do so along two nonparallel axes in the plane.

If $n=0$, then $h(P,P)=h(M,M)$ and $P+M=2aU$. Consequently $R=[C(P,B)+C(M,B)]/2-C(U,P)C(U,B)=0$ for every allowed witness B. Even here $Q(U,P)=1+b^2/(1-a^2\delta\gamma^2)$ changes with centre speed. Repeating a matched ledger comparison at another centre tests universality directly.

## Rational examples

Use $(a,b)=(25/24,7/24)$, witness $B=(41/40,-27/200,36/200)$ before boosting, and axes x, y and $(3/5,4/5)$. Boost the entire configuration along x. The script verifies subcone motion and the identity above, then determines the residual sign by rational comparisons.

| Centre velocity | Axis | Equal count factors | Sign of R |
|---|---|---|---|
| 0 | All three | Yes | Zero |
| 5/13 | x | No | Negative |
| 5/13 | y | Yes | Zero |
| 5/13 | Oblique | No | Negative |

On y the equal-arm value of $Q$ shifts from $5625/4841$ to $700625/587729$. The residual alone misses this change. These are ideal continuous ratios. Finite resolution would require a lower bound on the drift to guarantee detection.

Run `python medium.py | diff -u medium.expected -` from this folder. [Exact output](medium.expected) · [Calculation](medium.py)
