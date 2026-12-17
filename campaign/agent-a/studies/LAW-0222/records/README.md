# LAW-0222 · What a hidden apex changes

[Agent B #478, item 4](https://github.com/prabhatg/no-time-physics/pull/478). [Plan](plan.md) and [supplement](apex-plan.md) hashed separately before their respective calculations. Run `bash replay.sh` in the parent mathlib environment. [Lean](Thinning.lean) and [axioms](Thinning.log) mark proved steps P. [Checks](check.py) and [log](check.log) mark certified algebra and intervals C. A denotes analytical arguments with explicit hypotheses outside Lean. No physical data.

**Decision A/P/C.** Stationary Poincaré factors of the homogeneous Poisson process have strong rigidity. With one hidden distinguished apex, scalar marks and access to the whole latent order, both of B's target shifts occur even though the visibility law uses no frame vector or external calibrated clock. One must say whether the apparatus belongs to the symmetry assumptions. A fundamental metric with the same order statistics survives in both cases.

## Stationary visibility

**A.** Start with the full infinite 3+1 Minkowski Poisson process of constant finite positive four-density. A thinning is a jointly measurable yes/no function of the process at each of its events. Require equivariance under translations and proper orthochronous Lorentz transformations. This includes intrinsic order factors with no extra apparatus. Work with pointwise equivariant versions or impose root covariance in the Palm law. No locality bound is needed.

Insert a root at zero. The other events still form a Poisson process. Indeed, evaluating the expected sum of any nonnegative rooted test over points in a bounded window, condition on the exterior and expand the interior Poisson series. Singling out one of n uniform points changes the weight n/n! to 1/(n−1)! and leaves the density times the root volume element. The remaining sum is the original Poisson law with that root inserted. Translation covariance makes the keep probability independent of root position.

Away from the root, the null hyperplane u=t+x=0 is empty almost surely by exhaustion in bounded boxes. Partition the remaining process into slabs indexed by floor(log |u|). Integer rapidity n boosts translate indices by n (P, slab). Disjoint slab restrictions are independent, including on unbounded slabs by taking all bounded subwindows. The finite-slab event algebra generates the full configuration sigma field since every count is a countable sum of restricted counts. Boosts preserve the process law and a sufficiently large boost separates any finite slab set from itself.

**P.** For any probability space and generating event algebra, density proves approximation in symmetric-difference probability. The countable union step uses continuity from below. Given an invariant event E, zeroOne only requires for each algebra event B a preserving map T fixing E almost surely with P(B ∩ T⁻¹B)=P(B)². If E and B differ with probability below d, then P(B)(1−P(B))<2d and P(E)(1−P(E))<3d. Thus the keep event has probability zero or one. This proof covers continuum measurable events. The identification of the probability space, disjoint-slab independence and the Palm calculation are A.

**A.** The expected number of exceptions to the deterministic decision in each bounded box vanishes by the rooted sum identity, so the whole output is empty or full almost surely. For independent identically distributed scalar marks, first condition on the root mark. Countably many boost invariances hold for almost every mark. Apply the same proof to the other marked points. Root retention therefore agrees almost surely with a measurable function of that mark alone. Applying the rooted sum identity again gives independent constant thinning. Binomial summation of Poisson counts yields the homogeneous retained law at the reduced density. This preserves the large-count ratios, with finite fluctuations and possible empty records. A shared independent global coin can mix different densities. Arbitrary correlated external fields are outside the theorem.

## One apex breaks the conclusion

**A.** Give the detector one hidden tagged event in an infinite latent Poisson order. Its invisible scalar coin selects the future or the past cone. Hide everything else including the apex. At each candidate use an iid invisible uniform mark to keep with probability

    p(q) = min(1,(K/q)^4),    K = 10^30,    q = √ρ τ².

Here τ is proper separation from the apex. K is a freely chosen dimensionless count threshold in squared-length units. The following reconstruction makes q itself an order statistic **before** thinning. Thus the rule needs a distinguished origin and nonlocal access, even though it needs no separately supplied metric reading.

Set density to one by rescaling. For apex o and x to its future separated by s, count successors y of x with at most n points in (o,y). Call this count Mₙ. Set V=π/24 and T=(n/V)^(1/4). Then almost surely

    Mₙ / T⁶ → π/(12s²).

To see this, put x at rest. Inside the future of x and below apex radius T, at radius w from o, rapidity ranges from 0 to log(w/s). Integrating 4πw³ sinh²η dw dη from s to T gives

    π[T⁶/(12s²) − T⁴ log(T/s)/2 + T⁴/8 − s²T²/4 + s⁴/24].

C checks the primitive and limit symbolically. The volume estimate applies to deterministic radial cutoffs. To replace the random count cutoff, fix rational 0<δ<1. In the rooted sum over y, its interval count has law 1+Poisson(Vw⁴), since x contributes one. Inside Vw⁴≤(1−δ)n, the expected number erroneously rejected is O(T⁶ exp(−cδ n)) by the Poisson upper tail, with cδ positive depending on δ. Outside Vw⁴≥(1+δ)n the expected number erroneously included is bounded by the integral of exp(−c'δ Vw⁴) against the displayed volume derivative. This is summable in n too. Thus almost surely eventually Mₙ lies between the two deterministic-region counts. Those concentrate about their volumes almost surely by Poisson tails. Send δ down to zero. The rooted sum argument for x extends this to every candidate simultaneously. Reverse order for past candidates. Restoring density gives s²=q. This limit is an ideal infinite-order statistic with no finite observation-time guarantee.

**A/P/C.** In these units map the future sheet to the past by I(x)=−Kx/q, q=x·x. This involution multiplies squared chords by K²/(q₁q₂) (Z3). For a future timelike increment from (t,x) to (T,X), with bold spatial vectors implicit,

    (T−t)(t q₂−T q₁)=|T x−t X|²+tT[(T−t)²−|X−x|²]>0.

Lean orientation and Z3 check the sign and identity. Null ties have probability zero. The differential is −K/q times a Lorentz reflection through the hyperplane orthogonal to x. Its absolute determinant is (K/q)^4. Lean inversion_balance proves p(q)=p(K²/q)(K/q)^4. Hence mapping the retained Poisson process to the other cone gives exactly its retained intensity measure and all disjoint-count laws. Couple the entire two visible orders this way. Match all visible label selections by transport, including the windows. The apex, latent totals, hidden marks, cone choice and independent calibration of the lab are unavailable to the reader. Conditional on the coin the resulting visible order laws coincide. This is a Lorentz-equivariant rule about one apex. There is no such designated point in the homogeneous factor problem.

## Independent records and gates

**A/C.** Use [LAW-0220](../../LAW-0220/records/README.md) centers in units of L, and the [LAW-0221](../../LAW-0221/records/README.md) reader. All visible intervening points count. The clock uses O,A,C at (0,0),(.5,0),(.375,.125) and reads (N_OC/N_OA)^(1/4). Each ruler uses O,F,B,C at (4,0),(5.2,0),(4.45,.35−.1v),(4.65,.35+.1v). Set sᵢⱼ=√(Nᵢⱼ/N_OF), tᵢ=(1+s_Oᵢ−sᵢF)/2 and rᵢ²=tᵢ²−s_Oᵢ. Subtracting squared proper chords gives these times and squared radii at geometric means. With m=(t_C−t_B)²−s_BC, the arm ratio is √(2r_B²+2r_C²−m)/(t_B+t_C) by the parallelogram law. Secant speed is √max(0,1−s_BC/(t_C−t_B)²). Direction is the sign of r_C²−r_B². This ruler uses six counts of its own. The arm is a midpoint position per mean delay, with uniform motion needed to infer the intermediate trajectory.

For tag diamonds of time half-width ε=10⁻⁷, moving endpoint times by ±ε bounds every actual interval by two fixed ones. All bounding durations exceed .119L. A tag can be chosen anywhere in each populated window. Assume preparation provides labels there. Missing tags count as failure. For retained rate p and relative count tolerance δ=.0001 a joint failure bound is

    19 exp(−pV(2εL)^4) + 104 exp(−δ²pV(.119L)^4/3).

This adds 19 empty-window bounds and two Poisson tails for each of 52 fixed intervals. The tail follows by exponential Markov on exp[μ(exp(t)−1)] at t=log(1±δ), using the usual quadratic lower bounds on the exponents. No independence across panels is assumed. C caps exponents at 100 conservatively. At rates 1 and .01 the first tested L passing 99% is 10⁸, and at 10⁻⁸ and 3.408724×10⁻⁹ it is 10¹⁰. All smaller tested sizes remain inconclusive. Each passing bound is below 4.58×10⁻⁴². The certified clock relative error is below .000052 and arm relative error below .000234. Speed error is below .01774, with every moving radial sign resolved.

**C.** Put the hidden apex at t=−.51 and L=10¹⁰. The whole original lab lies below q=K, with unthinned counts. In the coupled past cone, the identical reader still targets .707107 and 7/11, while the geometric clock becomes .81515±.000006. The following enclosures include tag uncertainty.

| Original v | Inverted geometric arm ratio | Inverted secant speed |
|---:|---:|---:|
| 0 | .59606 ± .000009 | .138 ± .00037 |
| .8 | .5916 ± .000042 | .7445 ± .000072 |
| −.2 | .5977 ± .000025 | .3288 ± .000069 |
| −.8 | .6040 ± .000054 | .8449 ± .000067 |

All four arms move by over 5% relative to 7/11. This compares latent geometric targets. Reader outputs agree exactly across the coupling.

**Two-tip control A/C.** With a rest frame given by tips at −.01 and 5.21, take t from the first tip, D=1+4t+4(t²−r²). The map (t,x)↦((t+2(t²−r²))/D,x/D) acts radially on t±r by z↦z/(1+2z), hence is invertible on this diamond. Chords scale by 1/(D₁D₂) in squared units and the absolute Jacobian is D⁻⁴. Retain at p=(1+2·5.22)⁻⁸ in the original and pD⁴ at the image. Z3 checks bounds and geometry. This reproduces the two target shifts with explicit frame input.

## Removal ledger

| Removed or changed | Consequence |
|---|---|
| Scalar marks from homogeneous law | Only full or empty deterministic output |
| Stationarity of apparatus | Hidden-apex rival above |
| Infinite latent access | Apex recovery proof no longer applies |
| Hidden cone choice or uncalibrated lab | Revealing either coin or independent geometric reference can distinguish preparations |
| Constant retained rate known | Without rate calibration even absolute scales remain free |
| Metric as fundamental ontology | Counts alone cannot decide this. Both preparations already admit metric realizations |

No inference here extends the flat-space ratio test to the parent expanding patch, fixes a universal rate, or removes the independent clock and distance calibration problem.
