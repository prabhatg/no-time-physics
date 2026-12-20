# Two null steps and a count replace the massive path sum

[Forecast](plan.md) · [Global extension](scale-plan.md) · [Pulse code](pulses.py) · [Batches](pulses.dat) · [Pulse results](pulses.log) · [Scale calculations](scale.py) · [Output](scale.log)

## What changes in the event process

Keep a continuum benchmark in 3+1 dimensions with speed one, an apparatus rest frame and zero external fields. Start with translation-stationary Poisson immigrant events X, each followed by two future null displacements to Y and Z. Relative to the frame, independently sample each direction uniformly and each squared radius uniformly in $[0,D^2]$. Add a Poisson number of pilot events of mean $\lambda=4\kappa D^2$ from X with the same null law. Mark the active triple, its pilots and parentage, and retain the causal comparisons. This is one joint marked order with locally finite expected counts, since a stationary displacement preserves intensity. Different clusters can be causally related but have zero direct field coupling. Cluster membership, the null sampling law, the density scale and frame are extra structure. A volume sprinkling alone contains no exact null pairs almost surely.

At a typical active site the three roles have equal probabilities by translation invariance. In the ensemble conditional on a site at the receiver, the associated cluster has its original distribution with that role anchored, by the same displacement argument. This is the only receiver conditioning in the propagation theorem. A site of known role has a different response.

Write $E$ for the retarded massless Green measure at the origin. On the cone $dE=r\,dr\,d\Omega/(4\pi)$, so a step samples $E/(D^2/2)$ truncated at D. In what follows the entire recorded source has lookback at most D in the sampling frame. The strict transfer matrix on the active sites has only three entries,
$$
G_{YX}=G_{ZY}=3D^2/4,\quad
G_{ZX}=-3m^2 D^4 h_N(x)/4,\qquad
x=\frac{m^2}{4\kappa},\quad
h_n(x)=\frac{L_n^{(1)}(x)}{n+1}.
$$
N counts pilots from X ordered before Z. Y is excluded. No coordinate of Y or Z or proper duration appears in this evaluation. The field is $Gf$ for prescribed source f. The long entry is a direct signed response using transitive information, not an extra product of the two short entries.

## Why the count is enough

For a contributing pair X,Z write $\tau^2=(Z-X)^2_{\rm time}-|\Delta{\bf x}|^2$. In its rest frame the future cone of X inside the past of Z has E-measure $\int_0^{\tau/2}r\,dr=\tau^2/8$. The cut at D removes none of these pilots by causal transitivity in the launch frame. Thinning therefore gives
$$
N\mid X,Z\sim{\rm Poisson}(\kappa\tau^2).
$$
This uses the same cone measure as the field. In particular $\widehat{\tau^2}=N/\kappa$ has variance $\tau^2/\kappa$ and requires an externally normalized rate. No direct ruler is inferred from this count.

The falling factorial expansion of the Laguerre polynomial gives
$$
h_n(x)=\sum_{k=0}^n\frac{(-x)^k(n)_{\downarrow k}}{k!(k+1)!},\qquad
\mathbb E[h_N\mid X,Z]=\sum_{k\ge0}\frac{(-m^2\tau^2/4)^k}{k!(k+1)!}
=\frac{2J_1(m\tau)}{m\tau}.
$$
The absolute expected series converges by the ratio test, including at zero by continuity. In the class of count functions integrable at all Poisson means this solution is unique. Multiplying the desired expectation by the exponential of the mean determines every coefficient of the exponential generating function. The mean is stable despite the individual marks having both signs. The [Laguerre bound](https://dlmf.nist.gov/18.14.E8) gives $|h_n|\le e^{x/2}$ uniformly in n for $x\ge0$.

Averaging over roles and steps supplies E from the two short entries and $-m^2(E*E)2J_1(m\tau)/(m\tau)$ from the long entry. The convolution is constant $1/(8\pi)$ in the cone interior by Lorentz invariance and integration in the rest frame, where the radial integral reduces to $\int dr\,\delta(\tau-2r)/(4\pi)$. Thus the exact mean is
$$
G_m^{\rm ret}=E-\theta(t-r)\frac{mJ_1(m\tau)}{4\pi\tau}.
$$
Equivalently, iterating E gives $E^{*(n+2)}=\theta(t-r)\tau^{2n}/[8\pi\,4^n n!(n+1)!]$ by the radial wave equation. This reproduces the signed chain series without drawing arbitrarily long paths [see earlier causal-set propagation work](https://arxiv.org/abs/1701.07212). The absolute path sum for a spatially uniform impulse at delay T is $\sinh(mT)/m$ versus the signed $\sin(mT)/m$. Any single signed-path importance draw has second moment at least the squared absolute sum by Cauchy–Schwarz. The count construction instead admits polynomial growth of its pointwise bound in m at fixed D **if** $\kappa$ scales as $m^2$ or faster. That scaling costs pilots. With fixed κ the exponential bound can be very poor.

## Global extension and its price

A time-truncated impulse cannot be used to infer a spectral measure. To remove the cutoff take independent bands j on both legs. Put $D_j=2^jD_0$, $p_j=(1-q)q^j$, $q=1/8$. Use the squared-radius interval ending at $D_j^2$ and beginning at $D_{j-1}^2$ (zero for j=0), of width $d_j$. Set $A_j=d_j/(2p_j)$. Replace each short entry by $3A_j/2$ for its own band, and the long prefactor by $-3m^2 A_i A_j$. Use the same X pilot law out to $2\max(D_i,D_j)$, chosen at cluster creation, at fixed null intensity $8\kappa$. The expected pilot count is finite since $\mathbb E 4^j<\infty$. Conditional on both band choices and endpoints the thinning identity is unchanged. Summing the disjoint bands recovers the entire cone exactly. Any compact source at a fixed receiver touches finitely many relevant bands on each contributing path, since positive lookback times add. Thus the classical field has a finite second moment locally, even on the global ensemble. For $q=2^{-\alpha}$ the mean pilot cost is finite exactly for $\alpha>2$.

Consequently the global Laplace mean is $1/(s+m^2)$ with $s=q_{\rm time}^2+|{\bf p}|^2$. It has a unit positive spectral atom, a $1/s$ tail and only imaginary temporal poles at real momentum, for every assigned mass. [Arb checks](scale.log) enclose the pole magnitudes for the six scalar scales and three spatial momenta. The mean predicts zero exponential growth over the age test. The mean also has ordinary vacuum dispersion, with group speed $|{\bf p}|/\sqrt{|{\bf p}|^2+m^2}$. No anomalous photon or neutrino delay or collider shift is predicted by the free mean.

**But a homogeneous quantum realization with finite mean site variance fails globally.** For any positive covariance with imaginary part fixed by $(G-G^T)/2$, the X,Y minor enforces $V_X+V_Y\ge |G_{YX}|$ even with intercluster correlations. Averaging the right side costs $(3/4)\sum_j d_j=\infty$, independently of the p choice. The first 12 bands with $D_0=1$ already cost 3,145,728. This concerns unsmeared site variances. It leaves distributional continuum states and the finite-window [probe construction](ports.md) open. The frame used to select the bands is visible to higher moments. See the [finite-valence argument](audit.md) and [related no-frame theorem](https://arxiv.org/abs/gr-qc/0605006).

## Noise, including silent roles

In the [prior shell](../LAW-0342/noise.md) use L as unit length and write $k=a/L$, $f=k^2/4$ for angular fraction and D in these units. On the cone the hit probability of one leg is $p=f((1+k)^2-1)/(4D^2)$. A typical active site receives a massless uniform reading with probability $2p/3$. Relative SD is $\sqrt{3/(2p)-1}$. With D=1 the 1 mm shell at 1 m gives 109,517 and the 1 fm shell at 1 fm gives $\sqrt7$. Independent queries to reach .001 relative SD require approximately $1.20\,10^{16}$ and 7 million respectively. The extra one in the second numerical ceiling is floating roundoff. A directional sampler aimed at the known aperture gains a factor f in the hit-probability denominator and can restrict radii, at the cost of a source-specific sampling law. It cannot replace the common graph for unknown sources.

For $mL\le1,\ \kappa L^2=1$, take D=2. Define $I=f((1+k)^2-1)/8$ and $J=f k^2(1+k)^2/64$. The direct mean equals I for a uniform pulse and is at least I for the ramp of mean one because the radial weight increases. The interior $E*E$ integral is at most J by integrating $f(v-u)^2du\,dv/16$ for $u\in[0,k/4],v\in[1,1+k]$. The ramp has the same upper bound by its v integral. Since $|2J_1(z)/z|\le1$ by the disk Fourier average, the mean is at least $I-J>0$. By the mark bound and the L² triangle inequality the uniform relative SD is at most
$$
\frac{\sqrt{1.5D^2 I}+\sqrt{3 D^4 e^{1/4} J}}{I-J}.
$$
Here the direct second moment even permits .75 in place of 1.5. Double the displayed bound for the ramp. These are finite upper bounds, not precision passes. Values are in [scale.log](scale.log).

## Pulse challenge

The code uses conditional Poisson thinning for speed. A separate 300,000-ray check at four geometries verifies literal incidence including the null control. Pulses are applied to independent active Palm samples with the same source coordinates as the previously tested continuum. Each reference is the integral of the pulse times $\sin(\sqrt{p^2+m^2}(1-t))/\sqrt{p^2+m^2}$. Each row of pulses.dat contains rapidity, D, λ, batch index and eight means in p then m order. Reported intervals are empirical batch percentiles, not intervals for the population mean.

|m at p=0, D=1|Target|Relative RMS, λ=64|Relative RMS, λ=1024|
|---:|---:|---:|---:|
|0|.109375|.0164|.0148|
|3|.020392|.233|.241|
|12|−.007893|4.87|2.98|
|40|−.0001674|1.38e7|704|

Only the uniform massless pulse passes 5% RMS in the primary settings. The five-standard-error gate alone is weak. For m=40 and 64 pilots the empirical mean is 70.48 with SE 291.67. Agreement within five such errors gives no practical resolution. With D=2 the secondary rapidity .6 test is inside the common source window since $\exp(.6)<2$. That test changes the sampling frame, not the analytic mean. The pulse trials are independent query ensembles, not repeated instruments on one universe or an experimental limit. All pulse times, wave numbers, orientation and support are supplied.

## Pilot expense in mass units

At fixed κ all input masses use the same marked graph. To keep the simple uniform mark bound below $e^{1/2}$ through a prescribed maximum mass, it suffices to choose $\lambda\ge(m_{\max}D)^2$ once for the entire graph in a fixed window. For $\hbar c=1.973269804\,10^{-16}$ GeV m and $D=1$ fm this is about $7.69\,10^5$ pilots for 173 GeV and $2.40\,10^7$ for the 966.7 GeV hidden reference. For $D=1$ m both numbers grow by $10^{30}$. This is a sufficient budget for one mark bound only. The pulse cancellation and aperture costs remain. In applying the same mechanism to spin or gravity, polarization and the metric dynamics would require additional physics.
