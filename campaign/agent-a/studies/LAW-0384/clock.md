# A clock and a ruler from the same earliest events

[Protocol](protocol.md) · [Generator](cones.cpp) · [Reader](readers.py) · [Results](readers.log) · [Trials](trials.tsv)

[0364](../LAW-0364/count.md) used a comoving optical rail to sample the expansion. [0223](../LAW-0223/inverse.md) inverted a full predecessor distribution inside a thin diamond. Here an initial surface replaces the rail. It need not have marked coordinates, but it must genuinely delimit the stored past. It supplies a preferred cosmological frame. The results concern flat spatial slices, a positive bounded smooth scale factor, uniform physical intensity and no lateral censoring. An arbitrary recording window cannot be assumed to satisfy these conditions.

## Minimal elements

Write $g=a^2(t)(-dt^2+d\mathbf x^2)$ with conformal start t=0, $h=a^4$, $K=4\pi/3$. Split the process by independent marks into two colors A and B with densities r each. A third independent stream may carry waves. A minimal event of A has no A predecessor. For a query at T let M be its number of minimal strict ancestors of color A. Only the order and labels enter M. Every predecessor's entire past is included in the query's past. For a finite sample this also justifies comparing new sites only with the current minima in the generator, by transitivity.

By Poisson insertion, with $F(t)=K\int_0^t(t-u)^3h(u)du$,

$$
\mathbb E M(T)=rK\int_0^T h(t)(T-t)^3 e^{-rF(t)}dt,\qquad
r^{-3/4}M(T)\longrightarrow K\Gamma(5/4)(3/\pi)^{1/4}h(0)^{3/4}T^3 .
$$

The convergence is in mean square. Scale $t=r^{-1/4}v$ and use $F(t)\sim\pi h(0)t^4/3$, bounded below by a positive multiple of $t^4$. For two inserted potential minima, comparable points have negative covariance and disjoint pasts have zero covariance. Bound the remaining positive contribution by $\exp(-c r\max(t,u)^4)$ restricted to spatial separation at most $t+u$. After integrating one position on a bounded domain the excess variance is at most a constant times $r^2\int_0^\infty\int_0^\infty(t+u)^3e^{-c r\max(t,u)^4}dtdu=O(r^{3/4})$. Add the diagonal mean. The same argument gives the common-minima estimate with a spatial intersection replacing the single ball.

At fixed positive epoch the relative stochastic error is $O_p(r^{-3/8})$. More precisely let μ be the centroid of the common boundary measure $h(t)e^{-rF(t)}dt$ restricted to the whole calibration time range. Away from birth, truncating at T costs an exponentially small error. Its variance is $O(r^{-1/2})$. Expanding the cube around μ shows that the cube root of the mean count, divided by a common factor, is $T-\mu+O(r^{-1/2})$. Taking ratios of **gaps** removes the leading offset. This argument depends on regularity at birth. For $h(t)\sim c t^\beta$, β>−1, the same scaling gives mean proportional to $r^{3/(\beta+4)}T^3$ and variance of that order, by using $F(t)\asymp t^{\beta+4}$ and including both intensity factors in the integral. The radiation singularity β=4 would converge much more slowly than the positive-start trial. Unknown selection efficiency can imitate a different onset exponent.

**Distance.** At equal time T the limiting fraction of shared minimal ancestors is the overlap of two balls of radius T divided by one volume. For separation $d<2T$ this gives $1-3x/4+x^3/16$, $x=d/T$. [Lean](Work.lean) proves strict monotonicity on [0,2]. Invert using the pooled marginal count to estimate a dimensionless separation. At or beyond disjointness the output saturates. Near that boundary the inverse is poorly conditioned. Coeval probe labels are a preparation assumption, checkable asymptotically by the two marker ages. This is a spatial measurement separate from a return pulse. In a common-past experiment both records must reach the reader.

## Reconstructing the missing density

Let $z=(M/M_c)^{1/3}$ for a reference observer c. In the limit $z=t/t_c$. The expected number of B records in its past for interval dz is
$$ K(1-z)^3Q(z)dz,\qquad Q(z)=r t_c^4 a(t_c z)^4 .$$
The fourth root of Q gives proper lapse per dz in count units. For an inferred spatial coordinate separation in units of $t_c$, multiply it by the same fourth root at the epoch to get proper length in count units. Divide both by $r^{1/4}$ for external units. No absolute ρ can be measured internally by this procedure. In any affine time coordinate the Jacobian and the cubed spatial radius transform together. The resulting Q transforms as the fourth power of the inverse change of time scale, which cancels from the inferred H.

For pulses define $W_{ab}$ by integrating $6u(1-u)Q(a+u(b-a))$ for $u\in[0,1]$. The raw link coefficient is $H_{ab}=(Q(a)Q(b))^{1/4}/\sqrt{W_{ab}}$. For separable source and receiver gains the four-arm amplitude ratio is $\sqrt{W_{03}W_{12}/(W_{02}W_{13})}$. It avoids endpoint differentiation. Both this and the massive predictions below are calculated for homogeneous matched ray experiments at the measured epochs. The time probes at the origin are not themselves four collinear null stations.

**Causality and precision.** The trials estimate a past profile *afterwards* at c with a fixed bandwidth of .04. The profile cannot be fed back in time to send the same signal. A causal construction for each receiving vertex y uses only that vertex's past. Use $u=(M_z^{1/3}-M_x^{1/3})/(M_y^{1/3}-M_x^{1/3})$ for every B ancestor z and edge $x\prec y$. In the continuum replace Q by $r(t_y-t_x)^4a^4$. For known ideal coordinates the estimator for W is the sum of $6u/[K(1-u)^2]$ on B ancestors in (0,1). Its expectation is correct, but its variance diverges logarithmically at 1. Truncating at $1-\epsilon$ gives relative bias $O(\epsilon^2)$ and relative variance $O(\log(1/\epsilon)/r)$ for fixed positive lag. Estimate the endpoint Q values by counts on [0,ε] and [1−ε,1] divided by the integral of $K(1-u)^3$ on that bin. The late expected count scales as $r\epsilon^4$.

For clarity, the following consistency argument uses a shrinking bandwidth, independently of the fixed trial implementation. Let $\epsilon=M_y^{-1/6}$ for nonzero $M_y$, of order $r^{-1/8}$. In a compact part of the patch bounded away from birth and for lags bounded below, the normalized age errors are uniformly $o_p(\epsilon)$. One way to prove this is to truncate possible minima to a layer of width $L=(C\log r/r)^{1/4}$. The mean omitted count is smaller than any specified inverse power with large enough C. Tile the bounded spatial projection by cubes of side L. Within each of 64 residue classes modulo four per axis, minimality depends on disjoint enlarged cubes. Cap the contributions per cube at a large constant times log r, with negligible loss by Poisson tails. Hoeffding on $O(L^{-3})$ cells gives absolute fluctuations $O_p(r^{3/8}\log^{9/8}r)$ simultaneously over a polynomial-size grid. Bracket arbitrary cones between grid cones shifted in time by a few mesh spacings using causal containment. A mesh of order $r^{-1}$ suffices. Compare with the cube-root estimate above. These bounds are for bounded windows with full past coverage of all query cones.

Thus endpoint bins have relative boundary uncertainty $o_p(1)$, including at the late end where the intensity vanishes cubically. On the truncated W integral, relative perturbation of the singular weight is bounded by a constant times the maximum coordinate error divided by ε away from u=0. At zero use the absolute error of the vanishing numerator. The endpoint strips contribute vanishing fractions. Conditional Poisson concentration on B gives convergence for each edge, also over polynomially many independently placed probes by exponential tails for bounded summands (late count order $r^{1/2}$, maximum W weight order $r^{1/4}$). A and B are independent. A fallback for sparse or tied readings and bounds on admissible scale-factor contrast are needed for bounded finite dynamics. Here take fallback 1 and clip the correction to a fixed interval containing the true range. This is a regularity assumption. The trials instead record out-of-range readings as failures.

## Numerical comparison

In the past cone ending at time 1 generate two independent Poisson samples by expanding $a(t)^4$ into monomials. A monomial of degree j gives a beta(j+1,4) time distribution and uniform spatial ball at each time. The C++ index computes order counts with bounding boxes, checked against explicit pairwise order on 12 small preparations. All coordinates remain on the preparation side. The reader gets the counts, shared minima, probe identities, known sampling density for dimensional conversion and the mass input. The estimator uses a 2048-interval grid, truncation at .93 and a Gaussian kernel of width .04. Its fixed-width bias need not vanish. Reference values use independent continuum integrals, an adaptive ODE comparison, and common analytic formulas for some observables. They are synthetic targets.

|Median absolute relative errors, percent at r=32,000 per color|Flat|Linear|Quadratic|
|---|---:|---:|---:|
|Clock gap ratio|2.82|2.65|2.23|
|Shorter spatial separation divided by conformal duration|2.18|2.01|1.71|
|Longer spatial separation divided by conformal duration|1.51|1.44|1.39|
|Proper duration|1.20|.52|.91|
|Physical length|1.92|1.66|1.59|
|Redshift factor|.96|.89|.69|
|Raw H estimate|.86|.30|.26|
|Four-arm ratio|.20|.10|.13|
|Mass-tail ratio|.31|.14|.21|
|Massive zero mode|.30|1.11|.51|
|All ten gates together, runs out of 32|20|22|28|

The estimated correction error for a unit target is $|H_{\rm true}/\hat H-1|$, whereas the logged H error divides by the truth. Both median gates pass. Every primary preparation returned a reading. The matched longer-duration and wider-span interventions were correctly ordered in 192/192 pairs each across densities. Nested causal cones aid the duration ordering. This is not discrimination between independent clocks. At r=2,000 the all-gate counts fell to 0, 1, 0. The linear host has 1.72 redshift factor, raw H=.892966, four-arm ratio 1.02351 and massive transfer .44807. A flat constant-phase control has 1, 1, 1 and .88648 respectively at fixed conformal duration. A flat metric **with variable record intensity** $r a^4(t)$ copies the entire order sample including every overlap. This stronger rival needs independent matter standards to be rejected.

## Fresh scale-doubling challenge

[Design](holdout.md) · [Generator](channel.py) · [Original readings](channel.tsv) · [Interior replication](replication.md) · [New readings](interior.tsv)

For fixed endpoints separated in time by T, sample $x=\sqrt{\pi s/24}(T^2-R^2)$ uniformly from zero to two. For each pair draw a fresh Poisson interior with mean $x^2 W(\beta)$, $\beta=R/T$. Integrate the boosted rest diamond with $b=\min(u,1-u)$ to obtain $W(\beta)=24\int_0^1du\int_{-b}^b (b^2-y^2)a(t_0+T(u+\beta y))^4dy$. The signal $4a_0a_1/\sqrt\pi$ times the empty fraction measures an externally normalized integral in squared-chord coordinates. This is a controlled numerical aperture. The true normalization, chosen times, spatial sampling and independence are benchmark inputs. They are unavailable from the unknown signal alone. The inferred multiplier uses only the other colors. It corrects the mean sheet, not the statistics of every field history.

|Challenge, 32 calibrations and 8192 pairs each|Raw mean ± SE|Corrected mean ± SE on available runs|Available|Within .03 of 1|
|---|---:|---:|---:|---:|
|[Earlier epoch](channel.log)|.83058 ± .00584|.98384 ± .00722|31/32|17/32|
|[Interior](interior.log)|.83492 ± .00780|.99412 ± .00948|32/32|14/32|

The first challenge failed the all-preparation test. One early label fell out of range and no replacement was drawn. Counting the missing response as zero gives .95310. Moving the interval inward and changing the linear host after that failure retained the doubling, code, thresholds and bandwidth. Independent quadratures give raw .835006 and .834818. The replication passes the mean gate only. No detector was operated and the inferred correction was not tested on a single self-gravitating universe.
