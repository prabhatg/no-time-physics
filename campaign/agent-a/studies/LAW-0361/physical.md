# Can one local carrier encounter the whole diamond?

[Plan](physicalplan.md) · [Calculation](physical.py) · [Outputs](physical.log)

The physical audit was given the proposed four-rail collision and the target signs and values from [0360](../LAW-0360/clocks.md). It uses an independent transfer calculation and no other evaluator. **The rail dynamics can be local at a collector. Direct serial interaction with every event in a four-dimensional diamond is untenable.** This distinction matters if the rail is supposed to represent a physical wave.

## A causal-chain bound

Assume a flat 3+1 diamond of duration T and a homogeneous Poisson process of mean μ. Take light speed one. Any unbranched forward causal trajectory meeting n point events must visit them in chain order. Write $A_n$ for the expected number of n-element chains with the orientation fixed by time. In backward radial null coordinates $0<u<v<T$ from the upper tip, the measure after angular integration is $\pi(v-u)^2\,du\,dv/2$. A first mark at u,v leaves future volume fraction $(uv/T^2)^2$. By the Poisson factorial moment formula (or by integrating n independent positions with weight $\mu^n$), one obtains
$$
 A_0=1,\qquad A_n/A_{n-1}=
 \mu\int_0^1\int_0^v 12(v-u)^2(uv)^{2n-2}\,du\,dv
 ={24\mu\over 4n(2n-1)(2n)(2n+1)} .
$$
For example, two random points have probability .1 of comparability. Having *all* marks form one chain has probability $e^{-\mu}\sum_{n\ge0} A_n$, since no extra mark may be present. This includes empty preparations. At μ=64 the probability is **6.74118 × 10⁻²⁶**. Even an omniscient route planner has mean length at most $\sum_{n\ge1}\min(1,A_n)<5.07020$ by the union bound. The recurrence ratio decreases and is below .001 after term 60 with that term smaller than $10^{-60}$. These are analytic bounds evaluated numerically. A preassigned zero-width worldline has zero four-volume. A finite tube needs its own interior communication rule.

This argument does not rule out a tensor network of many carriers, a distributed field, a nonlocal update, or an engineered timelike Poisson drive. It invalidates a literal identification of a single serial path with a whole diamond.

## A retarded repair and its price

Give each point an emitter which immediately sends a null pulse inward to the center. Under the imposed geometry its arrival time is $v=t+r$. The fraction arriving by $xT$ is $x^4$, since the relevant subdiamond has this volume fraction. At the receiver a detected arrival triggers *both* devices. No receiver counter is read, and no trigger can depend on a mark outside the receiver's past. All updates use the same transfer so their order is immaterial. This implements a retarded collection of influences. The emitter field, pointing, interaction, trigger energy, center, synchronization and capture efficiency all need a physical origin. No such coupling to an actual spacetime event has been derived.

Allow B equal clock bins and a gate firing once per occupied bin. A bin with several arrivals drops the extra updates, with probability of firing $p_j=1-\exp[-64((j/B)^4-((j-1)/B)^4)]$. Include all preparations and retain the vacuum outcome. Write $D=(1-\epsilon)I+\epsilon S$ for the rail transmission and $z=\exp(i\phi)$. Then the expected joint transmission is
$$
 M(z,D)=\prod_j [(1-p_j)I+p_j zD].
$$
The clock mean is $M(z,I)_{00}$ and the signed meter mean is $c^t M(1,D)e_0$ for unit-normalized c. The imaginary joint score divides $c^t M(z,D)e_0$ by both means and takes the imaginary part. Bare clock phase is recentered at the actual marginal. The ideal product limit is $\exp[64(zD-I)]$. The code also evaluates direct Poisson sums and computes the product with a cubic polynomial in the shift using $S^4=0$. It checks a direct matrix product at B=64.

|Bins|Mean updates|Imaginary at ¼|Imaginary at 1|Largest relative signed-mean error|Both tests|
|---:|---:|---:|---:|---:|---|
|64|28.086|−.097830|+.004216|115.29%|Fail|
|1,024|59.683|+.067275|−.099835|21.88%|Fail|
|16,384|63.715|+.068103|−.148356|1.45%|Fail|
|262,144|63.982|+.068168|−.152327|.091%|Pass|
|Ideal|64|+.068172|−.152597|0|Pass|

The held tolerance is .005 absolute for each joint signal and 1% relative for both meter means. At the coarsest setting, even the signs reverse and the first meter denominator is small. At 16,384 bins the joint readings alone would pass. This grid is not a minimal bin count. Statistical uncertainty, unknown jitter and loss would consume additional error allowance.

**Energy and latency.** Contractivity follows from $\|S\|\le1$ and convexity. For equal-energy modes a lossless dilation can direct precisely the missing excitation probability to initially empty outgoing modes. It conserves bare rail energy if all outputs count. Clock phase rotations commute with a diagonal free clock Hamiltonian. This does not pay for incoming triggers, resets, references, time-dependent switching or support recoil. The last bin can be processed and read only after it closes, with a further gate and propagation delay. No finite latency was granted inside the original diamond at its upper tip.

For scale, suppose each arriving signal is one independently prepared positive-energy packet whose translation by $T/B$ must be perfectly distinguishable from itself with no additional time label. Orthogonality requires $\langle e^{-iET/(B\hbar)}\rangle=0$. The inequality $1-\cos x\le |x|$ implies $\langle E\rangle T\ge B\hbar$ per pulse. At 262,144 bins that is a mean payload of at least $16{,}777{,}216\hbar/T$ per preparation for 64 expected signals. This elementary necessary condition is an additional benchmark, not the cost of every collector. Imperfect resolution, preexisting labels or local distributed resources change it. Any gravitational stress calculation must include whatever actually carries the signal, including emissions whose triggers were discarded.

## A matched rival

An engineered source in the common past prepares two packet trains. For one uniform U choose totals by quantiles of Poisson(64) at U and $1-U$. Conditional on each total, draw times independently from the same $x^4$ distribution. Each train alone has the full original arrival law, including time-resolved records and all finite-bin occupancies. Its mean packet energy is the same. A duplicated train, independent trains and the antithetic pair cost different initial correlations. They can all use two receiver lines and the same marginal energy budgets. In the ideal limit their joint values are

|Source|¼|1|
|---|---:|---:|
|Duplicate|+.068172|−.152597|
|Independent|0|0|
|Antithetic|−.068336|+.152107|

The calculation intersects Poisson quantile intervals and checks both marginal distributions. A fixed, independently verified common physical trigger excludes the antithetic rival. A packet coincidence monitor upstream would test this premise. The duplicate classical drive still reproduces the entire proposed score. Neither clock duration nor spatial scale has been generated by this apparatus. The prescribed map uses a center, light cone, reference interval, calibrated bin gate and an ordinary metric compatible with the records.
