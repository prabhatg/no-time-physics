# A sharp finite inequality from sign couplings

## Scope

One open slot has three independent fair binary choices $U_A,U_B,U_C$ and an exclusive incoming flag $a\in\{0,A,B,C\}$. Here 0 means a registered empty pattern. Each site sees only its own incoming bit. At each of three sites allow an arbitrary stochastic map from its N incoming bits to its N outgoing bits. The resulting contraction must have total probability one. Closing any subset with such maps restricted to those slots must leave every entry of the retained kernel unchanged. The setting and flag roles matter. Sequential repeated use with prescribed scheduling is a weaker premise.

Take the score in a uniformly chosen slot. Condition on a nonuniform word and win if a flag belongs to one of the two majority sites. Let e be the average probability of 0 before conditioning. For the masked version use $U_i=x_i\oplus r_j\oplus r_k$ with independent fair open references and settings. The [earlier projection](../LAW-0473/proof.md) averages over the local relabelings that leave U unchanged. Every character used below has even weight per slot so the private-reference obstruction disappears. The upper bound holds with private or pre-clamped references. Use the clamped case for the causal interpretation.

A causal strategy with incoming flags has ceiling 2/3. If the first site raises its flag, four mixed words win. Otherwise fix its choice. The next site and its incoming flag are now determined for a deterministic strategy. If raised, it wins on at most two of three remaining words. If absent, the last site can win only if the first two choices differ, also at most twice. Sum over both slices and mix over seeds. This argument includes adaptive ordering. Delayed outputs invalidate it.

## Step 1. Remove irrelevant directions

Average over slots, parties and simultaneous complementation of all three settings independently in each slot. These relabelings preserve the score, e, closures and positivity. The only nonconstant characters left are $t_i=(-1)^{U_j+U_k}$. The four possible sign triples have product +1. Write $v_i=e_i-e_0$ in the flag basis.

Closing a single slot forces a coefficient at frequency $t_i$ to be proportional to $v_i$ there, at every fixed value of the other coordinates. Indeed, perturb both partners' uniform responses by their outgoing signs times arbitrary functions of their incoming flag bits. The coefficient of the two perturbations must vanish. On the exclusive alphabet these functions test the constant and the two partners' indicators. Their orthogonal direction is exactly $v_i$. Two different character types anywhere in one term activate all three sites. Independent perturbations using the corresponding outgoing column characters now test every incoming pattern by joint normalization, so that term vanishes. This is where arbitrary joint control enters. In fact full normalization plus removal of each individual slot suffices for this upper argument.

Consequently the averaged table has the form

$$
 W(a|U)=c(a)+\sum_{i}\sum_{\varnothing\ne S\subseteq[N]}
 b_{i,S}(a_{\bar S})\prod_{s\in S} v_i(a_s)t_i(U_s).
$$

For each i and slot s the sum of its singleton coefficients over the exterior pattern is the same number $\beta$. The marginal probabilities are $Q_i=(1-e)/3+\beta t_i$. Hence

$$
 p=\frac{2(1-e)}3-2\beta,\qquad e+\beta\ge0,\qquad (1-e)/3+\beta\ge0 .
$$

The last two inequalities are positivity of an empty return on mixed words and a particular flag on uniform words.

## Step 2. Price each output row

Give each fixed pattern word with z empty positions total weight $B_z=N+(2N-3)z$. We construct a nonnegative distribution of that mass over settings. Its only role is to weight the inequalities $W(a|U)\ge0$. These weights have no interpretation as the source or as a prior.

At a flag i only its own sign $h_i=t_i$ matters. At a zero all three signs $h_i=-t_i$ matter. Thus at each zero either none or exactly two h signs must be positive. Every such choice is realizable. At a flag site fill in the other two t signs arbitrarily subject to product +1.

For each fixed color i the required marginal law has two parts, with $L=2(N-1)$.

* With mass $N-z$ use the default signs, positive at flags i and negative at zeros.
* With mass $Lz$ choose one of the z zeros uniformly as a root and reverse its default sign. On the other relevant coordinates let the product of the sign multipliers on any k distinct positions have mean $d_k$, independent of the particular flags or zeros. We need $d_0=1$.

The hard part is coupling all three laws at the zeros. Two constructions follow. Neither treats all three signs as independent.

### Construction A · pair counts

Here $d_k=1/3$ for $k>0$. In the rooted law use one shared coin per color. With probability 1/3 retain all nonroot defaults, otherwise draw all nonroot signs independently fair. Thus the number of positive zeros has law

$$ R_z=\tfrac13\delta_1+\tfrac23[1+\operatorname{Bin}(z-1,1/2)]. $$

At z=0 just use defaults. Otherwise give mass $3(N-z)$ to a random permutation of $(0,r,r)$ with $r\sim R_z$. Give the remaining $2N(z-1)$ to a random permutation of $(1,s,s+1)$ with $s=1+\operatorname{Bin}(z-2,1/2)$, omitting this term at z=1. Its coordinate law is $R_z$ by one extra fair Bernoulli draw. Thus each color gets the required masses $N-z$ and $2(N-1)z$.

For $(0,r,r)$ use r copies of a single pair. For $(1,s,s+1)$ use one pair linking the first and third colors and s pairs linking the second and third. Leave other zeros all negative and shuffle the z positions uniformly. Given a color's count r, its positive set is uniform. Complete the flag signs conditional on that set. At r=0 take defaults. At r=1 use all defaults on flags with probability $(1/3)/R_z(1)$, otherwise fair independent signs. At larger r use fair signs. This reproduces exactly the joint marginal on the zeros and flags needed for each i.

### Construction B · local flips

The independent mathematical reviewer found a different coupling, with $d_k=3^{-k}$. At z=0 only defaults occur. At z=1 choose two colors uniformly to be rooted and leave the third in default. Since $B_1=3(N-1)$, this gives the desired masses. The zero-mass case N=z=1 requires no draw.

For $z\ge2$ use all defaults with mass $N-z$. For the remaining mass $Lz$ choose two distinct zeros uniformly. Use two different pairs sharing one uniformly chosen color, in random order. Each color sees the two patterns of one flip and the pattern of two flips with probabilities 1/3 each. Equivalently it sees a uniform forced root in the pair and an independent flip with probability 1/3 on the other position. On every remaining zero independently choose no pair with probability 1/2, otherwise a uniform pair. Flip each flag sign independently with probability 1/3. For each color the root is uniform over all z and all other relevant signs flip independently with probability 1/3.

## Step 3. Verify every coefficient

Fix i, a support of size s and **each individual exterior word** with $z_0$ zeros. Inside the support only i and 0 contribute. With l zeros there are $\binom{s}{l}$ assignments. For $s\ge1$ their individual weighted moments are

$$
 (-1)^l\left[N-z_0-l+L\left(z_0d_s-l d_{s-1}\right)\right].
$$

The root can be outside in $z_0$ ways or inside in l ways. Inside it reverses a sign. The bracket is affine in l. Its alternating binomial sum vanishes for every $s\ge2$, and at one it equals $1+L=2N-1$. Equivalently this is a finite difference of an affine function. The cancellation is independent of the other letters in the exterior word. Merely summing over exterior flags first would lose columns and would be insufficient.

Since $\sum c=1$ and $\sum zc=Ne$, contracting the nonnegative rows gives

$$
 0\le N+(2N-3)Ne+3N(2N-1)\beta.
$$

Combine with Step 1. The resulting bound is

$$
 p\le\min\left\{\frac{2(1+2e)}3,\quad
 \frac23+\frac{2(1-2e)}{3(2N-1)},\quad
 \frac{4(1-e)}3\right\}.
$$

[Lean](Work.lean) proves affine cancellation for arbitrary support and the scalar inference from a positive row identity. [Construction A](dual.py) checks the full columns by exact Krawtchouk moments through 12. For j negatives among n signs a fixed k-subset average is the coefficient of degree k in $(1-x)^j(1+x)^{n-j}$ divided by $\binom nk$. [Construction B](second.py) checks the local coupling and the other moment formula separately. The joint-law construction and Fourier reduction above are paper arguments.

## Step 4. Attain the entire boundary

Connect the following four points in order by randomizing over whole blocks before any choices.

|Source|e|p|
|---|---:|---:|
|Uniform nonempty flags drawn in advance|0|2/3|
|One exceptional position chosen uniformly, all other flags uniform nonempty|$1/(4N)$|$2/3+1/(3N)$|
|One listener chosen uniformly for the block, raises iff partners differ|1/2|2/3|
|Always empty|1|0|

The exceptional position returns 0 on uniform words and a uniformly chosen majority site otherwise. Its kernel is $e_0+\sum_i v_i(1-t_i)/4$. On contracting arbitrary local maps, first sum over i's own choice in its correction. The parity ignores that choice and the two entries of $v_i$ cancel. Conditioning on all constant flags reduces the grouped response to a single ordinary stochastic map at each site. The listener uses one common order. Thus each source respects arbitrary subset removal, including at clamped references. The [construction in LAW-0473](../LAW-0473/finite.md) gives further detail.

The exceptional weight on the left segment is $4Ne$. In the middle it is $2N(1-2e)/(2N-1)$. On the right the listener weight is $2(1-e)$. All three achieve the corresponding upper planes. The generalized open calibration has each flag mean $(1-e)/3$ and matching two-party records after masking. For fixed $e=1/4$ the original match is exact. Neither the optimal full table nor a physical realization is unique.
