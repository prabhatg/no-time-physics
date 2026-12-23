# One scatterer, three meanings of speed

## Common microscopic rule

Retain [0431's incidence construction](../LAW-0431/fusion.md), including its special square completion and the assumption of a four-port seed. The graph grows as the nonnegative integer four-vectors. Each cover adds one unit. To remove the classical bypass we grant the most favorable implementation for an emergent light cone. Incidence is kinematic, independent of messages. All mobile payloads must go through the **same** local fermion gate and edge shift. There is no separate sibling message, no readable remote address bus and no direct copy to an outgoing channel. An event with several occupied inputs uses the joint gate. A local record can be retained or discarded, but cannot travel except by the stated transport law. The model still distinguishes possible events from actual clicks. No proof of a process that generates the graph from clicks alone is assumed.

Use unit step lengths $t_i=(\pm1,\pm1,\pm1)/\sqrt3$ with sign product positive, ordered +++, +−−, −+−, −−+. The layer count is $n=\sum_i k_i$, the spatial embedding $x=\sum_i k_i t_i$. One step applies

$$
C=\frac1{\sqrt3}\begin{pmatrix}
0&1&1&1\\1&0&i&-i\\1&-i&0&i\\1&i&-i&0
\end{pmatrix}
$$

and shifts each component along its own edge. At higher occupation apply the [interaction](relay.md) first and the exterior powers of C next. Use the full interior, or start sufficiently far from a growing boundary for the duration of the experiment. A blank input at the physical boundary carries vacuum. The sector with one particle and otherwise empty space is identical for **every** coupling. The candidate material speed is $c_*=1/3$.

## Test 1. Strict no-signaling already fails in vacuum

The sender chooses one of two normalized one-particle inputs $C^\dagger e_0$ or $C^\dagger e_2$ in the local cell. This places the first outgoing particle on port 0 or 2. No preparation elsewhere depends on that choice. At generation two put the receiver at displacement $t_0+t_1$ and detect incoming port 1. Only the path 01 can contribute. The click probabilities are 1/3 and zero. With equal priors and a guess on every shot, success is 2/3. The displacement has length $2/\sqrt3>2/3$. There is no advance comparison of data or conditional selection on a click. A nonzero response at a forbidden receiver suffices to disprove an exact cone.

At even N the unique contributing path with first port 0 to the equal 0,1 counts and no other colors is alternating. Repeats vanish. The click probability is $3^{1-N}$ versus zero, with speed $1/\sqrt3$. Complete route tags after each shift leave these probabilities unchanged. The two-step witness persists for any perturbation retaining a nonzero transition and a spatial bound below that speed. For an arbitrary initial incoming basis state, one can instead compare port 1 against port 0 as the input before the first scatter, giving 1/9 versus zero at that receiver. This last choice works with dephasing before launch.

## Test 2. A sharp large-distance upper bound

The short-distance counterexample understates the positive result. Measure projected position along a unit vector u at the incoming **edge midpoint**, $Y=u\cdot(x-t_i/2)$. A transition $i\to j$ advances this by $u\cdot(t_i+t_j)/2$. This differs from a vertex-to-vertex displacement by at most one in total. Set $T=\mathrm{diag}(u\cdot t_i)$ and $R=\exp(sT/2)$, $s>0$. Weight an amplitude by $\exp(sY)$. A single weighted step is, up to a relabeling of outputs, $G=R C R$.

G is Hermitian with determinant one. It and its inverse have trace zero, so the four eigenvalues are $\pm b,\pm1/b$, $b\ge1$. Directly summing the squared moduli of its entries gives

$$
\cosh(2\log b)=\frac{\mathrm{tr}(G^2)}4
=\frac13\sum_{a=1}^3\cosh(2s u_a/\sqrt3)
\le\frac{2+\cosh(2s/\sqrt3)}3 .
$$

The power series and $\sum_a u_a^{2j}\le1$ for every positive integer j give the bound, attained on axes. Thus

$$
\log\|G\|\le f(s)=\operatorname{asinh}[\sinh(s/\sqrt3)/\sqrt3],
\qquad f'(0)=1/3 .
$$

Here is the extension to **interacting** particles. Let $M_s=\sum_{\rm modes}\exp(2sY)\langle n_i\rangle$ be the exponential moment of occupation. The local phase gate commutes with every input number. After that gate the one-body density matrix is still positive, even in an entangled Fock state. Scattering conjugates it by C, so $G^\dagger G\le e^{2f(s)}I$ gives $M_s(n+1)\le e^{2f(s)}M_s(n)$ by a trace inequality. Any nonselective local monitoring that preserves those input expectations also respects this step. There is no factor raised to the particle count.

For expected initial count B, initially supported on $Y\le0$, the chance of at least one particle reaching $Y\ge vN$ at step N is at most

$$
B e^{-NI(v)},\qquad I(v)=2\sup_{s\ge0}(sv-f(s)).
$$

For $1/3<v<1/\sqrt3$ put $h=\sqrt3 v$ and $\sinh(s/\sqrt3)=\sqrt{(3h^2-1)/(1-h^2)}$. At the geometric midpoint edge the rate tends to $\log3$, sharp in the exponential scale by the alternating path. The example at $v=.4$, N = 128 gives $1.37\times10^{-7}$ for B = 1, with the stated midpoint endpoints. For vertex endpoints subtract one step of margin. A finite directional net with arbitrarily small fixed speed slack bounds a radial exterior. Polynomial multiplicities cannot overcome exponential decay. For a passive source sending into vacuum the remote state is close to vacuum when its expected occupation is small, by projection onto the vacuum and the trace-distance bound by the square root of the nonvacuum probability. This inference fails in a prefilled medium. The proof bounds particles transported from a localized supply. It does not bound how a perturbation propagates through matter already in place.

## Test 3. Is the round front actually reachable?

A separate check of the 0431 speed uses $V_a=(T_a+C T_a C)/2$, where $T_a$ contains the a-components of the step vectors. These commute with C. Direct multiplication gives $\{V_a,V_b\}=2\delta_{ab}I/9$ on all four modes. The projected first-order shifts on either eigenspace of C therefore have speeds ±1/3 in every direction. [All nine identities](walk.py) and 1,000 tilted matrices were checked independently of the previous eigenvalue scan.

For the free homogeneous walk its two-step phase obeys $\cos(2\omega)=\sum_a\cos\xi_a/3$, $\xi_a=2k_a/\sqrt3$, from the paired characteristic polynomial. At regular points the velocity vector is

$$
\nabla\omega=\frac{(\sin\xi_a)_a}{\sqrt3\sqrt{9-(\sum_a\cos\xi_a)^2}} .
$$

Its closure is the **whole ball**. For a chosen unit direction u take $\sin\xi_a=t u_a$ from t = 0 up to $1/\max|u_a|$, initially taking positive cosines. Then reverse t to zero with the sign of one maximal component's cosine flipped. This continuous velocity path along u starts in the limit at 1/3 and ends at zero because the terminal cosine signs are mixed. No internal singularity occurs. This proves attainability of each interior velocity in the bulk Fourier model.

A smooth packet of width $N^\alpha$ with $1/2<\alpha<1$ around a regular momentum in a chosen band suffers residual phase $O(N^{1-2\alpha})$ by Taylor expansion. It can be truncated to a sublinear source region with vanishing norm error and captured by a sublinear receiver aperture growing faster than the width. A single localized impulse also gives nonzero asymptotic weight to any fixed open velocity neighborhood by the ballistic weak limit for translation-invariant walks, using a mixture of input ports to populate both bands. These are scaling statements with resolution and preparation assumptions. At a predetermined point and finite time the transition can vanish. The smooth boundary is obtained by taking the closure, not by declaring all finite tails zero.

## Irreversible monitoring and the price of a route record

For [0431's experiment](../LAW-0431/waves.md) evolve the whole density matrix on count positions and incoming ports, using Gaussian integer numerators and a formal cube root for the phase program. After each shift either keep the off-diagonals or erase entries with distinct port labels. This second method returns 12/27 and 3/27 in the coherent arms and 6/27 in both fully tagged arms. Exact hypergeometric comparisons and integer binomial sums give .998883648 power at 100 shots per arm. [Replay](walk.log).

An additional exact check covers full occupation recording at **every** event. Given occupied inputs B and outputs A the probability is $|\det C_{A,B}|^2$ for equal cardinality. The interaction phase drops out. [All 70 minors](walk.py) match the following classical process exactly. Independently draw a uniform permutation with no fixed point at each cell and send occupations along its wires. There are nine such permutations. At two particles the output is the same pair with probability 1/9, the disjoint pair with 4/9, and each of four overlapping pairs with 1/9. The other sectors follow directly or by holes. This describes occupation records, not a simultaneous classical assignment of unmeasured observables.

Couple two fully measured histories with identical random permutations. A changed input occupation follows one path whose next color is uniform among the other three. Its mean square displacement is $N/2+3(1-(-1/3)^N)/8$. The probability of ballistic displacement at any fixed positive speed tends to zero. In fact the bounded increment process $S_n-\tfrac14 t_{i_n}$ is a martingale after the first step since the next mean step is $-t_{i_n}/3$. Bounded-difference concentration gives exponential decay. Polynomially many changed inputs retain that property. Thus full recording spoils a nonzero ballistic matter cone while the two-hop strict witness survives. Selectively recording a **bit** while leaving other modes coherent has a very different effect, tested in [the relay](relay.md).
