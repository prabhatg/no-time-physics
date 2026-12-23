# From repeated interaction to common translations

## What is supplied

A sector i has preparations $\rho_i(x)$ indexed injectively by its own finite-dimensional real vector space $V_i$. The labels can specify waveform controls. We have yet to identify them with physical events. The operational distance D between two preparations is twice the optimum equal-prior guessing probability minus one. For ordinary quantum theory it is half the trace norm distance. We require its triangle inequality, continuity on each label family, and contraction under admissible deterministic channels. The latter follows by pulling a measurement back through the channel, provided pulled-back measurements are available. This is also meaningful for classical and other probabilistic theories.

1. Supply independent homogeneous families with $D_i(x,y)=g_i(y-x)$ and $g_i(h)=\|h\|_i+o(\|h\|_i)$ as h tends to zero, uniformly in direction. The norm comes from a positive definite inner product. It measures discrimination sensitivity. No temporal sign or physical length is in this norm. For normalized pure translated states of finite momentum covariance this follows by expanding $1-|\langle\psi,U(h)\psi\rangle|^2$ to second order. Independent finite variances and label directions require checking.
2. A directed edge is one fixed, unconditional transformation. With a receiver and any auxiliary apparatus reset independently of x, it takes every member of one family exactly to a member of the next. This defines $f_{ij}$ by its output, initially with no assumed continuity, additivity, inverse or common frame. There is no side wire carrying x. There can be many edges, with no assumption that an edge is reversible. The graph is strongly connected. Repeating a path means repeating the same operations without memory. Access to the auxiliary state, the work budget and resetting matter physically.
3. For each closed path, including its cyclic rotations, compare return labels with launch labels **in the originating sector**. Write $T$ for the return map, $w_n(x)=T^n x-x$, and
$$
\Delta_n=\sup_{x,y}\|w_n(x)-w_n(y)\|.
$$
Require finite one-lap spread and $\Delta_n/n\to0$ over the full domain. This is a strong large-range stability law. It allows unlimited *common* delay and tests only variation across inputs. The individual operations need not have small error in any prescribed common coordinates.

This is a proposed composition principle. An arbitrary interaction need not carry the family intact or remain stable. The model permits a continuum of translations in each component as a primitive. The claim concerns how different components can agree on displacement.

## Step 1. Native distinguishability prevents expansion

For a channel let f be its label map. Then $g_B(f(y)-f(x))\le g_A(y-x)$. One subtlety is that very distant labels could nearly recur in the discrimination metric. Simply inverting g globally would be invalid.

Here is a direct regularity proof. Restrict the input to any compact straight segment parametrized by native arclength. The graph of f is closed by continuity of the preparations in D, channel contraction and injectivity. Where f is locally bounded it is continuous, since a bounded sequence in the finite target space has a convergent subsequence and the graph is closed. On each interval of continuity the small-increment bounds imply a Lipschitz constant one. Indeed partition any compact subinterval finely, use uniform continuity of f there, bound each output increment by $(1+\epsilon)/(1-\epsilon)$ times its input length and let ε decrease to zero. This bound extends to the endpoints by completeness and the closed graph.

If the closed set E of points of local unboundedness were nonempty, cover E by the closed sets on which the output norm is at most the positive integer m. Closedness again follows by subsequences. Baire's theorem gives an open interval relative to the segment meeting E and having bounded output on its intersection with E. Every point in a complementary gap sufficiently near the chosen E point has an intervening endpoint in E in the interval. The Lipschitz estimate to that endpoint bounds the entire neighborhood. This contradicts membership in E. Therefore f is nonexpansive on each segment and hence on the full space. This argument does not require a nonrecurrence postulate.

## Step 2. A four-point finite-range test

For a nonexpansive return map let $d=T-I$. Pick a unit direction u and two inner labels $z_+,z_-$. Measure their offsets $b_\pm=d(z_\pm)$ and those at the outer labels $x_\pm=z_\pm\pm Ru$, where R is positive. Set $a_\pm=\|d(x_\pm)\|$, $B_\pm=\|b_\pm\|$, and $\delta=u\cdot(b_- - b_+)>0$. For n ≥ 1 the two held-out returns must satisfy

$$
u\cdot(w_n(x_-)-w_n(x_+))
\ \ge\ n\delta-\frac{n-1}{2R}
\sum_{\pm}\left(n a_\pm B_\pm-B_\pm^2\right).
$$

Only four one-lap readings enter the right side. For n ≥ 2 an upper bound D on all four offset norms allows the simpler penalty $(n-1)^2D^2/R$. Each summand obeys $naB-B^2\le(n-1)D^2$ by maximizing first over a and then B. The bound can be uninformative at small R.

**Proof.** Suppress the sign and let $v=\pm u$, $x=z+Rv$, $w_j=T^jx-x$, $b=d(z)$. Comparing $T(T^j x)$ to $Tz$ gives

$$
\|Rv+w_{j+1}-b\|^2\le\|Rv+w_j\|^2.
$$

Each step of the orbit has norm at most a by contraction, so $\|w_j\|\le ja$. Form the quantity

$$
L_j=2R\,v\cdot(w_j-jb)+\|w_j-b\|^2.
$$

Expansion gives $L_{j+1}\le L_j+2jaB-B^2$ with $L_0=B^2$. Therefore $L_n\le(n-1)(naB-B^2)$. Drop the squared norm and combine both signs. [Lean](Work.lean) checks the projected scalar step, induction, dropping the square, combination and the unbounded-radius implication. Vector expansion, Cauchy–Schwarz and channel regularity are supplied in this argument.

## Step 3. Global identity and network result

When $\Delta_1$ is finite every offset is bounded by $\|d(0)\|+\Delta_1$. At fixed n take R arbitrarily large. Choose the inner labels arbitrarily close to realizing the one-lap diameter and orient u along their offset difference. The finite bound implies $\Delta_n\ge n\Delta_1$. Summing n one-step differences gives the reverse inequality. Thus

$$
\boxed{\Delta_n=n\Delta_1.}
$$

There is an independent route through [Bauschke and Moursi, Proposition 3.4](https://cmps-people.ok.ubc.ca/bauschke/Research/125.pdf). Apply their closure-of-displacement-range formula to the averaged map $S_\epsilon=\epsilon I+(1-\epsilon)T$. The diameter of a sum of n identical bounded sets is n times the diameter, with closure immaterial. Uniformly $\|S_\epsilon^n x-T^n x\|\le n\epsilon\sup\|d\|$ by iteration. Pass to zero ε. The global identity is thus also a corollary of existing mathematics. The finite four-point estimate is the useful experimental version.

A stable loop has constant d. Even finiteness of $\Delta_1$ follows from finite spreads on two consecutive late laps, by $\|Tx-x\|\le\|x-T^n x\|+\|T^{n+1}x-x\|$. A subsequence alone fails for a reflection whose even powers are identity.

Every edge lies on a loop. Since the output of the loop is a translation, no edge can strictly decrease any distance between launch labels at the start of that edge. Start the same loop just after that edge to see that the edge is onto. Each map is therefore an affine isometry by midpoint preservation and continuity. Equivalently, after subtracting its value at zero it preserves all inner products by polarization, so additivity follows by testing against the full range. Dimensions agree. Write $f_{ij}(x)=L_{ij}x+b_{ij}$. Linear parts around a closed path multiply to identity. Any two paths with common endpoints have identical linear parts by appending one return path and cancelling it. Choosing a root gives one consistent translation action on every calibrated family,

$$
f_{ij}(x+h)=f_{ij}(x)+L_{ij}h.
$$

A loop may still have nonzero offset. This identifies differences, with no canonical common origin, proper-time unit, observer or arrow. Even a purely classical family of displaced normal distributions with the same variance and lossless shifts realizes the principle. The proof neither selects complex numbers nor derives the dimension. The native inner products and large-domain stability are substantive costs. A finite contact network with a fixed field of view cannot certify the global premise.
