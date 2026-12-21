# Which fluctuation histories can come from a single source?

[Design](protocol.md) · [Intervals](bridge.log) · [Estimator](bridge.py) · [Finite controls](overlap.py) · [Lean](Work.lean) · [Parent](../LAW-0377/sky.md)

**The rare jumps in inverse volume used in LAW-0377 cannot be the readout of a cyclically symmetric additive source on physical thirds. A different rare process in physical volume passes.** The distinction is experimentally meaningful because a second moment cannot tell them apart. Neither stochastic description by itself pays the energy bill in [the gravitational comparison](current.md).

## A law for three observations

Choose a finite parent region of volume one in normalized units. Each event transfers a signed amount from one ledger to another. For each subset read the sum in the first ledger. This common random measure S is additive on disjoint regions. Simultaneous readers can copy an event ID. They do not each receive the conserved quantity. Conservation of the two ledgers is weaker than local conservation of a Lorentzian stress tensor.

Condition on the parent total. Suppose three equal-volume disjoint parts of a nested sequence give integrated records X,Y,Z with cyclically invariant conditional law. This follows from homogeneous independent increments but is a weaker assumption. Spatial evolution or selection can violate it. Define
$$U=X-Y,\quad V=X+Y-2Z,\quad Q=U^4-U^2V^2.$$
On rotating the three cells, $(U,V)\mapsto((V-U)/2,-(3U+V)/2)$. Summing Q over the three rotations gives zero for every triple. With finite fourth moments,

$$
E[UV]=0,\quad E[V^2]=3E[U^2],\quad
E[U^4]=E[U^2V^2]=E[V^4]/9.
$$

A common additive offset disappears, and a common gain multiplies Q by its fourth power. These are necessary symmetry tests. They cannot establish independence, exact conservation or full permutation symmetry. The signed cubic in [the optical test](optical.md) changes under a reflection that Q can miss. Never average over cyclic relabellings as a test of the identity. Doing so enforces it algebraically.

For nested regions occupying fractions $1,2/3,1/3$, measure the deviation of the average density from the parent average. In $q=1/f-1$ the first increment is $G=V/2$ across length 1/2 and the next is $H=3U/2$ across length 3/2. Thus
$$E[H^4]=9E[H^2G^2]=9E[G^4].$$
The normalized covariance of both parent rivals at any points is $\min(q_i,q_j)$. Independent increments therefore require $E[H^4]=27/4$. The symmetric jump law with rate λ and jumps $\pm1/\sqrt\lambda$ in q instead adds $3/(2\lambda)$, exactly **15000** at .0001. The failure holds at every finite rate.

Even without fourth moments, test $\cos(2\pi\sqrt\lambda H)$. Its expectation is one. For the rotated $H'=(3G-H)/2$ the expectation is $e^{-4\lambda}$ because every jump changes the sign. This gives a total variation distance of at least .00019996 at the parent rate, though rare events require many samples. More generally, independent U,V would imply independence of the two rotated linear forms. The [Darmois–Skitovich theorem](https://mason.gmu.edu/~jgentle/books/MathStat.pdf) forces Gaussian variables or degeneracy. The theorem is classical. The application to this specific volume inversion uses the rotation above.

## A stronger test across endpoints

Let X and Y here be iid increments over equal physical halves, finite variance $v$, and let $T=X+Y$. Symmetry gives zero conditional mean of $X-Y$. Suppose the conditional variance is $2v$ at almost every endpoint. Write $\phi(t)=E e^{itX}$. Multiplying the conditional second moment by $e^{itT}$ and averaging gives
$$2[(\phi')^2-\phi\phi'']=2v\phi^2.$$
Near zero, $(\phi'/\phi)'=-v$. With the initial value $\phi(0)=1$ the unique solution is the Gaussian characteristic function. By continuity the nonzero component containing zero cannot terminate at a finite t, so the result is global. A Gaussian pair satisfies this condition. This is a classical [conditional variance characterization](https://www.dss.uniroma1.it/RePec/mtn/articoli/2006-2-1.pdf). It uses neither a density at every point nor independent increments in q. Testing only one endpoint is insufficient.

## Constructive alternative and the cost of conditioning

Take two independent homogeneous Poisson populations, rate r=.1 **each over the whole reference region**, and opposite signs of fixed jump size J. Pin the integrated residual to zero. A positive present density .7 was supplied separately. A pure jump process without that background generally cannot land on .7. On the pin both counts equal K with
$$P(K=k\mid\mathrm{pin})=\frac{r^{2k}}{(k!)^2 S},\qquad S=\sum_{j\ge0}\frac{r^{2j}}{(j!)^2}.$$
The endpoint probability is $e^{-2r}S=.826939$, mean pairs $m=.00995033$. Event positions remain independent uniform draws conditional on counts. For two regions with fractions f,g and intersection h, the conditional integrated covariance is $2mJ^2(h-fg)$. Use $J=A/\sqrt{2m}$, or 7.08869 A, to obtain density covariance $A^2[h/(fg)-1]$. For nested regions this is the earlier covariance in q. The construction consistently supplies *all* regions of that parent, including the [three-reader experiment](order.md). Its disjoint increments are independent before selection.

This price matters. The unconditioned integrated variance is $r/m=10.0499$ times the target at unit volume. Pinning a different parent with the same physical intensity changes the retention factor $m/r$ from .09950 to .19610 at twice the volume. The model does not preserve the same calibration at all endpoints. Pinning zero is conditioning, not a signal to the past.

## Six DESI windows

Use [DESI DR2 II, Table 4](https://arxiv.org/html/2503.14738v2) and the [six radial rows](bao.dat) of LAW-0377. Use their ±3 marginal standard errors, free common ruler $k=c/(H_0r_d)$ and the unchanged parent flat .30/.70 profile. As in [the parent](../LAW-0377/sky.md) evaluate past volumes by outward Darboux sums, now 32768 cells. Set $f_i=V_i/V_0$ and $E_i^2=.3(1+z_i)^3+.7+J n_i/f_i$, where $n_i$ is the signed integer count. A history passes if all six squared values are positive and one k fits all six $k/E_i$ windows. The denominator is every pinned history. Negative values fail. No requirement between the six nodes. This is a reference-geometry diagnostic, not a joint likelihood, measurement of Λ or self-consistent cosmology.

For both signed weights C=1 and 4 in LAW-0377, A is about 879 or 220. The Gaussian control repeats the original upper bound below .0014. For the new Poisson law the zero-pair branch alone passes with probability .990074 conditional on the pin, at k=29.5. For one pair both locations must lie in the same one of the seven shells. The probability is .712 within .001.

**Exploratory sharpening after the primary comparison.** For $K\le8$ negative residuals fail positivity, and a positive and a zero residual give disjoint ruler intervals. All positive residuals give last-to-first squared expansion ratio at least 9.85 against at most 7.718. Thus the positive and negative occupation vectors must coincide shell by shell. With shell probabilities $p_i$ the success probability at k pairs is
$$(k!)^2[t^k]\prod_{i=1}^7\sum_{j=0}^k p_i^{2j}t^j/(j!)^2.$$
The unclassified tail is below $7.52\times10^{-30}$. [Arb](bridge.log) encloses the conditional answer in **.997137 to .997143** and the probability of pin and pass near .82457. A separate seven-by-seven enumeration by the mathematical reviewer for K=1 found seven passing, 21 negative and 21 ruler failures, with weighted success .7123482. No survey error covariance or survival normalization was inferred.

## Can bounded events rescue the jump law?

At $|J|\le1$ in critical-density units, $2m\ge A^2$ is needed in this model. Since $m\le r$ by Cauchy–Schwarz and $E[K^2]=r^2$, the conditional probability of an empty region is at most $1/(1+A^4/4)$, below $1.73\times10^{-9}$ for both amplitudes. This does not bound cancellation histories.

Two post-review alternatives show why the hypotheses matter.

* Add a common mean-zero unit-variance variable M, giving every region fM, plus Poisson(.01) pairs of uniformly placed opposite events of size $1/\sqrt{.02}$. Conditional integrated covariance is $h-fg$ at every M, unconditional covariance h. Empty-pair probability exceeds .99. There is an external uniform mode and paired preparation. Disjoint inputs are dependent.
* A bounded construction needs no continuous mode. Draw total signed count $s=\pm k$ with probability $1/(2k)$ each and zero otherwise. At either extreme send k events of the same sign. At zero send no events with probability .99 and 100k events split evenly otherwise. Conditional mean population is always k, and $\mathrm{Var}(s)=k$. Locations are independent and uniform given counts and signs. With size $A/\sqrt k$ these give the two covariance targets, yet $k=10^6$ keeps each jump below one. [Exact check](overlap.log). Coordination over the parent replaces independent increments. Arbitrary subdivision is additive within that parent. A homogeneous independent law across every larger parent is absent.

## The withheld intersection and nuclear charges

On four equal atoms compare regions (12,13,14) and (12,13,23). They have identical fractions and every pair distribution under exchangeable marks. For a single uniformly located unit charge the mean product of all three readings is 1/4 versus zero. With exactly two positive and two negative unit marks even the full triples agree, a failed discriminator. For iid fair signs the mixed cumulant AABC is −2 versus zero. The index order and the distinction between pinned and unpinned sources matter.

Apply Q to $B+tQ_e$, baryon count plus t times electric charge, with difference coordinates $(a,c)$ for B and $(b,d)$ for charge. Its quadratic coefficient requires
$$6E[a^2 b^2]=E[a^2 d^2+b^2 c^2+4abcd].$$
In [2187 exact allocations](overlap.py) of a proton–antiproton pair, charged pion pair, two neutrons and another proton, totals are B=3 and charge=1. All three residuals vanish. Selecting at least two baryons net in the first bin retains 675 allocations and gives mixed residual 768/25. A prospective collision test would need acceptance-equivalent azimuth sectors, common event selection, neutron and efficiency corrections and control of directed flow. Conservation alone does not imply cyclic symmetry. This is a toy allocation, not a QCD susceptibility extraction. See [subensemble acceptance methods](https://arxiv.org/abs/2607.01783).
