# Independent audit · Which correlations make a geometry?

I received the [gate](gate.md) before seeing the lead calculations. Here each layer is an ordinal opportunity in the model. A common opportunity index is an input even when no duration has been assigned. [Exact checks](mathcheck.py) use rational probabilities except for the final Earth scale illustration.

## Pair fits need not define a joint device

Write $A_i$ for the set of veto parents of reader i, each parent an independent Poisson source. At equal load the measure of each set is u and $f_{ij}=|A_i\cap A_j|/u$. Pairwise joint openness is $Q_{ij}=e^{-(2-f_{ij})u}$. For three readers with overlaps p,q,z, the necessary and sufficient condition on the triple overlap t in units of u is

$$
\max(0,p+q-1,p+z-1,q+z-1)\le t\le\min(p,q,z).
$$

Indeed the pair-only masses are p−t, q−t and z−t. A singleton has the remaining mass after subtracting its two incident overlaps and restoring t. Conversely assign each nonnegative mass its own parent. The three-way open probability is $e^{-u(3-p-q-z+t)}$. A third coincidence can therefore distinguish common ancestry beyond pair data. A parent may distribute correlated instructions from the common past, with no ability to alter distant marginals by changing local readout.

At many sites this is a nonnegative linear feasibility problem on subsets. For instance $d_{ij}=1-f_{ij}$ is a nonnegative sum of binary separation matrices, since $2u d_{ij}=|A_i\triangle A_j|$. With $b=(1,1,1,-1,-1)$, each binary cut contributes $s(1-s)\le0$ to $\sum_{i<j}b_i b_j d_{ij}$, where s is the integer sum of b on one side. Set d=1 within either sign group and 1/2 across groups. Every triple extends, yet the sum is +1. Neither arbitrary pair fits nor these consistency checks select Euclidean distance. Nonmonotonicity is easy. Two far readers can reuse identical parent tags and an intermediate one can have independent parents. This has zero endpoint discrepancy even with fully private neighboring loads.

## Equal-time geometry and temporal memory

Let $X_i$ indicate a veto, $r=1-N$, $D_{ij}=X_i-X_j$. At equal load $E D_{ij}^2=2(N-Q_{ij})$. For a phase step a, the one-layer characteristic is $1-2(N-Q_{ij})(1-\cos a)$. Raising it to the number of layers needs temporal independence or a separate argument. In the frozen f=0 case the Earth-only small-angle rate is 1.32479/s. This is a variance-driven inference about a specified stochastic field.

For histories independent **between sites** and stationary with no autocovariance beyond m layers, the long-run variance per opportunity of a single veto count is at least $r(1-r)-2mr^2$, since each nonzero-lag covariance is bounded below by $-r^2$. The same fractional bound holds for differences. Reducing the asymptotic variance by 90% relative to iid at Earth load requires at least $6.48\times10^8$ lags under these assumptions. The bound concerns the second cumulant. Arbitrary non-Gaussian coherence cannot be inferred from this alone.

### A sharp three-reader echo test

For two layers with the frozen spatial product distribution in **each** layer, allow arbitrary dependence across layers. Let $V=2r(1-r)$ and $\rho_{ij}=E[D_{ij}(1)D_{ij}(2)]/V$. For $0<r\le1/2$,

$$
\frac{1}{3}\sum_{i<j}\rho_{ij}\ \ge\ -\frac12-r .
$$

For binary veto vectors a,b of Hamming weights k,l the sum of the three products is $3a\cdot b-kl$. It is zero if either vector is constant. Otherwise the minimum is −1 for equal weights and −2 for opposite weights. Thus the expected sum is at least $-P(k=1,2)-2P(k=2)=-3r(1-r)(1+2r)$, where the first probability denotes membership in the two-element set. Pair every doubleton with its complementary singleton in either orientation. Match the remaining singleton mass with distinct singletons symmetrically. Match constants to themselves. This attains the bound on every pair.

An aligned two-layer Ramsey sum and sign-reversing echo have variance in units of the iid value $2V$ given by $1+\rho_{ij}$ and $1-\rho_{ij}$. With independent blocks the best simultaneous Ramsey suppression still leaves at least $1/2-r$ on average. Its echo reaches $3/2+r$. Swapping just two readers between layers can eliminate one pair entirely. With **three** layers a cyclic permutation of the initial three-site veto pattern equalizes all integrated counts exactly. This uses a prearranged joint schedule and a block phase. Live communication within a block would require actual causal transit. Relay statistics after a successful crossing need rechecking for every such schedule.

A simultaneous-minus-one-layer delayed cross covariance of two equal readers is $Q-N^2$ under iid layers with a shared source. Uncorrelated local noise drops out. Shared jitter can give precisely this covariance, and colored jitter changes the delayed subtraction. Balanced differences cancel a common additive jitter. Blind thinning after the same stop leaves physical phases unchanged and reduces record precision. The one-layer echo and covariance are microscopic observables. At a Planck interval no feasible addressable pulse sequence has been supplied. A laboratory emulation tests only the discrete mechanism.

### Local counterexample retaining the first-order optical delay

Give each site an independent uniform seed $U_i\in[0,1)$ and a persistent local accumulator. At opportunity n veto when $\lfloor U_i+n r_i\rfloor$ increases, $r_i=1-e^{-u_i}$. Each layer has exactly the independent spatial law. One can attach zero-truncated Poisson multiplicities to vetoes if desired. Each site's count over any consecutive interval differs from its mean by less than one. For a stationary two-branch superposition with equal phase step a this bounds the magnitude of the random phase error by $2|a|$, even at unequal loads. For small a the visibility is at least $\cos(2a)$, regardless of exposure. The mean redshift survives. The rule replaces temporal independence by a local phase register, requiring a precise increment and initial seed, with no distant adaptation. Rational increments use a finite register, with a cost set by the denominator. At fixed equal-load f=0 the **same-slot** joint probability remains $N^2$.

The light test involves first passage, so slot probabilities alone would be insufficient. Consider a route visiting fresh sites, at most one move per opportunity. Suppose every $r_i≤1/5$ so any five slots contain at most one veto per site. Let T be arrival at i. Let A be the first opportunity after T with i open. Arrival at fresh j occurs at A if j is open, otherwise A+1 or A+2. Since A is independent of j, a veto at j one or two slots **after arrival** has probability exactly $r_j$. To see this, if j was closed at A there is no further veto through A+4. Otherwise arrival equals A and a veto at A+1 or A+2 already implies openness at A. This proves the same marginal needed at each step by induction, starting at an independent launch.

The sender costs an extra slot with probability $r_i$. The receiver at A costs one with probability $r_j$, plus another if the sender is closed at A+1, an event of joint probability $r_i r_j$ since a sender veto at T+2 implies openness at T+1. Hence the exact expected attempts on edge ij are $(1+r_i)(1+r_j)$, versus $1/[(1-r_i)(1-r_j)]$ for independent layers. They agree to first order, preserving the same linear light-delay coefficient. At equal load their difference is $2r^2+O(r^3)$ in magnitude. This is a prospective precision discriminator. The proof applies to simple routes or independent outward and return legs. Immediate retracing of a prepared tape, time-dependent loads and a dynamical gravitational source need more analysis.

The counterexample preserves the local geometry to first order while changing the Ramsey prediction. It does not derive the clock register, lattice, force coupling or the field equations. One possible test on a controllable device is to randomize the local register seeds midway at fixed total count. Independent layers are unchanged, while the accumulated discrepancy bound of a continuous tape now applies separately to each part. Repeated resets at every contact restore iid noise. Such a reset changes the dynamics and has to be distinguished from erasing observational tags.
