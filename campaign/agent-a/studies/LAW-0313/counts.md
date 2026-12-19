# Two clocks, a transverse ruler and a boost counterexample

[Prediction](boost-plan.md) · [Exact finite rectangles](center.log) · [Inclined-strip code](boost.py) · [Bounds](boost.log) · [Geometry](geometry.log)

## Independent Abelian control

Use the three-element center group on an open two-chain product. This is a three-state rotor, distinct from the continuous 312 scalar. Each diamond has Fourier coefficients (1,u,u), each gauge-covariant link (1,v,v) after fixing fundamental site variables to identity. The parameters are positive and below one. Write $a=-\log u,\ b=-\log v$. For a target current J the normalized expectation is

$$W_J=Z_J/Z_0,\qquad Z_J=\sum_{f\in\mathbb F_3^\mathrm{faces}}u^{|f|}v^{|\partial f-J|}.$$

This follows from Fourier expansion and Haar integration on each edge. Bars count nonzero entries. Open lines include endpoint matter. On an R×T rectangle D, A=RT and P=2(R+T), put $J=\partial 1_D$. At least A−H cells carry flux if $h=f-1_D$ has H occupied cells in D. Each row or column intersecting that support costs two jumps including the outer zero boundary. Thus $|\partial h|\ge 2H(1/R+1/T)$. The minimum is exactly $\min(aA,bP)$, attained by filling D or leaving it empty. [Lean](Flux.lean) checks the lower-bound interpolation. This is a leading exponent when both costs grow at fixed ratio on the finite grid, not an exact finite-coupling free energy.

[Integer transfer](center.py) uses a row of ternary face states q of width W with weight $d(q)=u^{|q|}v^{|Dq-J|}$, D the first difference including both outer zeros. Between rows the kernel $v^{|q-q'|}$ is a tensor product of positive matrices with eigenvalues $1+2v,1-v,1-v$. A rectangular insertion adds the mismatches at both ends. The program retains exact fractions on W=1…5 and T=1…6 at three parameter pairs. Transposition agrees on overlaps and explicit link enumeration checks one and two cells. Removing the middle column of face interactions at u=1/3, v=1/27 suppresses the 3×3 loop by a factor $1.1033\,10^{-10}$ relative to the intact mean. Every matter link remains active. The log also tests one missing face in 3×1. A tension derived from regular coverage cannot be assumed on an arbitrary order.

The large-T transfer radius lies between max d and $(1+2v)^W\max d$ by the diagonal and maximum row sum after similarity transformation. Any q different from a full flux row costs at least two nonzero differences relative to that row. A single charged endpoint needs at least one. Thus vacuum-subtracted pair and single energies differ from $\min(aW,2b)$ and b by at most $W\log(1+2v)$. The code uses sharper Collatz bounds on positive vectors with exact rational ratios. At u=v=1/3 and W=5, $M=1.03774337$ and $V=2.07548042$, with $V-2M=-.000006315$ despite equality of the leading branches with the screened minimum. A polynomial minimum alone misses the finite splitting.

## Continuum and missing-scale attack

Each factor with coefficient p can be written $1-p+3p\,1_{\ell(x)=0}$ for a linear form on link variables in the unitary gauge. Select a subset of active constraints. Its weight is proportional to the product of active 3p and inactive 1−p factors times $3^{-\mathrm{rank}}$. The expectation of a character equals the probability that its current belongs to the span of the active constraints. Conditional activation probability is p for an independent constraint and $3p/(1+2p)$ if redundant. Rank submodularity gives log-supermodularity, hence positive association by the finite FKG inequality. Joint span implies span of the sum. Therefore $W_{J+K}\ge W_J W_K$ and $W_C\ge\max(u^A,v^P)$ for rectangles. Splitting the contour into the long and short lines also bounds the static energy by the sum of the two open rates.

A missing face can be replaced by four active links. A missing link can be replaced by an incident face and its other three links. The activation bounds and a union bound give
$$1-W_C\le4A(1-u)(1-v),\qquad 1-W_J\le |J|(1-v)[(1-u)+3(1-v)]$$
when the respective repairs exist. With spacing ε, $u=e^{-\sigma\epsilon^2},v=e^{-m\epsilon}$, fixed physical area and line length, both deficits vanish at least linearly in ε. Positive association applied to individual repaired links gives the same vanishing upper scale for open energy per physical length. This rules out this naive refinement of the **unrenormalized three-state model**. The log shows σ=m=1 down to ε=$10^{-12}$. No conclusion about other trajectories or SU(3) follows.

## Are these energy steps durations?

**Clock.** For coordinate ranks i,j with product order and displacement p,q>0, count the interval including endpoints and subtract the two boundary ranks with the origin counted once. This gives $(p+1)(q+1)-(p+1)-(q+1)+1=pq$. In the flat null-coordinate interpretation $ds^2=di\,dj$ the proper count duration is $\sqrt{pq}$. By contrast a maximal chain has p+q hops. Each axial cover is null. The Euclidean transfer used above is a statistical direction, not a proper-time tick. Under $(p,q)\mapsto(\lambda p,q/\lambda)$ duration stays fixed and hop count generally changes, as checked by Lean and Z3. The unit and the flat interval prescription are supplied.

**Ruler.** An incomparable displacement $(-m,n)$ has inferred length $\sqrt{mn}$ by taking the corrected rectangle count between its meet and join. Equal rest time for tangent (p,q) requires $pn=qm$. At L=8 a rest tangent (1,1) uses separation (−8,8), a moving tangent (4,1) uses (−16,4). Both give 64 cells. [Enumeration](geometry.py) checks equal-time integer endpoints at all even L through 10. A background flat metric gives exactly the same readings. Changing a rank spacing requires calibrating the product of the two spacings, not the individual null labels. No metric evolution or matter response follows.

**Timelike experiment.** Use a grid strip of cells $0\le pj-qi<d$, with coprime p,q and d divisible by both. Each translation by (p,q) advances $\sqrt{pq}$ duration and encloses d cells or d/2 metric area. The two staircase boundaries are translates separated transversely by $L=d/(2\sqrt{pq})$ in the flat interpretation. This is the separation of repeating profiles. A microscopic stair has a varying transverse coordinate within one period. For odd L in the moving case the exactly simultaneous offset is fractional, so use the repeated-profile definition. The failure persists at even L with integer offsets. Only the indexed laboratory and gauge measure are periodically continued along the translation for a trace. Cut it after t periods and cap it for a second experiment. The change of seam and cap terms in any exponent is bounded by a constant depending on width, parameters and tilt, independent of t, since only finitely many bonds cross that cut. A finite-state positive transfer along the translation gives the same limiting rates. The estimates below hold uniformly for the periodic strips and hence in that long-strip limit.

For t translations the strip splits in one direction into pt chains of length d/p, and in the other into qt chains of length d/q. A vacuum chain has endpoint values 0,0, a single boundary insertion has 1,0 and the pair has 1,1. Costs are a per nonzero cell and b per change between neighbors including endpoints. Split the area cost between the two directions in fractions $\alpha=p/(p+q)$ and $1-\alpha$. Let $S(n,B)$ sum the exponential weights on one chain of n cells with cost a and mismatch B and the selected endpoints. Hölder's inequality gives

$$t^{-1}\log Z_J\le U_J=\alpha p\log S(d/p,b/\alpha)+(1-\alpha)q\log S(d/q,b/(1-\alpha)).$$

The minimum cost per period is 0, $b(p+q)$ or $\min(ad,2b(p+q))$ respectively. Each chain separately either stays filled or pays the endpoint changes, and the global all-zero or all-one choice attains both directional minima. Therefore
$$-U_J\le -t^{-1}\log W_J\le E_J^\mathrm{min}+U_0.$$
This avoids exchanging coupling and volume limits. The program sums three short periodic strips independently, including all $3^8$ fillings for the (4,1) case. Values below are outward rounded and divided by $a\sqrt{pq}$ for $a=4\log3,\ b=3a$.

| L | (1,1) pair | (4,1) pair |
|---:|---:|---:|
| 5 | [9.9999,10.0001] | [9.9999,10.0001] |
| 6 | [11.8394,12.0001] | [11.9994,12.0001] |
| 7 | [11.9943,12.0001] | [13.9607,14.0001] |
| 8 | [11.9943,12.0001] | [14.9529,15.0001] |

At L=8 the single rates are in [5.9971,6.0001] and [7.4951,7.5001]. The pure-area limit v=0 on an open rectangle gives rate $2L$ for either tangent. The discrepancy appears when screening counts links. Both laboratories can calibrate their own screening mass and find a pair plateau close to twice that mass. The absolute comparison fails. Count duration and count length passed their geometrical checks while the matter law distinguished the two laboratories. This rejects covariance of this specific grid rule, not all relational constructions. Unequal laboratory records can also occur on a fundamental lattice.
