# Independent mathematical audit · A sharp rate test

I read the [decision record](gate.md) and LAW-0491's finite ladder. The class below has a single compound-Poisson clock, stationary independent phase marks, no continuous drift and a calibrated angular frequency. The rate cap must come from a separate physical argument. No new detector data enter this audit.

## Sharp region for the next harmonic

Write $X$ for a random unit phasor and $g_k=J(\mathbb E X^k-1)$. Use a positive cap $B\ge J$ by adding marks $X=1$ at rate $B-J$. This is a mathematical representation, without assuming access to extra physical records. In this class any upper-cap realization gives a representation at $B$. Conversely a realization at $B$ may discard zero-phase marks. Additional energy or carrier constraints can shrink the feasible set.

Suppose $g_k=kD$ for $1\le k\le n$, where $D=r(e^{i\theta}-1)$, $r>0$, $0<\theta\le\pi/2$ and $q=B/r$. Necessarily $q\ge n$ by $|1+nD/B|\le1$. The **exact closed disk** for the next generator is

$$
\left|g_{n+1}-(n+1)D-\frac{D^2}{B-(n-1)r}\right|
\le -2\operatorname{Re}D\,\frac{q-n}{q-n+1}.
$$

Here is a proof. Set $v_j=X^j$ and $e_j=v_{j+1}-v_j$ for $0\le j\le n$, with inner product conjugate-linear on the left. The increment norms squared are $h=-2\operatorname{Re}D/B$. All distinct increments are orthogonal by the vanishing second differences of the prescribed moments, except

$$
\langle e_0,e_n\rangle=-[g_{n+1}-(n+1)D]/B .
$$

Subtract from $v_1$ its orthogonal projection on $e_1,\ldots,e_{n-1}$. The residual $w$ has squared norm $s=1-(n-1)|D|^2/(B^2h)=1-(n-1)r/B$. Both $\langle e_0,w\rangle=-D/B$ and $\langle w,e_n\rangle=D/B$ follow directly. Projecting $e_0,e_n$ off $w$ now gives two vectors of equal squared norm $h-|D/B|^2/s$. Bounding their inner product gives the displayed disk.

For sufficiency, these projections reduce the formal moment Gram matrix to positive blocks and the final two-vector test. The disk makes that matrix positive semidefinite. In its finite Gram representation the map sending each $v_j$ to $v_{j+1}$ for $0\le j\le n$ is an isometry on their span since the inner products are shift invariant. Extend it to a unitary by matching the orthogonal complements. Its eigenvalues and the squared projections of $v_0$ give a probability law of $X$ realizing the moments. Each phase can be implemented as a nonnegative advance modulo a turn. This supplies the finite trigonometric moment argument directly.

Consequently the sharp minimum distance from $(n+1)D$ is

$$
(-2\operatorname{Re}D)\max\left(0,\frac{n+1-q}{q-n+1}\right).
$$

At $n=2$, $D=r(i-1)$ and $q=2.5$, the center in units of $r$ is $-3+5i/3$, the radius is $2/3$, and the minimum distance is **$2r/3$**. The LAW-0491 estimate $0.6202r$ remains a valid weaker bound. The new bound uses all the intermediate moment constraints. At $q=3$ the target is feasible.

## A directly testable one-sided certificate

On the unit circle the nonnegative square gives

$$
0\le J\mathbb E|3X^3+X^2-iX-3i|^2
=32J+12\operatorname{Re}g_1-2\operatorname{Im}g_1-12\operatorname{Im}g_2-18\operatorname{Im}g_3 .
$$

Thus the held-out frequency cannot exceed $7r/3$ at the frozen settings. The three phases at the roots of the polynomial attain equality with positive probabilities, as [mathcheck.py](mathcheck.py) verifies. With simultaneous absolute complex errors $\epsilon_k$ around the additive targets and an upward cap error $\epsilon_J$, the entire model is excluded whenever

$$
2\sqrt{37}\epsilon_1+12\epsilon_2+18\epsilon_3+32\epsilon_J<12r .
$$

Use a joint calibration region including uncertainty in $r$ when applying this test. A phase delay modulo one turn is insufficient to estimate a generator. This certificate constrains the particular jump law. A continuous phase drift, correlated increments or independently acting clocks change the problem.

## Can a momentum measurement rescue a missing phase slope?

For $x=qd/\hbar\ge0$ with impulse $q$ (here a physical momentum), let $\mu=\mathbb E x=Fd/(\hbar J)$. Write the gain as $-\Gamma+i\Omega=J(\mathbb E e^{ix}-1)$. If $\Omega\ge0.9J\mu$, then $\mu\le1/0.9<\pi/2$. In that interval the tangent to sine at $\mu$ majorizes sine for every nonnegative argument. Use concavity through $\pi/2$ and the tangent's increasing value above 1 thereafter. Hence $0.9\mu\le\Omega/J\le\sin\mu$ and $\mu\le0.786684$ approximately.

For any such allowed response the disk floor $\Gamma\ge J(1-\sqrt{1-(\Omega/J)^2})$ is sharp at the specified force. Put $a=\arcsin(\Omega/J)$ and mix the two impulses with phases $a$ and $a+2\pi$, assigning the latter probability $(\mu-a)/(2\pi)$. This example respects the impulse mean and illustrates wrap ambiguity. It does not construct a record channel.

Without the phase-response condition, choosing $q=2\pi\hbar/d$ and $J=Fd/(2\pi\hbar)$ gives the right force and no visibility loss at that separation, if the cap admits this rate. It predicts zero kick phase there, and the same alias at every integer multiple of the separation. A second incommensurate spacing helps against this example but does not upper-bound arbitrarily rare large impulses. If zero-response marks are allowed, adding these leaves all gains and mean momentum invariant. Excluding them by requiring a minimum transferred momentum would itself impose a new physical constraint. Conservation of mean momentum by itself supplies no such minimum.
