# Which interval does the observer sample?

An event has nonnegative counts k, depth $s=\sum_i k_i$ and embedding $x=\sum_i k_i t_i$. For an increment d let s now denote its depth difference. Exactly

$$
\|x(d)\|^2=(4\sum d_i^2-s^2)/3,\quad d_i=(s+3t_i\cdot x)/4.
$$

The following comparisons use identical sites. They use **different criteria for a relation**, which is the crucial issue in applying Agent B's gate.

## Actual dependency order

The creation law is the product order $d_i\ge0$. All maximal chains between comparable sites take the same number of covers. The balanced interval to $(r,r,r,r)$ is a product of four integer chains. Two sites sampled independently with replacement are comparable, counting equality, with probability

$$
p_r=2\left(\frac{r+2}{2r+2}\right)^4-\frac1{(r+1)^4}\longrightarrow1/8 .
$$

The order itself is invariant under the local payload phases. Removing an explicit classical rail changes what can be read from a relation, without changing the order in which cells are built. Every elementary link allows a nonzero local intervention. Their transitive closure gives the structural order. Individual long-distance response probabilities need not follow from taking that closure.

## Effective order for unassisted bulk waves

Use the **limiting** arrival criterion from the [passive calculation](front.md), $\|x(d)\|\le s/3$ with $s\ge0$, or $3\sum d_i^2\le s^2$ exactly. This is a subset of the product order by the inversion formula above. It is a consequence of coarse resolution, available wave packets, an empty medium and subexponential trial budgets. We do not identify it with strict causal support.

Intersecting past and future in this latter order gives a round double cone inside the same box. Counting measure rescaled on the integer lattice converges to uniform volume because the map $(s,x)$ is linear invertible with constant Jacobian, and the pair-order boundary has zero volume. The same statement holds for any fixed timelike separation when the whole interval lies inside the bulk and the scale tends to infinity. Round cone and volume are invariant under the continuous Lorentz group of this effective metric. This gives Lorentz-invariant continuum **uniform-sample interval statistics** in the passive comparison. It does not yield a boost-invariant microscopic point process or a transformation law for all detectors. The underlying count frame, Doppler response of clocks and material preparation are not removed by that limit.

For total spacetime dimension D the comparability fraction of two independent uniform points in a Minkowski diamond is
$\Gamma(D+1)\Gamma(D/2)/(2\Gamma(3D/2))$. This follows by integrating the volume of the future subdiamond of each first point and doubling. With unit height and speed, the subdiamond volume relative to the full one is $[(1-t)^2-r^2]^{D/2}$ for $r\le\min(t,1-t)$. The values for D = 3, 4, 5 are .2285714, .1000000, .0426240. The layer transfer dimension remains three under either choice. In particular the 0431 ball gives 2.99894336 at R = 1,024. We did not refit the seed.

## Finite checks

[Independent pair sampler](interval.py) · [All estimates](interval.log). Draw both endpoints uniformly in the integer box and, for the second ensemble, reject sites outside the double cone before forming independent pairs. Each row uses 160,000 pairs per ensemble. Brackets are pointwise Wilson 95% intervals for the corresponding **finite** probabilities. No confidence interval is assigned to the analytic limit.

|r|Product order exact|Product sampled|Effective sampled|
|---:|---:|---:|---:|
|4|.257600|.257925 [.255787,.260075]|.157700 [.155922,.159494]|
|16|.157098|.156738 [.154964,.158528]|.096731 [.095293,.098189]|
|64|.132872|.132950 [.131295,.134622]|.099394 [.097937,.100869]|
|256|.126957|.128350 [.126720,.129998]|.100013 [.098552,.101492]|
|1024|.125489|.125681 [.124066,.127314]|.098388 [.096938,.099857]|

The largest row narrowly misses .1 in the restricted sample. We retained it. A follow-up with a different seed, added after seeing that result, found 79,900 of 800,000 or .099875 [.099220,.100534]. At r = 8 enumeration over all 1,593 restricted sites gives .10025855, an early near-match that does not guarantee monotone convergence. The limit rests on the volume argument. The difference from dimensions three and five is large compared with sampling error.

For 2,500 independent pairs under the ideal continuous .1 null, 286 or more comparable pairs give size .00994650 and power .95012323 at .125. This test distinguishes the two specified orders with known sampling rules. It cannot distinguish a graph from a fixed metric running an identical graph. Do not treat all pair comparisons in a single finite sample as independent binomial trials.

## Gate and clocks

The stricter question is whether the effective order is enforced by **all** available interventions. An unassisted two-step pulse already crosses it. The [interacting relay](relay.md) keeps a finite contrast at arbitrarily large separations for special preparations, so raising the detection threshold does not fix universality. Complete route measurement instead loses ballistic transport. The value .1 and the 1/3 cone therefore cannot be credited to the entire event process.

Depth remains a monotone count, with a zero-momentum relative beat of two steps in the coherent reflection experiment. The relay consumes a prepared resource per tick at saturation. Neither supplies a second or a universal proper-time response. A radar convention tied to the small-momentum wave and one tied to prepared extremal relays need not give the same distance. No operational identification of a universal light clock follows.
