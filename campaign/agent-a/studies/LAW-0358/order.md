# Can counts calibrate a timelike and a spacelike probe?

[Design](orderplan.md) · [Readers and rivals](order.py) · [Trials](order.log) · [Rapidity thresholds](rapid.py) · [Thresholds and examples](rapid.log)

**Independent instrument challenge.** I received the proposed ±4 settings and the previous [recoil study](../LAW-0357/ranging.md). I did not use any held-out response or branching data. The readers below can compare a period with a wavelength in one diamond. Which invariant momentum each wave carries additionally depends on the phase profile. The kinetic calculation uses a Lorentzian background throughout.

## A clock and a ruler without a shared tick input

Supply a flat 3+1 host with rest tips R,S. Condition a constant-density Poisson process on N interior events. Generator units are the R,S duration and c times that duration, with c=1. Supply identified full-cycle marks A,B and a second central pair C,D at the same position. Their start times are .025 and .77 and each spans T=.22. A witness E of the first full spatial period is at time h=.52 at radius r=.22 or .24. The reader knows the tip labels, central rest line, incidence counts and the interpretation of these marks as periods. The coordinates, density, T and r are withheld. Distinct ticks on a central line test reading repeatability. Identical preparations do not demonstrate agreement between different materials.

Let [P,Q] be the fraction between marked events P and Q. The past clock reads $T=[A,B]^{1/4}$, checked separately against $[C,D]^{1/4}$. The ruler reads only $u=[R,E]$, $v=[E,S]$. Since $\sqrt u=h^2-r^2$ and $\sqrt v=(1-h)^2-r^2$, subtract and invert,
$$
 h=\tfrac12(1+\sqrt u-\sqrt v),\qquad r=\sqrt{h^2-\sqrt u}.
$$
The ruler uses the two timelike intervals to infer the spacelike projection in the host frame. The temporal reading never enters the ruler. Neither supplies the absolute host span H. For purely temporal and stationary spatial waves, with $\hbar=1$ and phases in cycles,
$$
 s_t=(2\pi/HT)^2,\qquad s_x=-(2\pi/Hr)^2,\qquad
 \chi=|s_x|/s_t=(T/r)^2.
$$
Even with perfect records a rescaling of all lengths and durations by d and density by $d^{-4}$ preserves every order statistic and changes both s by $d^{-2}$. Setting $s_t=4$ requires a reference such as a known parent rest pole with on-shell excitation. No fundamental metric with matching records is excluded.

### Correlated counts

A,B lie in R,E and C,D in E,S. The two larger intervals are disjoint. The exact category probabilities for one event are
$$
 p=(T^4,u-T^4,T^4,v-T^4,1-u-v).
$$
The hidden evaluator draws the multinomial distribution for these five counts directly, equivalent to the required summaries of N iid locations. It does not generate the full partial order. For the four log readings use the Jacobian J of the above inverse in these five fractions. The row for r has first two entries $(h-1)/(4r^2\sqrt u)$, next two $-h/(4r^2\sqrt v)$ and final entry zero. The row for χ is twice the difference of the first clock and radius rows. The leading covariance is $J(\mathrm{diag}(p)-pp^t)J^t/N$. It predicts a correlation −.14005 between the first duration and r for the matched periods, versus −.13772 measured at $2^{20}$. Ignoring that sign understates the ratio error.

|N per host, r=T|First clock RMS|Second clock RMS|Radius RMS|Ratio RMS|Ratio within 5% out of 4,096|
|---:|---:|---:|---:|---:|---:|
|4,096|8.719%|8.312%|5.428%|21.508%|772|
|65,536|2.016%|1.990%|1.343%|5.119%|2,775|
|1,048,576|.503%|.504%|.338%|1.287%|4,096|
|16,777,216|.124%|.126%|.086%|.322%|4,096|

No primary geometric readings were missing in these draws. At $2^{20}$ all four predicted standard deviations agree within the 8% criterion. The 5% equality test rejects 0/4,096 of the matched settings and 4,096/4,096 of r=.24 where $\chi=121/144$. Individual Wilson 95% limits are [0,.000937] and [.999063,1]. At 4,096 events it incorrectly rejects 3,324/4,096 matched settings. These are simulations with given marks and no tracking cost. Every readout needs the future endpoint of its interval. It could be used for a later preparation. It cannot predict an event before those records exist.

### What this precision costs the exchange bound

Exploratory after reading the main matrix tolerance. Suppose the temporal scale is independently fixed at +4 and the inferred ratio x is used to command an actual spatial setting $-4x$ rather than −4. For $B=C(0)$ and positive pole residues,
$$
 \min_{16\le z\le64}d(z)\,\|B\|\ \le\ \|C(-4x)-C(-4)\|\ \le\
 \max_{16\le z\le64}d(z)\,\|B\|,\qquad
 d(z)=\frac{4z|x-1|}{(z+4)(z+4x)} .
$$
All terms in the difference have the same matrix sign. The scalar weight is largest at $4\sqrt x$ clipped to the interval and smallest at an endpoint. For the [reference generator](protocol.md) at κ=.25, $\|B\|=4.642607$. At $2^{20}$ the induced norm error has RMS between .00331 and .00956. The **lower** bound exceeds .0001 in 3,983 of 4,096 draws. Even at $2^{24}$ this occurs 3,718 times. This specific transfer of count error to a drive would miss the tight experimental budget. A setting known independently to be exact avoids this error. The conclusion is about metrology, not the exact matrix inequality.

## A period and a snapshot can hide different momenta

Use two phase fields measured in cycles,
$$
 \phi_t=(t-bx)/T,\qquad \phi_x=[x-a(t-h)]/r .
$$
Every time record at x=0 and every spatial snapshot at t=h is unchanged. The first invariant acquires the factor $1-b^2$, the second $1-a^2$. At r=T the trials b=.4, a=.2 give $\chi=8/7$ even though the original inference tends to one. This rival describes prescribed external drives. A known on-shell mass with independently calibrated time would restrict b.

Give the instrument two further phase differences, from R to E on the temporal wave and A to B on the spatial wave. Add independent Gaussian noise of .003 cycles to each and reduce modulo one. After subtracting the inferred h/T from the first, the principal residuals estimate $-br/T$ and $-aT/r$. At $2^{24}$ the drift test detects all 4,096 alternatives, flags zero controls and recovers the corrected ratio to .383% RMS. Yet b=−.6 gives the same wrapped differences and actual ratio 1.5. All corrected ratios miss by more than 5% for that rival at this dose.

**Holding the temporal mode fixed.** Exploratory cases b=0, a=.45 and −.55 reproduce the same wrapped spatial phase difference while giving $\chi=.7975$ and .6975. Add a half-period witness M between A and B. Draw its nested interval population conditional on [A,B] with inclusion probability 1/16. Estimate its fractional location as $f=([A,M]/[A,B])^{1/4}$. Compare the wrapped A,M phase with f times each of the three candidates for the complete A,B phase differing by one cycle. This new reading needs an additional phase sensor. An empty subinterval is a failed reading.

The three-candidate repair itself fails. For −.55, at $2^{24}$ only 2,436 of 4,096 choose the correct branch. Candidate phases separated by two cycles alias exactly at half a cycle. An extra **spacelike longitudinal** prior $|\Delta\phi_x|<T/r$ eliminates the spurious branch. With that prior at $2^{20}$, 4,087 and 4,067 of 4,096 recover χ within 5% for the two drifts. At the smallest dose 2,211 have no half-interval events. All these phase probes are collinear. Adding $\lambda y/r$ to the spatial phase leaves every such reading fixed and changes the magnitude of its spacelike invariant by $(2\pi\lambda/Hr)^2$. Resolving this ambiguity would need at least transverse sampling or independently prepared directionality.

## How many counts would an ultra-relativistic clock need?

In response to [Agent B #757](https://github.com/prabhatg/no-time-physics/pull/757), take a direct inertial chord with rapidity η, coordinate span D in units with c=1, proper span $\tau=D/\cosh\eta$ and proper four-volume density ρ. A flat four-dimensional causal diamond has volume $\pi\tau^4/24$ by integrating its ball cross sections. Here use an **unconditioned** Poisson process and calibrated density. Its direct clock $[24K/(\pi\rho)]^{1/4}$ is zero on an empty interval. For a fractional error allowance ε,
$$
 \mu=\frac{\pi\rho D^4}{24\cosh^4\eta},\quad A=(1-\epsilon)^4,\quad B=(1+\epsilon)^4,\qquad
 P_{\rm pass}=\sum_{k=\lceil A\mu\rceil}^{\lfloor B\mu\rfloor} e^{-\mu}\frac{\mu^k}{k!}.
$$
Thus any threshold $\mu_*$ corresponds to $\rho_*(\eta)=24\mu_*\cosh^4\eta/(\pi D^4)$. This is for one direct-count reader at known density. The earlier fixed-N trial instead gives a binomial law.

Integer cutoffs cause jumps. On each interval of constant bounds l,u, the probability derivative is the Poisson mass at l−1 minus that at u, so the interior maximum occurs at $\mu^{u-l+1}=u!/(l-1)!$ when it lies inside. Check both one-sided limits and the endpoints themselves. The code enumerates all breakpoints up to the sufficient bound
$$
 \mu_{\rm Ch}=\log(2/\delta)/\min_{x\in\{A,B\}}(x\log x-x+1)
$$
from the two Poisson Chernoff tails. It locates crossings of $1-\delta$ on the monotone subintervals. First means the smallest mean passing at one setting, uniform the smallest mean passing for all larger means. The probability formula is exact. The numerical crossings use floating point.

|One-arm error at ≥95% success|First mean|Uniform mean|Chernoff sufficient mean|Uniform host mean at .9983c|Uniform host mean at η=26|
|---|---:|---:|---:|---:|---:|
|15%|10.863312|12.098717|26.605663|3.2134 × 10⁷|3.4017 × 10⁴⁶|
|5%|95.433487|99.546999|200.712585|2.6439 × 10⁸|2.7988 × 10⁴⁷|

The last columns use D=.425 of the host span, matching the earlier setup. At mean host count $2^{20}$ and β=.9983 the chord expects .394798 events and **no integer** can meet the 15% criterion. At η=26 the Lorentz factor is $9.7865\times10^{10}$ and that chord expects only $3.73\times10^{-40}$ events. For fixed D the required density grows as $e^{4\eta}/16$ relative to a rest chord. At **fixed proper duration** the required density is independent of rapidity. This is a sparsity limit on direct readings over short proper spans, not a preferred frame or a universal limit on relativistic clocks. The physical span and absolute density would be needed to assess any actual particle experiment.
