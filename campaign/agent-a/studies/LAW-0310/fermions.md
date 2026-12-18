# What survives coupling to the same connection?

[Prior fermion](../LAW-0309/fermions.md) · [Contact samples](plaquette.log) · [Chain tests](chains.py) · [Results](chains.log) · [Independent challenges](attacks.md)

## The single mean cone is conditional

In 1+1 flat spacetime, $u=t+x,v=t-x,\lambda=\rho/2$. Multiply each LAW-0309 chiral cover entry λu or λv by its transporter T. Frame covariance is exact. On any pure gauge this is unitary equivalence. For an open link dressed by its **own** inverse the mean is also exactly the previous one, with transform $H_2(st/\lambda)/(2s)$ and its opposite, where $H_2(z)=\int_0^\infty x e^{-x}/(x+z)\,dx$. This cancellation makes even real flux invisible. Independent endpoint gauge averaging kills the bare mean. No gauge-invariant interacting pole follows from either result.

A more sensitive test uses the *other* null corner as the return route for a single axial cover. All internal marks in the rectangle are absent by the cover condition. Points left of the rectangle are traversed at identical v on the two sides and cancel. Thus this dressed signal also retains the free pole in the event-mark model, even though multi-cover loops change. For an independent continuum area process instead the relative conditional mean is exp(−σuv/2). The void exponent shifts from λ to λ+σ/2 with unchanged numerator. The same branch persists with rescaled residue λ/(λ+σ/2). These statements concern supplied line dressings. They do not count physical quarks. No sea fermions, Ward identities for dynamical currents or backreaction have been derived.

## The cap fails twice

The ungauged anticommutator C=R+R† has zero diagonal. Any single nonzero block λuT forces a negative eigenvalue by compression, and requires contact $b\ge\lambda u$ for bI+C to be positive. Fix h in physical null units and replace u by min(u,h). For real t>0 the Laplace transform

$$\frac{\lambda}{2}\int_0^\infty\frac{\min(u,h)e^{-su}}{t+\lambda u}\,du$$

grows only as $(h/2)\log(1/s)+O(1)$ as s decreases to zero. This follows by subtracting h/u in the integrand after including λ, for u≥h. The smooth choice $u e^{-u/h}$ instead shifts s to s+1/h, making the zero-frequency limit finite. Both lose the massless pole at fixed h and privilege a boost frame. Letting h diverge changes the premise.

**Contact scaling, analytical.** At fixed density in an expanding square of mean m, the raw required b is at least a constant times √m with high probability. In any fixed fraction of the u-range, consecutive points in v-order form a cover and independent disjoint pairs have a fixed positive chance of an order-one fraction of the side in positive Δu. For an upper bound on the raw case one needs control of the maximum weighted degree. A conservative bound used here is $O(\sqrt m\log m)$, not a sharp upper scaling. Indeed for any vertex the future out-degree conditional on the quadrant population is a record count of a uniform permutation. Its exponential moment at log 2 is at most n+1 on n events. The same argument for the past, a union bound over events and Poisson concentration give maximum degree $O(\log m)$ with high probability. The block row sum controls the operator norm for arbitrary unitary transports. For bounded weights this gives **O(log m)**.

A stronger obstruction than the single-link test survives both caps. Tile the square by fixed size disjoint boxes. Within one box require k points in each of two small diagonally separated subrectangles and none elsewhere. Require each subrectangle to be an antichain, of conditional probability 1/k! each. All k² cross edges are covers even in the full order. Choose separation so the chiral weights are bounded below by w>0. For a pure gauge the constant opposite-sign vectors on the layers give the Rayleigh numerator at most $2kb-2k^2w$. Thus **b≥kw** (Lean and Z3). The same obstruction applies to the axial field when the local box is free of nonidentity marks, after removing exterior frames, for mixtures with an identity atom. For fixed boxes the Poisson probability is $e^{-c}a^{2k}/(k!)^4$ for positive constants a,c, absorbing the identity fraction into a. Taking $k=\lfloor\gamma\log m/\log\log m\rfloor$ for any $0<\gamma<1/4$ makes the expected number of good boxes diverge. Independence gives occurrence with probability tending to one. Hence no fixed positive contact even for the smooth taper. This brackets the typical maximum between order log m/log log m and log m for these bounded cases. The scaling statement is for growing area, not fixed area refinement.

Numerical check, 12 samples per size with ρ=1 and h=2, maximum over both chiralities per sample, mean ± sample SD. These are pure-gauge thresholds. Transport checks use a nonzero embedded Abelian curvature separately.

| Expected count | Raw | Hard cap | Smooth taper |
|---:|---:|---:|---:|
|128|13.57 ± .96|4.89 ± .39|1.68 ± .13|
|512|32.85 ± 4.19|6.23 ± .32|1.93 ± .10|
|2048|73.34 ± 3.87|7.17 ± .33|2.16 ± .12|

B's #658 numerical growth is consistent with this lower bound. Its fitted exponent is not used as a theorem.

## A positive alternative and a measurable obstruction

For a four-site diamond insist on normalized diagonal blocks I, zero between spacelike b,c and four link amplitudes $aU_i$. Let P,Q be the two unitary transports. Eliminating b,c gives diagonal Schur blocks $(1-2a^2)I$ and off-diagonal $X=C_{da}-a^2(P+Q)$. Positivity is equivalent to

$$2a^2\le1,\qquad \|X\|\le 1-2a^2.$$

At saturation the endpoint block is forced to (P+Q)/2 and its color-averaged squared norm is $(1+\mathrm{Re\,tr}(P^\dagger Q)/3)/2$. Supplying an orthogonal arm marker while zeroing recombination cannot preserve the same calibrated blocks unless the sum vanishes. Total darkness is possible for opposite U(1) phases. SU(3) center rotation instead gives intensity 1/4. At a=1/2 zero endpoint is allowed. [Matrices](controls.log) include a broken marker case with minimum eigenvalue −.4141. This is a local CAR consistency test. Adjacent diamonds can share arms, so it is not a general routing prescription.

**Global construction.** Use the 309 rank chains. For n events, $M=\lfloor n^{1/5}\rfloor$. Form M longitudinal by M² transverse rank bins. In cell (i,k), sort by longitudinal rank and assign each site the label (k−i,within-cell index). Each label forms an increasing chain of length ≤M. Exchange axes for the opposite chirality. Use the *same* [axial field](loops.md) on both sets. Let Vᵢ be cumulative transport from the chain start along successive comparisons, generally longer than covers. Put $C_{ij}=V_i V_j^\dagger$ on a common chain, zero elsewhere and between chiralities. The Gram form is positive, diagonal I, spacelike blocks zero. Half occupancy gives a positive state on the quotient. It assumes a mixed state, a chirality comparison at corners and global ranks, without a vacuum selection rule. Each nonempty chain has three eigenvalues equal to its length, other modes null. This is a different algebra from the capped cover hop.

A loop can be read by alternating four such spin-resolved blocks around a diamond. Search by geometry alone for two horizontal chains intersecting two vertical ones in the required order with spacelike middles. Pure gauge gives one and independent local frame changes preserve the trace. The independent-field control gives the second chirality fresh marks in a common axial frame. Compare per-realization means, without treating overlapping cycles as independent.

| M | Cycles in 8 orders | Common field | Independent | Full weak test | Restricted central half-side | Rebuilt |
|---:|---:|---:|---:|---:|---:|---:|
|4|222|.937|.699|.821|.1095|.1012|
|6|3634|.888|.745|.864|.1119|.1064|
|8|25141|.942|.887|.893|.1135|.1096|

Use law B with p=1/n, fixed n=M⁵ and unit nominal tension-area. Weak tests average both chiralities with constant probes, normalized by nM and color dimension. Compare to 1 and 1/8, the latter from the two longitudinal and one transverse integrations, using local normalization times 1/8 on rebuild. [All cases](chains.log) include M=2,3 geometry and M=4,6,8 transport. The scatter is large since only order one mark is active. These are diagnostics, not significance tests.

## Why the weak and operator limits disagree

**Analytical weak bound.** In the straight reference frame compare the bilinear sum against the null kernel $\int f(x,y)g(x',y)^*\,dx\,dx'\,dy$ for bounded Lipschitz probes on a unit square. First remove transport. Each cell has mean M² at n=M⁵ and standard deviation ≤M by hypergeometric sampling. For each longitudinal pair the matched count is the smaller cell population, within 2M in mean absolute error of M². There are at most M⁴ cell pairs and at most order M³ missing at transverse boundaries. Dividing by nM gives expected error O(1/M), also in RMS by the triangle inequality for second moments. The bin and transverse drift errors are O(1/M). Replacing true coordinates by empirical ranks is smaller by uniform empirical concentration. The same estimates use n/M³ for general n.

In the horizontal axial frame, between chain sites the contributing marks lie in a transverse band of width ≤1/M in ranks. For the opposite chirality first remove the vertical product from the bottom to each site. Successive residual factors then use disjoint horizontal increments, each a product of inverse marks in its strip below the previous vertical coordinate. In either frame at most $K_*=n/M+2$ distinct marks contribute to a pair. The normalized mean square Frobenius error for k marks is $2(1-q_3^k)\le 2K_*(1-q_3)$. Even uniformly bounded adaptive weights therefore give O(1/√M) RMS transport error at fixed n(1−q₃).

For fixed probes independent of marks improve this to O(1/M). The bias is bounded by $K_*(1-q_3)$. If mark j enters fraction $b_j$ of the nM ordered-pair budget, $\sum b_j\le K_*$ and $b_j\le2/M+4/n$ by counting first endpoints within one transverse band on either side. Replacing one mark independently changes each affected unitary product by the same Frobenius norm. The conditional Efron–Stein variance in normalized Frobenius norm for unit-bounded probes is at most $(1-q_3^2)\sum b_j^2$. These estimates persist for fixed fractional subwindows using inherited frames and local ranks, with empirical fluctuations in the number of global ranks crossed. For example, conditional on the included points, exterior points have uniform density on the complement, so the second moment of the additional band population is O((n/M)²) by the binomial moment formula and uniform spacing moments. A growing physical window needs separate control of σA/M. Fixed-density expansion is not guaranteed to converge.

**Failure in operator norm.** Restrict the global C/M to a lower transverse strip of fixed fraction b and compare to a rebuilt C′/m with $m\sim b^{1/5}M$. Both are positive contractions X,Y on the same sites. Traces are 3n′/M and 3n′/m. The same missing-pair estimate, now with a strip boundary cost O(1/(bM)), gives $\mathrm{tr}(X^2)/\mathrm{tr}X$ and its Y counterpart tending to one in probability. Thus for any fixed small δ the number of Y eigenvalues above 1−δ is at least $(1-o(1))\mathrm{tr}Y$. The number of X eigenvalues above δ is at most $(1+o(1))\mathrm{tr}X$, by bounding the excess using tr(X−X²)/δ. The ratio of traces tends to $b^{-1/5}>1$. Intersect the high Y subspace with the low X subspace. The operator discrepancy is at least 1−2δ with high probability and at most one. This proves convergence to **one** irrespective of the link rotations. At M=16 and n=1,048,576 the ordered eigenvalue lower bounds were .611 for b=1/2 and .625 for b=1/32. The thin-strip finite trend is nonmonotone and not evidence of its asymptote by itself. A choice of laboratory window still determines the available modes.
