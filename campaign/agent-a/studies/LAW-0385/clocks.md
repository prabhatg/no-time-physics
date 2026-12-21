# Starting at zero

The simulated past extends to a genuine zero of the scale factor. There is no positive-scale initial slice, imposed minimum age or event at the singularity. This tests the kinematics of a singular FLRW model. It does not propagate a field through a singularity or establish the history of the observed universe.

## Clock theorem and the rate change

A spatially flat past cone has tip at conformal time 1. Take $a(t)=(3t)^p$, $\beta=4p$, $D=\beta+4$, $B=\mathrm{Beta}(\beta+1,4)$, $K=4\pi/3$. A Poisson color A of expected total count N has intensity $Nt^\beta/(KB)$ per conformal four-volume. A point at time t has expected past count $Nt^D$ by the beta integral. Count the minimal records M(T) in a probe past. Downward closure makes these precisely the global minima in that past. For $\lambda=N^{-1/D}$,
$$ E M(T)=\frac{N}{B}\int_0^T t^\beta(T-t)^3e^{-Nt^D}dt
=\frac{\lambda^{-3}}{B}\int_0^\infty u^\beta(T-\lambda u)_+^3e^{-u^D}du.$$
This is the insertion formula with an empty past. Let $I_j=\Gamma((\beta+1+j)/D)/(DB)$, $\mu=I_1/I_0$, $v=I_2/I_0-\mu^2$. For fixed interior T the extension of the cubic without clipping costs exponentially little. At T=1 its error in the count is at most $e^{-N}/(DB)$ by replacing $(t-1)^3$ by $t^3$ in the original integral. Expansion gives
$$ (E M(T)/I_0)^{1/3}\lambda=T-\mu\lambda+v\lambda^2/T+O(\lambda^3).$$
This is a cube root of an expectation. The estimator uses sample counts. Subtract two such readings to cancel the common first-order delay. Divide by another gap to cancel scale. No exponent p goes into the reader. The rate comparison uses fixed shape and increasing proper density, hence N proportional to density.

|Host|$I_0$|$\mu$|v|Raw delay order|Relative noise order|
|---|---:|---:|---:|---|---|
|Regular constant|3.625610|.488871|.098995|$N^{-1/4}$|$N^{-3/8}$|
|Radiation|50.208160|.854235|.029876|$N^{-1/8}$|$N^{-3/16}$|
|Matter|202.193756|.921145|.012869|$N^{-1/12}$|$N^{-1/8}$|

[Arb enclosures](statistics.log). The old $-3/8$ exponent fails at both singular starts.

**Fluctuations.** For a fixed linear combination of these counts or intersections, write f for the corresponding bounded sum of footprint indicators at the boundary. Variance is $O(\lambda^{-3})$. The diagonal is bounded by the first moment. The distinct-pair covariance kernel vanishes beyond separation $t+u$ (disjoint past cones) and is bounded in magnitude by $2\exp[-N\max(t,u)^D]$. Rescale both times and relative separation by $\lambda$. The remaining spatial integral is bounded. The intensity factors times the Jacobian leave $\lambda^{-3}$ and the exponential dominates all powers. The same argument by dominated convergence gives a limiting scaled covariance, since the footprint boundaries have zero volume.

For a lower bound let X be the linear statistic and $g(y)=E[X(A+\delta_y)-X(A)]$. The insertion identity gives covariance $\int g^2d\nu$ with the centered Poisson integral of g, of that same variance. Cauchy gives $\mathrm{Var}X\ge\int g^2d\nu$. At rescaled age s and almost every fixed spatial location the limiting add-one expectation equals f times
$$ e^{-s^D}-\frac1B\int_s^\infty u^\beta(u-s)^3 e^{-u^D}du.$$
The added minimal record contributes the first term. Lost future minima give the second. At zero this is $1-1/(DB)\ne0$ for the three hosts, so the lower bound has the same order whenever f is nonzero on a set of positive volume.

A Gaussian limit for these fixed interior contrasts follows by truncating at age $h=\lambda(\log^2 N)^{1/D}$. The chance of any older minimum is at most $Ne^{-\log^2N}$. Tile the bounded spatial support into cubes of side h. Each contribution depends only on that cube and a bounded neighborhood and its magnitude is bounded by a fixed multiple of the local count. This count has mean $O(\log^2N)$. Clip at a sufficiently large multiple of $\log^2N$. Poisson tails, a union bound and polynomial moments make both changes negligible even in fixed moments. Each fixed cumulant of order j of the sum is $O(\lambda^{-3}\mathrm{polylog}(N))$ since only connected tuples of cubes contribute and the dependency degree is bounded. Normalized cumulants for j≥3 vanish. The moment method and linear combinations give the joint statement. Applying the delta method to cube roots, gaps and interior lens inversions gives noise of order $\lambda^{3/2}$ and deterministic residual of order $\lambda^2$ after gap cancellation. Distinct concentric balls and the separated lens footprints give nonzero first variations. This argument does not give a Gaussian limit at the disjointness threshold or for a capped histogram.

## A ruler that can lose the whole signal

For coeval probes at T separated by d the overlap fraction of two balls of radius R is $L(d/R)=1-3d/(4R)+d^3/(16R^3)$ up to tangency and zero beyond. The common volume divided by K is $(R-d/2)_+^2(R+d/4)$. [Lean](Work.lean) verifies the factorization, strict monotonicity through tangency, scale cancellation and uniqueness. Pool the two marginal counts and invert L using the shared fraction. The limiting radius has the same common displacement as the clock. The mean-count inversion in common units gives $d-dv\lambda^2/(T^2-d^2/4)+O(\lambda^3)$ by expanding $R^3-3dR^2/4+d^3/16$ and the pooled cubic root. The error coefficient diverges at tangency. Even before tangency the derivative $-3(4-x^2)/16$ can be tiny.

Exactly, with $h=(T-d/2)_+$, the chance that **no** shared minimum exists is
$$P(S=0)=\exp[-N h^{D-1}(h+Dd/4)].$$
A nonempty finite common past contains a minimum and is downward closed. Integrate its volume with the intensity, **without** a minimality factor. The identity $(R-d/2)^2(R+d/4)=(R-d/2)^3+3d(R-d/2)^2/4$ gives the formula. The transition width is order $N^{-1/(D-1)}$ for fixed positive T. At T=.5 and d=.40 with N=4096 the predicted empty probabilities are .3733 and .9892. Observed 17 and 31 empty in 32. At d=.80 and $N=2^{24}$ probabilities are .05772 and .99958. Observed 0 and 32. At d=.98 the same formula gives exponents below $4\times10^{-7}$ in both hosts at that dose. A zero count cannot measure separation. Equal coeval probes are an assumption.

## Protocol and distributions

[Reader](readers.py) · [Order preparation](cones.cpp) · [All 256 trials](trials.tsv) · [Distributions](stats.tsv) · [Checks](statistics.py). Seed sequence [385,p,log₂ N,replicate], independent extra stream ending in 1 for the pulse. Sample A only to $(60/N)^{1/D}$ using a truncated beta distribution. Expected missed minima at most $N e^{-60}$ per cone. The reported A_kept is computational, N is expected before truncation. Color B samples the full cone independently with mean min(N,32768). A comparison with 12 brute-force finite orders tests the C++ reduction.

The reader sees counts and overlaps, density and designated probe labels. Use $z=(M/M_{\rm tip})^{1/3}$, epochs 1/3, 4/9, 5/9, 2/3 and .72. Require strictly increasing readings, first at least .12 and last at most .85. The time test is the first gap divided by the three-gap interval, truth 1/3. The independent wider test is inferred .40 over .32, truth 1.25. The physical .32 length uses the profile at the pooled coeval radius at .5. Lens saturation invalidates a length, independently of a time or impulse. The .80 stress column records a raw length in tip units before physical conversion. Relative-error medians count invalid as infinity. Component time statistics retain the epoch cut. The joint count requires the first ten reader targets within 5% (1% for cross and tail) and corrected pulse within .03.

Estimate $\hat a^4$ by binning B in z with weight $1/[K r_B(1-z)^3]$, grid 2048, $z\le.93$, Gaussian width .04 truncated at 5 SD. The proper density $r_B$ is supplied in the chosen unit. It cancels from the focusing ratio. For ideal labels the volume element justifies the inverse weight. A common affine displacement $z=(t-c)/(1-c)$ rescales the reconstructed profile by $1-c$, canceling against dz and the spatial scale. Real labels fluctuate. Finite bandwidth and the B cap impose floors.

Use the [diamond polynomial](transfer.md) at $s=32000$ on the long leg with $T=1/3$ and $\beta_{\rm boost}^2=1-x/(T^2\sqrt{\pi s/24})$. For each of 8192 independent x uniform on [0,2], record a quiet interval with Poisson mean count $x^2 W$. Multiply the quiet fraction by $4\,2^p/\sqrt\pi$ for the evaluator's ratio to the known conformal target. Divide by the geometry estimate $\hat H=\hat a_0\hat a_1/\sqrt{6\int_0^1 u(1-u)\hat a(t_0+Tu)^4du}$, using the inferred endpoints. These are independent transmission probes, not incoming field measurements on the geometry order. The exact limiting raw ratios are $\sqrt{140/201}$ and $\sqrt{2640/7181}$. Finite-aperture predictions .83677 and .60855. All eight raw means passed .03.

|Host|log₂ N|Gap median error|Wider median error|Usable corrected|Corrected mean [approx. 95%]|Within .03 /32|Joint /32|
|---|---:|---:|---:|---:|---|---:|---:|
|Radiation|12|∞|∞|16|.9452 [.9240,.9663]|5|0|
||16|8.14%|4.60%|32|.9839 [.9713,.9965]|17|0|
||20|4.45%|1.41%|32|.9897 [.9814,.9980]|25|7|
||24|1.88%|1.28%|32|.9965 [.9879,1.0051]|25|21|
|Matter|12|∞|∞|0|unavailable|0|0|
||16|∞|∞|1|.7456, no interval|0|0|
||20|∞|6.17%|5|.8541 [.8274,.8807]|0|0|
||24|6.37%|2.19%|31|.9493 [.9328,.9659]|8|0|

Intervals are pointwise Student intervals for **usable** draws only. Severe selection and tiny samples limit their interpretation. The overall pass fraction includes failures. Exact binomial 95% intervals at the highest dose are [.600,.907] and [.115,.434]. Earlier positive-start .9941 ± .0095 (standard error, 14/32) is a reference at a different exposure. The new radiation result does not establish an improvement at equal cost. The comparison uses a much larger A dose. The analytic rates above, rather than regression on four noisy cells, justify the convergence claims.

At the largest dose the physical durations were .5031 [.5001,.5061] versus .5 and .7915 [.7822,.8008] versus .7778. Physical lengths were .4798 [.4751,.4844] versus .48 and .7185 [.7021,.7349] versus .72. Redshift estimates 1.968 and 3.670 missed 2 and 4. At that dose the raw transmissions were .8407 and .6098. The correction addresses an optical focusing coefficient only. In radiation $a''=0$ still gives zero local Ricci scalar for positive t in this model. No vacuum density or singular-boundary stress is inferred by smoothing a noisy profile.

**Post-design control.** Give B perfect ages and replace the histogram by its expectation. For bin [l,r] clipped at .93 insert $2048\cdot3^\beta(r^{\beta+1}-l^{\beta+1})/(\beta+1)$. Apply exactly the same filter and integration. Limiting raw H divided by this smoothed estimate gives .9908901 and .9530558. The latter already misses the target with no sampling noise. The clock and interior ruler survive a zero start asymptotically. The frozen profile method fails its matter transfer test.
