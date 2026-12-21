# Can passive waves predict a later echo?

[Pre-score design](orderplan.md) · [Independent reader](order.py) · [All scores](order.log) · [0375 four-path experiment](../LAW-0375/order.md)

**Yes under restricted propagation and illumination assumptions.** Six passive coherences predict a round-trip difference even for markedly unequal power in different directions. No electronic phase or absolute gain enters. A directed flux can imitate the complete passive field at a different propagation speed. An independent active comparison can expose it.

## Which records enter?

Consider flat 3+1 geometry, light speed one, homogeneous sampling, and a linear, homogeneous nondispersive scalar wave with speed v relative to light. In a common rest frame set three orthogonal rays from the center with marked positions at $d_i$ and $2d_i$ on each. Supply orientation, doubling, reference reproducibility and physical tags. Neither v nor the spacings nor period in reference units are exposed to the reader. Unmarked counts in open timelike intervals of duration τ have mean $B\tau^4$ in the generator's units. Independent colors or preparations separate overlapping intervals.

* **Duration.** Count a tagged tenth of a narrowband oscillator period and a separate unit reference. Read $T=10(N/N_0)^{1/4}$, with $\omega=2\pi/T$ radians per unit. The oscillator locks to the selected band. Phase subdivisions and a stable local timing standard for correlation blocks are supplied.
* **Length.** For each ray prepare an earlier anchor directly beneath the central tag. Let U and X count its upright and slanted intervals to simultaneous center and near tags. Their squared spans are $s^2$ and $s^2-d_i^2$. With a fresh shared spatial reference W use $d_i=[(\sqrt U-\sqrt X)/\sqrt W]^{1/2}$. The chart span s is hidden. No oscillation or echo marks enter. This uses timelike volumes and a prepared rest slice.
* **Passive data.** In a steady narrow band take independent realizations of zero-mean circular complex Gaussian plane waves with uncorrelated directions and common normalized angular power measure P. Isotropic population is the thermal ideal for this scalar model. The additional test cases are stationary, potentially driven fields. A single perfectly monochromatic deterministic run would not provide independent draws. Complex receiver gains are unknown, fixed and nonzero per pair per block. Additive detector noise is omitted.

## Cancellation and a finite error bound

The normalized complex cross spectrum of the center and displacement $r e_i$ is the characteristic function $\int e^{i\omega r n_i/v}\,dP(n)$ up to a station phase. For $P(n)=P(-n)$, taking the modulus yields the cosine average provided $\omega \max d_i/v<\pi/4$ for the doubled array. This is a coarse prior. Let $C_i,D_i$ be these magnitudes at the two positions on each ray. The one-ray isotropic law is $\sin x/x$ at $x=\omega d_i/v$. It depends on sky coverage.

Use the fourth-order centered spatial second difference in correlation form. For $t=\omega d_i n_i/v$ write

$$
 L(t)=\frac{16(1-\cos t)-(1-\cos 2t)}6,\qquad
 Z=\sum_{i=1}^3\frac{16(1-C_i)-(1-D_i)}{6(\omega d_i)^2}.
$$

With $e=t^2-L$, $e(0)=e'(0)=0$ and $e''=4(1-\cos t)^2/3\in[0,t^4/3]$. Twice integrating gives $0\le e\le t^6/90$. Since $\sum_i n_i^2=1$ and $\sum_i n_i^6\le1$,

$$
 0\le 1-v^2 Z\le \frac{(\omega\max_i d_i/v)^4}{90}.
$$

The upper speed bias of $1/\sqrt Z$ on the primary parameter box is .126% at population means by [Arb](order.log). This bound needs the same direction distribution at every displacement. It bounds finite-spacing error only. It survives anisotropic *illumination*, assuming isotropic *propagation*. An anisotropic medium with direction-dependent speed would produce a different weighted average.

**Held out.** Predict $\Delta=2d_x\sqrt Z$ before generating active data. In later trials trigger a pulse at the center, receive a prompt re-emission from the near or far x station, and count from launch to reception on the central line. A common unknown latency δ adds to both spans, $2d_x/v+\delta$ and $4d_x/v+\delta$. With new reference R, the comparison is $(N_f/R)^{1/4}-(N_n/R)^{1/4}$. Launch spacing between trials is irrelevant. This assumes isolated returns, stable turnaround, unchanged geometry and speed, and an active source with energy for each re-emission. No amplitude, causal direction or arbitrary dispersive front follows from the passive correlations alone. A narrowband phase speed becomes pulse speed through the prescribed dynamics.

## Numerical exposures

For each receiver pair simulate M complex wave samples by their exact Gaussian sufficient statistics. Before station gains take $Y=cX+\sqrt{1-c^2}Z_0$ for real coherence c and independent unit complex normal vectors X and $Z_0$. The squared length of X has gamma shape M and scale one. The projection of $Z_0$ along X is one complex normal, with independent perpendicular squared norm of gamma shape M−1. This gives the full sample Gram matrix. Multiply by random gains and phases, then read the coherence modulus. There are six independent blocks per history. The largest setting needs 1,572,864 independent pair samples besides the order counts. For orientation, at one usable independent realization per second per sequential pair this alone takes over 18 days. A genuine thermal setup needs a bandwidth, damping, state-preparation and detector noise audit.

For each field shape generate four cases with a 4% period stretch, a 5% device stretch, both or neither. The fields are isotropic, equally paired ±axes with weights (.8,.15,.05), or paired x and y only (.5,.5,0). Each cell uses 4096 preparations. Demand time and all three spacings within .5%, speed and noisy return difference within 1%. Every preparation enters the denominator. The two change flags use an independently counted reference copy.

|B|M|Joint successes across 12 cells, range|Interpretation|
|---:|---:|---:|---|
|10⁴|64|32–62|Shot and sample noise dominate|
|10⁶|4096|2453–3082|Partial transfer|
|10⁸|262144|4096–4096|All time, length, speed, echo and flag tests passed|

At the top budget the one-ray isotropic speed rule failed every nonuniform case. Extra far turnaround .10 defeated every echo test, and the tilted rival below failed every active comparison. The 95% simultaneous two-sided exact binomial intervals allocate .05 across 300 printed rates. Perfect success has lower endpoint .997709 and zero has upper endpoint .002291. Draws and quantile evaluation use floating point. These are synthetic repeat probabilities under the specified design, without evidence of a laboratory detection.

## Exact rivals and additional discriminator

1. **Flux and station phases.** In the x-y-only case replace v by $sv$, $s=.9$, and every direction n by $sn+\sqrt{1-s^2} e_z$. These are still unit vectors. At every position the new field differs by just the common phase factor $\exp[i\omega z\sqrt{1-s^2}/(sv)]$. A station delay or an unknown linear phase slope absorbs it. An overall latency can make all required delays causal. Thus even the entire passive array can have the same distribution under a smaller speed, with directed power flow. Different propagation gives the wrong held-out pulse. The return timer is local to the center with separate hardware, and the x-ray arm has z=0. Equal population at opposite directions is a physical condition.
2. **Exploratory remedy after scoring.** For a reproducibly driven field reverse every illumination direction at stable station gains. The normalized coherences become $Q_+=g\Gamma$ and $Q_-=g\bar\Gamma$, with $|g|=1$. Under the same branch prior, $\Re\sqrt{Q_+\bar Q_-}=\Re\Gamma$ on the principal root. This restores the cosine rule even with directed flux. At the tilted population means in the last cell the largest corrected fractional error was .000760 or less. Multiplication of the reverse reading by $e^{2i\arg\Gamma}$ restores the original deception. This extra test costs controlled illumination and stable gain through reversal. No reversal claim is made for inaccessible spontaneous sources.
3. **Recording rate.** In disjoint recording regions stretch all driven periods and echo durations including latencies by a and all array spans by b. Set $v'=bv/a$. Keep the references unchanged and multiply local proper counting intensities by $a^{-4}$ and $b^{-4}$ in the respective regions. Every passive phase argument and every available count mean is unchanged. This conditional witness assumes free v and apparatus times, and no extra cross-region comparisons. The predicted return *ratio* does not require a separately calibrated absolute scale. Fixing v or testing the recording law independently can restrict the rival. A fundamental metric with identical record statistics remains viable even at fixed intensity.

## Prior work and scope

[Weaver and Lobkis](https://pubmed.ncbi.nlm.nih.gov/11580591/) tested recovery of acoustic pulse echoes from thermal fluctuations. [Wapenaar](https://doi.org/10.1103/PhysRevLett.93.254301) gives reciprocity-based Green function retrieval. [Open-system limits](https://pubmed.ncbi.nlm.nih.gov/16018447/), [noise-correlation imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC9792433/) and [a 2026 comparison](https://pubmed.ncbi.nlm.nih.gov/41870977/) provide context. Correlation retrieval and fourth-order finite differences are established techniques. The interest of this example is the explicit finite phase bound, the cost of the order-based calibration and the opposite-direction attack, with no priority claim. This is a scalar wave analogue. It does not establish a gravity response, derive the light cone or determine an absolute duration or distance.
