# Can a signed vacuum exchange energy without exhausting matter?

[Protocol](plan.md) · [Barrier checks](bounds.py) · [Certified values](bounds.log) · [Grid extension](grid.md) · [Feedback calculation](feedback.py) · [Trajectories](feedback.log) · [Replay](replay.sh)

**The unrestricted prescription fails its 95% survival test.** Even if all matter can compensate the signed vacuum, the probability of leaving the expanding nonnegative-matter branch before the observer's causal four-volume doubles exceeds **46.35878%**. This is a conditional failure bound for one model. It does not forecast the fate of the universe.

## Dynamical assumptions

Use a flat expanding homogeneous patch with constant G, pressureless matter and a vacuum term of pressure minus its density. Take the [earlier fixed-history benchmark](../../LAW-0226/cosmos/README.md) only to initialize the present observer's past. Use u=H₀Δt, h=H/H₀ and scale factor a. Express densities in today's fluctuation rms units. Set present vacuum y=.7210138631, total C=y/.685, dust C−y. This normalizes the rounded benchmark to Friedmann today. Supply N=.1230803430709/(1.1776×10⁻⁶¹)⁴ expected events in the past, with volume uncertainty ±4×10⁻¹⁴ in the numerator. Treat y as a calibrated initial value, without assuming an exact Poisson atom at that reading.

For the observer's future define f as actual causal four-volume divided by today's and s=f−1. Assume fresh counts are a Poisson process P of unit rate evaluated at Ns, even when the geometry evolves. This defines the feedback law by an independent driver with a volume-dependent time change. Do not condition on surviving to a chosen volume. Presample the increments in volume order, including an unused continuation after any breakdown. Before the stop,

    X(f) = [y + (P(Ns)−Ns)/√N]/f,       C h² = M+X,
    dM = −3h M du − dX,               dh/du = −3M/(2C),       da/du = ha.

The exchange cancels each vacuum jump in the total density. Friedmann then implies the equation for h in the expanding region. No stochastic differentiation of a discontinuous square root is needed. With only a fraction r of dust exchanging, impose separate dilution on the rest and assign all of −dX to the active fraction. Matter can grow when X drops. It cannot become negative. The geometry uses a single observer's random variable as homogeneous input. Synchronizing the different pasts of all observers, deriving a local exchange current, perturbations and covariant fluctuations remain open. This construction assumes a physical time, a spatial metric, rate, stress normalization and pressure law. A fundamental metric remains allowed.

## A barrier independent of the feedback trajectory

Set m=r(C−y), c=y+m. The sum of active dust and vacuum starts at c and is nonincreasing until a failure, since its differential is −3h M_active du. Thus X≤c throughout a surviving trajectory. A necessary condition for success to f=1+S is that

    Y(s)=(P(Ns)−Ns)/√N − c s

never exceeds m on [0,S]. Other failures, including an earlier halt of expansion, only increase the failure probability. Equality at the barrier is immaterial for this positive level and continuous jump times. If the branch persists, h≤1. The future-only contribution to H₀⁴ times the past volume is at least (4π/3)∫₀ᵘ(1−exp(−v))³dv because a(t′)/a(t)≥exp[−(t−t′)] in these time units. Earlier shells grow as well. Consequently doubling or prior breakdown must occur by u=.715607. This is a loose upper bound.

| Available matter r | Straight endpoint at doubling | Exponential tilt lower bound | Tightened lower bound |
|---|---:|---:|---:|
| 1 | .083158 | .380429 | .4635878 |
| .85 | .099454 | .434428 | .5338828 |
| .5 | .146267 | .569785 | .7160535 |

The rows are separate assumptions about exchange. They are not independent tests of the same history. The last column bounds failure of the branch from below. The exact failure probability may be larger because the barrier ignores dilution.

### Direct finite Poisson check

Write ε=1/√N. The positive root ρ of N[exp(ρε)−1−ρε]=ρc makes exp(ρY) a unit-mean martingale. Dividing the equation by ρ, the series is ρ/2 plus a positive remainder below 10ε for 0<ρ≤4 at this N. Thus |ρ−2c|<10⁻¹¹⁶. Under the exponentially tilted law, the arrival rate is multiplied by exp(ρε), as seen by factoring each increment's mass function. At first passage the overshoot is at most ε. Changing back at the stopping time gives a lower bound exp[−ρ(m+ε)] times the tilted probability Y(S)>m. The original endpoint probability is a separate lower bound. Do not add them. Under the tilt the drift is positive, so the eventual barrier crossing probability lies between exp[−ρ(m+ε)] and exp(−ρm). For r=1 this is approximately .49758649. This brackets only the barrier event.

### Sharper certificate after the first scores

Divide [0,S] into J=10²⁰ cells conceptually. Replace one independent Poisson increment at a time by a normal with the same mean and variance. At fixed values of all the other increments the event of any grid crossing is a half-line, empty or certain. Each substitution therefore costs at most the one-dimensional distribution error. For a cell mean L=NS/J the [parent ratio estimate](../../LAW-0223/vacuum/README.md) bounds this error by (4×10⁶+100)/√L + 20 exp(−49²/3), below 10⁻¹⁰³ here. The original full-epoch tolerance 10⁻¹¹⁰ was too small for this certificate on short cells. The total replacement cost is below 10⁻⁸³.

For a standard Brownian motion W and drift −c, the probability of hitting level b by S is

    F(b)=Φ(−(b+cS)/√S)+exp(−2cb) Φ((cS−b)/√S).

This follows by reflecting paths after reaching b for zero drift and weighting the endpoint by exp(−cW(S)−c²S/2). A crossing of m+η missed by the grid at m requires an upward Brownian excursion of at least η from a left grid point. Reflection and a union bound give cost ≤2J exp[−η²J/(2S)]. Subtract both costs from F(m+η), η=10⁻⁸. The actual Poisson process includes all grid observations. This transfers a rigorous lower bound without simulating the mesh or assuming independent past volumes. [Arb](bounds.log) verifies the needed numerical inequalities. The path arguments are analytical. Z3 checks only the scalar exchange, barrier, derivative and likelihood steps.

## Evolving the light cone

For dimensionless time t, accumulate Iⱼ=∫ from the initial singularity to t of a(v)³[∫ᵥᵗ dw/a(w)]ʲ dv for j=0…3. Then I₀′=a³, Iⱼ′=j Iⱼ₋₁/a and the past volume is 4πI₃/3. Initialize with the prior flat history by integrating in x=√a. For future evolution use f=I₃/I₃(today) and a prescribed centered driver q(f−1) in place of the random increments divided by √N. These are deterministic drift tests. In particular q=0 gives the fixed-volume conditional mean before survival selection, not the mean of the nonlinear evolving background.

| q | First observed event | u | f | h | Remaining dust |
|---|---|---:|---:|---:|---:|
| 0 | Doubling | .195374 | 2 | .881784 | .457915 |
| y | Doubling | .195565 | 2 | .929619 | .188613 |
| 1 | Doubling | .195638 | 2 | .948084 | .085613 |
| 2 | Dust exhausted | .070487 | 1.306189 | .984803 | 0 |
| −1 | Doubling | .195111 | 2 | .815162 | .838917 |

Numerical DOP853 refinements agree within 10⁻⁷ in the reported state variables. The q=y control obeys h²=.685+.315/a³ to 10⁻⁸. The q=−1 drive crosses X=0 with a well-defined total geometry. Negative vacuum is distinct from negative dust.

## Statistical status and a possible repair

With uncensored, externally specified volume exposures Lᵢ for independent increments and unknown multiplicative rate λ, the raw counts are Poisson(λLᵢ) and their information is ΣLᵢ/λ. This does not describe a sample selected for survival. The rate and the conversion between counts and spacetime volume are confounded without calibration. If the branch failure probability p were sampled over independent preparations, the Bernoulli information per draw would be 1/[p(1−p)]. The two-sided error radius at level 1−δ is √[log(2/δ)/(2n)] for n independent histories. No such ensemble has been observed. The result here uses the shared-increment law, not an independence assumption across epochs.

A regulated alternative would clip every positive transfer at the available active dust and leave the excess unconverted. This preserves total conservation by changing the vacuum increment as well. The raw count law could then remain Poisson, but its linear identification with vacuum must fail at least on the crossing histories if expansion continues. The next test is to predict the induced saturation and matter production jointly, including perturbations. Neither a reflecting boundary nor a new energy reservoir follows from the original law.
