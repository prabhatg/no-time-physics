# LAW-0194 · A full-disk exclusion beyond the old collective limit

**Certified sufficient tests, conditional on the analytical reduction below.** In the LAW-0190 corner and face-center model take k=10, m=1/10, g>0. Write M=2 asinh m for the bare line energy. Under the [LAW-0193 transfer assumptions](../../LAW-0193/disk.md), positive spectral weight in the physical flavor correlator strictly below r M is excluded uniformly in real spatial momentum. The result holds for every positive gauge marginal of that model. A [follow-up](extension.md) extends the local work calibration to N=128 in open boxes.

| Replicas N | r | Old c | Phase alone, c upper | All improvements, c upper |
|---:|---:|---:|---:|---:|
|128|1.668|1.2288|0.885425|0.006852|
|256|1.723|2.4576|1.803289|0.009960|
|512|1.767|4.9152|3.732997|0.014846|
|1024|1.801|9.8304|7.947486|0.023134|

Here c is a sufficient geometric ratio. The comparison fixes the new radial replacement q across the tests. The old row cost 24 with no mandatory radii fails for all 897 integers in [128,1024]. Phase cancellation by itself rescues 17. Keeping the mandatory radii alone or improving the tilted return alone rescues all 897. The minimum r is 1.668. The [full table](endpoints.csv) uses the scales in the column names.

**Open gates.** For a measured two-charge edge 2μ at rest the shallow interval [r M,2μ) survives whenever nonempty. A branch at 1.50 μ would be excluded for μ/M < r/1.50. No dressed edge, transverse pole or nonzero long-range force follows from this bound. The assumptions include fixed lattice durations, spatial steps and a stationary homogeneous positive-transfer vacuum limit. A fundamental metric remains possible. No continuation of the exclusion along a moving threshold is assumed.

**Proof status.** [Lean](Disk.lean) proves intersection uniqueness, visitor and disjointness statements, the alternating product bound, a finite phase cancellation and a return induction step. [Z3](smt.py) certifies scalar reductions. [Independent exact verification](check.py) checks the [proposals](derive.py) using rational inequalities and a different sinh bound. The analytical probability, Fourier and spectral arguments below are written proofs outside Lean. No numerical fit enters. Run `bash replay.sh`. See [plan](plan.md), [follow-up](extension.md) and [results](check.log).

## 1. Model and return bounds

Use principal restrictions with zero exterior corners and all incident transports. Let Δ=3(I−P)/2 for the product of four (1,4,1)/6 steps, A=(Δ+m²)⁻¹, D=Δ⁻¹. The two-flavor conditional inverse G has diagonal precision blocks H_U from [LAW-0190](../../LAW-0190/stability.md) and off-diagonal blocks −σ and −σ† with σ_z=m²s_z exp(iθ_z). At fixed U the site law has uniform angles and radial density proportional to

    s(1−s²)^N exp(Ns²−Nm⁴s²/g),    0≤s<1,

multiplied jointly by det(G)^N. The Gaussian identity gives the normalized physical correlator

    C_xy = E[G₁₁(x,y) G₂₂(y,x)] + N E[Q_x conjugate(Q_y)],   Q_x=G₁₂(x,x).

Each charged arc has absolute value bounded by A. All switch series converge absolutely in a killed finite box even at s=1. Periodic massless boxes would break this step.

Write p_j for the one-axis j-step return. For j≥1, p_j²≤1/(2j). Indeed the generating function (1−4z/3+z²/3)^(-1/2) gives the [LAW-0192 recurrence](../../LAW-0192/edge/README.md) by differentiation. Check p₁=2/3 and p₂=1/2. The ratio p_{j+1}/p_j starts at 22/27 for j=2. Its next value for input x is (4j+6−(j+1)/x)/(3j+6). This increasing map carries (8j²+4j)/(8j²+8j+1) below the next envelope, with envelope square ≤ j/(j+1).

Use positive infinite-volume returns to dominate killed diagonals. Thus D(0)≤(2/3)(1+2/4)=1. Let F=(D−A)(0)/m². Its j-th term is (2/3)p_j⁴[1−(150/151)^(j+1)]/m². Bound the bracket by (j+1)/150 through 150 and by 1 thereafter. With H₁₅₀ the harmonic sum,

    F ≤ (4/9)[1+(H₁₅₀+2)/4]+200/(3·4·150) < 3/2.

This uses Σ_{j>J}1/j²≤1/J. Every off-diagonal inverse entry at equal site needs a switch, so |Q_z|≤m²F. For the log determinant weight ℓ=N log det G, differentiation gives |∂s_z ℓ|≤α and |∂θ_z ℓ|≤α s_z, α=3Nm⁴.

## 2. Phase cancellation inside a connecting chain

At fixed U and all radii expand ℓ into closed sequences of even length h≥2 of flavor switches, with both starting flavors. Each real term Φ is a real part of one angular monomial with coefficient bounded by

    b_loop = (N/h) ∏_visits [m² s_i A(i,next)].

Integrate a switch site occurring once against a free uniform angle and the term cancels. Under the actual angular density, hold all other angles fixed. For any nonzero integer imbalance d at that site, periodic integration by parts gives

    |E[exp(i d θ_z) | rest]| ≤ α s_z / |d|.

A single visit has |d|=1. This bound also covers multiple visits with net charge. Completely balanced loops are angular constants and require no activation. Keep their factors in the radial measure.

Use the [previous positive mixture](../../LAW-0193/disk.md) on the other loops. Given θ activate independently with probabilities 1−exp(−b_loop−Φ)≤b_loop+Φ≤2b_loop. The mixture is exact by expanding exp(Φ)=exp(−b_loop)[1+(exp(b_loop+Φ)−1)]. Given the active set, separate angular shifts of disconnected components preserve the density. Join the switch sites of each odd Q insertion into one edge. Its unit net charge kills disconnected terms. A shortest connection consists of l active loops between these two insertions, possibly l=0. Nonadjacent walks have disjoint switch supports.

For a specified shortest chain first enlarge its probability to that of all its loops active. Conditional independence applies before averaging over θ. Bound even positions by 2b_loop. Odd positions are pairwise disjoint. For each choose one imbalanced site. Its conditional expectation of b_loop+Φ is at most (1+α)b_loop. All other remaining factors are nonnegative and independent of this coordinate as functions, so successive conditional inequalities apply under the original angular law. No independence of the angles is asserted. It follows that the chain pays at most ∏(2t b_loop) for

    t ≥ sqrt((1+α)/2),    α≤1.

One unpaired odd loop also obeys this bound. For α>1 take t=1 by the absolute bound instead. This argument never sets a singly visited switch to zero inside an already conditioned active cluster. The direct Wick term uses the absolute bound.

## 3. Keeping both switches at a shared site

Mark one common switch site at each adjacent intersection. The l+1 marks are distinct since nonadjacent supports are disjoint. Split each insertion into two arcs there, and each intervening loop into two arcs between marks. Summing over the incoming position cancels 1/h by cyclic relabelling. The two arc lengths specify the outgoing position. The two flavors and activation cost give 4Nt m⁴ per loop. The two insertions together give m⁴. Retain a factor s_z² at every mark and keep the nonadjacent disjointness including the marks. Drop parity and all shortest-chain selection rules except those disjointness restrictions. Thus every remaining arc sums A, A m²s A, and so on, with forbidden internal switch sites imposed by the other walks. Ordinary charged hops can still pass through them.

For fixed U, angles and all other radii integrate the derivative of s times the conditional density. Boundary terms vanish. Consequently

    2N E[s⁴/(1−s²)] + 2Nm⁴ E[s²]/g = 2 + E[s ∂s ℓ].
    E[s⁴] ≤ 1/N + 3/20000 ≤ u⁴.

Thus E[s^j]≤u^j for j=1,…,4 by Hölder, also after any marginalization of the conditioning variables.

At mark z at most four arcs can make optional internal visits there, all in the two incident walks. For fixed other arcs and radii, setting s_z=1 for optional visits costs ≤1+δ times the sum with visits forbidden, δ=m²D(0)≤.01. In detail, let R be the inverse with z and the other forbidden switches omitted. Reinsertion adds m²R(x,z)R(z,y)/(1−m²R(z,z)). The first-hit decomposition gives R(x,z)R(z,y)≤R(z,z)R(x,y), and the fully reinserted diagonal is ≤D(0). Apply this separately to the incident arcs, forbidding z thereafter. The two mandatory factors remain unchanged. Iterating over marks costs at most

    H = (1.01)^4 u²

per intersection after conditional averaging. This step avoids using a fourth moment to pay for a possible sixth power.

Chronologically erase loops on the remaining internal switch sequence of each arc. The excursions summed before the last departure from each retained site cost at most 1+δ by the unrestricted return series. Each remaining site occurs at most four times across erased arcs by disjointness. Apply the moment inequality site by site and then drop disjointness. This replaces internal radii by q=1.01u. The direct term has just two arcs. With J(x,y)=[(Δ+m²(1−q))⁻¹(x,y)]² pointwise, the resulting positive matrix series is

    |C| ≤ J + Nm⁴H J Σ_{l≥0}(4Nt m⁴H J)^l J.

All averaging uses the true radial marginal. Chain connection probabilities have already been bounded before these comparisons.

## 4. Signed tilt and support

Take γ=2mr, b=m²(1−q)−sinh²(γ/4)>10⁻⁵. The signed row tilt exp(γ(time_y−time_x)) multiplies under concatenation. By the positive series and Parseval its J row is bounded by the momentum integral of |Δ(k+iγ e₀/2)+m²(1−q)|⁻². The temporal shift reduces the real part by at most sinh²(γ/4), so the integral is at most the return sum of (Δ+b)⁻². With z=1.5/(1.5+b),

    B ≤ (4/9) Σ_{j≥0} (j+1) p_j⁴ z^j
      ≤ (4/9)[1+(log(1+1.5/b)+2)/4] ≤ 2.

The checker tests exp(12)>150001 by a partial sum. The tilted row of |C| is at most B+Nm⁴H B²/(1−c) for c=4Nt m⁴H B<1. Pass to a stationary positive-transfer limit by finite subsums. Any positive spectral bin below γ by a fixed margin would contradict this uniform exponential bound at long lag. As M≤2m, the displayed r is conservative.

**Post-plan large N control, certified inequalities.** For 1024≤N≤90000 take u=(1/N+3/20000)^(1/4) and t=1. Then q decreases while Nu² increases. The two endpoints suffice to verify r=1.801 and c<.96 throughout. At 100000 the same comparison with B=2 fails. There is no conclusion for unlimited replicas.

## 5. Follow-up on local electric work

**Certified inequalities with the [open-box meter assumptions](../../LAW-0193/meter.md).** At zero Wilson coefficient compare the relative entropy of the link marginal to Haar. It is ≤ sup log W − E_Haar log W for the integrated matter weight W. Normalize the bare disk product law to probability. Per flavor, replica and corner the ceiling on log W is

    −log(1.5)+Σ_{j≥1} p_j⁴/j < −log(1.5)+.248.

Indeed the absolute trace expansion about 1.51 I for the full precision is dominated by flat links and maximal real switches. The two resulting precisions are Δ and Δ+2m², each bounded below by Δ. Killing only decreases the flat closed-walk sums. The verifier counts 50 returns directly and bounds the tail by 1/(8·50²).

For the Haar floor first use Jensen in the disk variables. The inequality −log(1−x)≥x retains the first trace around 1.51 I. The off-diagonal switch trace vanishes. In a face of dimension h, summing the identical shortest-path pairs alone gives an expected diagonal contribution of at least 1/81 per subset divided by h! in K_U/1.5. Indeed there are 2^h incident faces, each path coefficient is 1/(2^h h!), the weight is 2^h/81 and all other Haar path products have expectation zero or one. This uses every incident transport including exterior faces. Keeping h=0,1,2 gives a floor of −log(1.51)+(150/151)·8/81.

Thus for N≤128 the entropy is below 41V. Under Haar the temporal plaquettes are jointly independent by temporal gauge on an open box. Their count is at least 48V, so the cosine generating bound exp(t²/4) implies a mean below 15/16. The prior pressure-secant estimate at Wilson coefficient 256 gives 256(1−mean)≤2+5+41/96<8. Strict pressure convexity and axis symmetry give unique finite-box calibrations for both 15/16 and 31/32. At 256 replicas this entropy test is insufficient. Persistence of either work reading in a homogeneous limit is an additional assumption.
