# How long can a finite receiver wait?

These exploratory bounds arose in mathematical review. They address the lack of a deadline in the stationary result. The evolution parameter τ=Jt/ℏ is used here to test the generator, never as a stopping instruction for the receiver.

## An origin-independent window on a uniform path

For the N=2L site active rail with unit hopping and zero offsets, put qⱼ=jπ/(N+1), aⱼ=√(2/(N+1)) sin qⱼ, λⱼ=−2 cos qⱼ, j=1,…,N. Let P denote the right-half projector in the sine eigenbasis. By reflection and P²=P, Pⱼⱼ=1/2 and Σₘ≠ⱼ |Pⱼₘ|²=1/4.

Averaging a cross term on **any** interval of length T gives a factor of modulus at most 2/(T|λₘ−λⱼ|). Concavity gives sin((qₘ+qⱼ)/2)≥sin qₘ/2, and the chord bound gives sin(|qₘ−qⱼ|/2)≥|m−j|/(N+1). Thus |aₘ|/|λₘ−λⱼ|≤√((N+1)/2)/|m−j|. Cauchy–Schwarz on each off-diagonal row, Σₘ≠ⱼ 1/(m−j)²≤π²/3, and Σ|aⱼ|≤√N yield

$$\left|\frac1T\int_{s}^{s+T}F(\tau)\,d\tau-\frac12\right|\le
\frac{\pi}{T}\sqrt{\frac{N(N+1)}6}.$$

In every window of length at least 11(N+1), mean F exceeds 3/8. Since 0≤F≤1, at least 1/6 of that window has F≥1/4. Multiplying by the unconditioned eligibility Q gives a lower bound on all preparations, with no choice of a peak instant. At four independent forecasts the mean motor weight in each such window exceeds 20.82%. This is an analytical opportunity bound. It neither counts events nor installs a clock. [Direct interval sums](windows.csv)

For any nearest-neighbor path from site zero let Rⱼ be the norm on sites j and beyond. Cut the edge entering that tail and integrate the source with unitary tail evolution. Then Rⱼ(τ)≤|hⱼ₋₁/J|∫ Rⱼ₋₁ over the elapsed interval. Iteration gives R_L≤|τ|^L ∏|hᵢ/J|/L!. No exact light cone follows. The shortest path gives a nonzero coefficient of order L if all links are present.

## A mirror that transfers arbitrarily slowly

Alternate weak a and strong 1 links, first and last weak, 0<a<1. This preserves reflection and connectivity. On zero-based sites the normalized vector z=cΣⱼ₌₀…L−1(−a)ʲ|2j⟩ has residual norm c a^L, by cancellation at every interior odd site. Its right tail has norm at most a^⌈L/2⌉. The initial endpoint splits as c z plus a perpendicular remainder of norm at most a. Integration of the residual gives

$$\sqrt{F(\tau)}\le a+a^{\lceil L/2\rceil}+|\tau|a^L.$$

Thus even links no weaker than 1/4 allow exponentially long periods of low occupancy in an otherwise perfectly mirrored apparatus. At L=89, a=1/4 the central splitting is approximately 4.894×10⁻⁵⁴ J. Routine diagonalization returns an incorrect dephased value near .03125 because it cannot resolve the doublet. The theorem requires exactly .5. A 180-digit endpoint recurrence checks the splitting and the two half masses of the central mode. [Raw and adopted results](rail.csv) · [Precision audit](precision.log)

## A tiny static defect can change the limit

Shift only the last site by εJ. Removing the launch site gives an inner matrix D of L−1 unit dimers plus a perturbation of norm at most a, coupled by a vector u of norm a to the shifted endpoint. The gap of D from zero is at least 1−a. Bipartiteness gives u†D⁻¹u=0. The scalar Schur complement is ε, so the inverse of the launch-deleted matrix has norm bounded by

$$B=1/(1-a)+[1+(a/(1-a))^2]/|\epsilon|.$$

On the codimension-one space with launch amplitude zero the full generator therefore has norm on each unit vector at least 1/B. There can be at most one eigenmode strictly within this energy radius, since a two-dimensional span would intersect that space. If a^L B<1 the residual of z proves existence. Its component outside that mode has norm at most a^L B. Subtracting the near mode's common phase costs at most twice this in norm. The right amplitude is consequently bounded at **all** parameters by a+a^⌈L/2⌉+2a^L B. A rounded-up bound on occupation is 0.062501 for all four tested lengths at a=1/4 and ε=10⁻⁷. The resolved averages are about 0.03125. The benchmark is sensitive to the order in which symmetry, precision and observation window limits are taken.
