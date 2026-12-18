# Can a different memory rescue the growth law?

[Initial prediction](forecast.md) · [Phase extension](extension.md) · [Interval attack](attack.md) · [Exact results](overlap.log) · [Independent interval checks](interval.log) · [Epochs](epochs.log)

## Closing with the history and its conjugate

Let L count covers, I incomparable pairs. A history ending at P carries $a=p^Lq^I$ with $p=(1+i)/2,q=1-p$. The coefficient of a new past ideal S is $p^{|\max S|}q^{|P\setminus S|}$. To see normalization, sum Bernoulli monomials over subsets of P with downward closure S. Maxima must be chosen, the complement excluded and other choices sum to one. This polynomial proof includes complex p.

Use the weighted closing vector $(a,\bar a)/\sqrt2$, equivalently $(\Re a,\Im a)$. Dividing by a yields a unit complex record vector. Summing children returns the parent vector before normalization. All 318 classes through the six-point endpoint remain possible there, 101 with two labs. Neither this vector identity nor positivity of the Gram makes the class alternatives mutually exclusive.

For event sum z, diagonal weight is $|z|^2$ and cross with the complement is $\Re z-|z|^2$. Unequal mixture α of the two coordinates adds an imaginary cross of magnitude $|2\alpha-1|\,|\Im z|$. At finite depth z is dyadic Gaussian. Zero real cross puts $2z-1$ on the unit circle. Clearing a minimal denominator $2^m$ gives $a^2+b^2=4^m$. Squares modulo four force both even if m>0. Thus the only possibilities are ±1 and ±i on that circle. All nontrivial decoherent bits are fair, use the same two directions and require equal weights. Many partitions need not mean many independent bits. In fact [the exhaustive partitions](overlap.log) at four have 278 nontrivial successes modulo complementation, all fair.

The isolated edge event at three has $z=3(1-i)/4$, diagonal 9/8 and cross −3/8. The diagonal alone rules out a binary probability for every unit closing vector common to its three histories at these amplitudes. Mask 86 has eight histories of amplitude $-i/32$, diagonal 1/16 and cross −1/16. A single fair prefix at two loses joint decoherence when refined by the isolated edge, whose two groups have cross 1/4. Two separated pairs in a fixed disjoint union after removing the common $q^4$ factor give the pp versus qq cross −1/4. The real plane can contain at most two nonzero orthogonal branches. Among four normalized real directions two have absolute overlap at least $1/\sqrt2$, by spacing on the projective semicircle.

For CHSH with orthogonal joint outcomes and **the same marginal vectors** across remote settings, a nondeterministic context has at most two branches. If all marginals are nondeterministic, outcomes agree or oppose perfectly in each context. Transporting the same two distinct marginal vectors around the square requires an even number of flips, giving $|S|\le2$. With one deterministic marginal a local joint law follows by coupling the other party's two responses conditionally on the remaining setting's outcome on the first side. Equality of marginal probabilities alone allows a PR box. This is a real two-mode result, not a bound for all stem instruments.

## All-depth restriction for stationary commuting phase marks

**Analytic proof with exact incidence tests through six.** Allow one shared draw of arbitrarily correlated unit phases b for every cover, c for every incomparable pair, and $d_J$ for each nonempty open interval type J. Multiply the corresponding factors over pairs. The expectation of conjugate products is a unit Gram. Keep percolation U fixed. The draw and assignments are stationary and pair factors commute.

1. For $z=pb+qc$, the one-point source and the two-point antichain columns have norms squared $E|z|^2$ and $E|z|^4$. Isometry makes both one, hence $|z|=1$ almost surely. Rephase all factors by $z^{-1}$. This multiplies every vector at a depth by the same sample phase and preserves the same-depth Gram. The modulus condition gives $b/c=\epsilon=\pm1$. After rephasing the choices are $(1,1),(-i,i)$. Write $p'=pb=P+i\epsilon y$, $q'=qc=1-p'$, $P=y=1/2$.
2. The antichain now has unchanged column. The chain's multiplier is $q'+p'd$ for $d=d_{\bullet}=x+iv$. Its squared norm minus one is $-2\epsilon y v$. Thus $E\epsilon v=0$. The cross difference is $E[\epsilon p'(d-1)]$. Its imaginary part gives $y E(x-1)+P E\epsilon v=0$. Since $x\le1$, d=1 almost surely.
3. Suppose all shorter marks are one and $m=|J|\ge2$. A mark first appears on a parent consisting of a bottom below J when the next birth is above everything. No other child of this parent can introduce a size-m interval. Its deviation is the parent phase times $(p')^{|\max J|}(d_J-1)$. Two reference parents at size m+1 have no global bottom, the antichain and one edge plus isolates. Their unchanged phases have ratio ε, so span all functions of ε on its support. Cross isometry forces $E[d_J\mid\epsilon]=1$ since the other factors are nonzero functions of ε. Hence $d_J=1$. There are only countably many finite types.

Thus the rank is at most two at every depth and the two components are exactly the constant and conjugate modes after rephasing. In the mod-four character family only j=0,3 survive. A weak phase rotation cannot add a third independent record in this model. [Incidence and character test](interval.py) checks first appearances and also supplies a complex rank-three counterexample through three **outside** this class. Nothing proves extension of that counterexample. Neither noncommuting memory nor general varying Grams were excluded.

## Higher rank and a universal obstruction with a restricted readout

Change the dynamics. Use polynomial $p(z)=(1+z)/2$ and $a_P(z)=p(z)^L(1-p(z))^I$. Use either the full unit circle with Fourier inner product or real p uniform on [0,1]. Normalize each vector by its norm and use norm ratios as growth coefficients. Descent follows pointwise. Exact coefficient and monomial-integral calculations give ranks 4,7,11,16 at n=3…6 for both. The circle has 43 proper binary partitions at four. Its isolated edge and mask crosses are −3/16 and −45/4096. The real ensemble has positive amplitudes on the interior, so no nonempty split can decohere. One shared parameter also generally correlates independent components through common moments, for example $\int p^2=1/3\ne1/4$ under the real law. Adding a real p=1/2 component of weight 1024/1151 to the plane **after targeting the mask** gives mask weight 8/1151 with zero cross but triple cross 1539/9208. That is one fitted cancellation.

For any two distinct equal-size prefixes take their disjoint union, first growing one component or the other. With full support, both end at the same unlabelled order. For equal nonzero history amplitudes per final class, restricting a past bit and its opposite to that common final class yields collinear nonzero vectors. Contributions of identical phase cannot cancel. This excludes a perfect detector for the past bit on every fine history or joint decoherence with every final-class test. It does **not** erase the original coarse inner product. Such a final-class refinement may itself be unavailable.

## A construction that really retains bits

Fix b and impose that each new block lies above the entire previous block. Give each terminal order Q a separate orthogonal coordinate, with amplitude $a_Q$ per history using either phase p or real 1/2. For each prefix sum the vectors of all completions, normalize and use successive norm ratios. Every child sum equals its parent. Tensor the completed block register with the next. Each block boundary is an intrinsic cut of the ordinal sum once b is supplied. For b=3 exact enumeration checks two successive blocks, 25 classes and product weights. This is a horizon-dependent construction using completion counts, a restriction on cross-block orders and growing memory.

| b, phase rule | Comparable fraction | One-edge triples | Two labs |
|---|---:|---:|---:|
|3|19/42|9/14|0|
|4|541/1152|59/128|3/64|
|5|29447/61520|26309/61520|1149/6152|
|6|3029831/6186570|821381/2062190|153643/412438|

At five all 63 final orders are readable. Mask 86 has probability 8/769, versus 32/13243 with the real rule. The phase register has 5.240214 bits of Shannon entropy per block. No physical work reservoir or erasure temperature follows. With h equal blocks the one-edge rate is multiplied by $h\binom b3/\binom{hb}3$, and the incomparable fraction by $h\binom b2/\binom{hb}2$. Both vanish. The clock counts imposed blocks and cannot yield a scale-free late spatial distribution or a Bell source.
