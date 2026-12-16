# Subtracting the full static cost still leaves a scalar gap

**Proved finite steps and certified constants under a Gaussian path reduction.** Even after removing the distant spectator and an additional full static self-energy δ measured by the [same photon](../static/README.md), a unit scalar with nonnegative bare mass squared retains a cost that diverges at fixed soft electric strength. No negative mass counterterm or stabilizing quartic is included. There is a separate bound on momentum differences for a photon with a nonzero high-frequency contact.

[Original design](plan.md) · [Static extension after #439](slice.md) · [Lean](Perimeter.lean) · [Z3](verify.py) · [Floor](scores.csv) · [Momentum](window.csv)

## Which perimeter cancels?

On an infinite hypercubic lattice take spatial pitch a, temporal pitch h=ηa, and a Gaussian photon with D=C+q/X+∫dβ(s)/(X+s) as in [static](../static/README.md). Work in the quenched approximation. For a scalar of mass m set ν=6+2/η²+(ma)². Expand the dimensionless nearest-neighbor inverse in walks with initial factor 1/ν, weight 1/ν per spatial step and 1/(η²ν) per time step. Each carries the product of unit link phases. Walks include all reversals and both frequency signs. Take m>0 for absolute spatial sums.

Complete a walk from (0,0) to (n,x) with spatial endpoint fluxes at 0,n. Use the lattice gradient of the three-dimensional point Green function centered at each endpoint, with signs canceling the divergence of the path. These are the Coulomb dressings. Gauge transformations vanish at infinity. Equivalently include a static opposite charge at y with the same dressings and return contour in both readings. For total current J−S the exponent is

    −(J,DJ)/2 − (S,DS)/2 + (J,DS)

with link and volume factors implicit. The spectator self-term cancels **exactly** at every fixed n in a ratio, even before the sum over paths. The cross term remains at finite separation. For any fixed paths the translated cross term vanishes as |y|→∞ by the Fourier decay of an integrable product (Cauchy–Schwarz in the covariance norm). Each dressed path has finite norm at fixed length, since the spatial endpoint gradient gives at worst an integrable 1/p² after the longitudinal cancellation. For fixed n and spectator the divided integrand is bounded by exp[(S,DS)/2], independent of y. First take infinite volume, then separate y before sending n to infinity. Free walk domination gives the factorization for m>0. A spectator attached to the walk itself changes the result.

Write G(x,n) for the separated tag and G_P(n) for its spatial Fourier sum. For a common preparation and identical endpoint pairs use the same set of x in each channel, changing only the projection. The double ratio

    R(P,T)=G_P(2n)G_0(n)/[G_0(2n)G_P(n)],     T=nh

cancels any common nonzero attenuation at each time and constant channel efficiency. [Lean](Perimeter.lean) proves the cleared identity and the uncanceled cross term. No ratio can be read from two missing signals. The [detector audit](../order/README.md) quantifies this problem. Endpoint choices can change the observable.

## The minimum static energy on a time slice

Denote the integer oriented hop counts by J₀ on temporal links and J on spatial links, incorporating the fractional endpoint dressing only in J. Use lattice Fourier derivatives with moduli w and p in time and space respectively. Conservation implies |J|²=|J_T|²+w²|J₀|²/p², where J_T is the spatially transverse part. The positive action in the Gaussian average is

    ∫ D(X) [η² |J₀|²+|J|²] / (2ηa²),    X=(p²+w²/η²)/a².

All integrals here use normalized Fourier measure. For a pole with z=a²s the longitudinal coefficient after factoring out η/2 is

    (p²+w²/η²)/[p²(p²+w²/η²+z)] ≥ 1/(p²+z).

For contact C the temporal piece alone suffices. The resulting temporal quadratic is diagonal in time. Every slice between endpoints carries an integer distribution of total charge one, regardless of backward hops.

**Analytic minimum lemma.** In the Yukawa kernel g(z) let its diagonal be u and its nearest-neighbor entry v. A nonnegative random walk expansion and the maximum principle bound all distinct-site entries between zero and v. The Green equation gives 6v=(6+z)u−1. For z>0 the derivative of 6v/u is 1−⟨(p²+z)⁻²⟩/u²≤0 by variance. Continuity at zero gives v/u≤1−1/[6g₀(0)]<1/2. Also (12+z)u≤12g₀(0)<4 by pointwise comparison. For an integer unit distribution of squared norm at least five, the eigenvalue bound 1/(12+z) gives energy above u. If any entry has absolute value at least two there is at least one other nonzero term. Otherwise norm below five requires either a single site or two positive and one negative site. The latter costs ≥3u−4v>u. Thus the unique minimum up to translation is a point charge. The contact minimum follows from ΣJ₀²≥1. A fractionally split charge can evade this lemma. Lean and SMT check the finite inequalities.

Summing the static minima gives exactly Tδ as a lower bound, including every massive pole. This uses the measured half plateau, without fitting the tag. It is an additional subtraction beyond the common spectator.

## The residual cannot be zero

The remaining transverse action is at least d‖J_T‖² with

    d=[C/a²+q/(12+4/η²)]/(2η).

Repeat the [earlier stopping argument](../../LAW-0201/transfer/README.md) in the time direction. Retain the even-step skeleton. Just after the first even step at height ≥4j inspect two steps for j=0,…,floor(n/4)−1. Starts have heights 4j or 4j+1. Select orthogonal spatial turns. Their two routes have equal weight and alter the oriented plaquette circulation by four. Spatial gradients have zero circulation, including the endpoint dressing. At least one route has absolute circulation ≥2 and hence transverse squared norm at least one on these four links by Cauchy–Schwarz. The selected plaquettes are at different times. Other inspected turns cannot change their circulation. Conditional averaging therefore costs at most (1+exp(−d))/2 per turn, regardless of other traversals.

Tilt the temporal steps by exp(±y), 0≤y<y₀=2 asinh(hm/2). The total step weight (6+2cosh(y)/η²)/ν is less than one. Unused probability kills the walk. There are 24 ordered spatial turn choices each with probability 1/ν². The two steps after each stopping point are fresh, and a swap leaves future stopping points unchanged. Summing the remaining suffix freely costs at most a geometric constant K(y) independent of n. Restore the tilt for the prescribed endpoint. Thus

    |G_P(n)| ≤ G_0(n) ≤ K(y) exp(−yn−nhδ) θ^floor(n/4),
    θ=1−12[1−exp(−d)]/ν².

Taking the time decay rate first, then y↑y₀, gives the main result for any visible positive spectral edge or lower exponential decay rate

    E(P)−δ ≥ [2 asinh(hm/2) − (log θ)/4]/h.

For massless bare input the same estimate at fixed spatial endpoint uses y=0 and transience in four dimensions. The displayed momentum sum proof assumes m>0. For P=0 the straight path gives an upper rate after static subtraction of log(νη²)/h. [Results](scores.csv) give the slightly looser upper with (b−q)g/(2a) added. All energy columns use 10⁻⁹ ticks. For η=1, m=1 and Maxwell q=1/8 at a=2⁻¹², δ≈64.699 and **E−δ≥1.748810769**. The free term is just below one. At fixed η and m the residual grows at least as a positive constant divided by a. The contact rows cap d at 120 to round conservatively. This argument is independent of a positive spectral interpretation of the quenched path sum. It concerns the stated correlator. A fermion spin factor invalidates the positive walk estimate.

Increasing m from m₁ to m₂ at fixed field reduces each term by (ν₁/ν₂)^(length+1) with length≥n. Thus when the two zero-momentum decay rates exist their difference is at least log(ν₂/ν₁)/h. This modest bound does not infer the renormalized mass derivative. At q=C=0 with no massive remainder the free energy is 2 asinh[η√((ma)²+p²)/2]/h. The final columns of scores.csv give its P=1,2 changes. A return chosen to retrace each actual walk sets its phase to one and recovers this free answer, at the cost of changing both the dressing and the question. A finite spectator retains the interaction term. No fixed-distance factorization is asserted.

## A momentum test insensitive to every common rest shift

**Certified for C>0.** An endpoint Coulomb gradient has norm squared g=g₀(0) and each component is bounded by 1/6 by the dipole maximum principle and the origin Green equation. For n>0 the two endpoint dressings lie on disjoint slices. Adding an integer link flow j to any of their entries B increases the squared norm by j²+2Bj≥2j²/3. All paths to x≠0 have net spatial norm squared at least one before dressing. With d₀=C/(2ηa²), the off-site sum divided by G(0,n) is at most

    ε(n)=ν/(ma)² · exp{ n[log(νη²)+bηg/2] − 2d₀/3 }.

Indeed the summed free weight is ≤1/(ma)². The straight walk in the denominator pays precisely d₀(η²n+2g) for contact, shared as a lower bound by all paths. Its other cost is at most bηng/2 by the massless upper covariance. The estimate worsens if C=0. By reflection, 1−2ε(n)≤G_P(n)/G_0(n)≤1. This yields |log R|≤−log[1−2ε(2n)] whenever ε(2n)<1/2.

[Window certificate](window.csv) tests every dyadic k=8…80, a=2⁻ᵏ. First is the first k with log ε(2n)<−32. For the vertex at η=m=1 and T=1,4,16,64 these are 33,35,37,39. At successful rows |log R|<3×10⁻¹⁴ for **all** P. For a positive spectrum let f be the fraction of G_0(n) at its lowest energy E₀. Then R≤exp[−(E_P−E₀)T]/f. Hence a gap at least .99 times the target √(m²+P²)−m needs the tiny f upper bounds in the last columns (10⁻¹² ticks). At T=64, m=1, P=2, f≤10⁻¹². This is a conditional overlap exclusion. At k=64 the growing window T=a^(−1/2) initially failed to certify. The growth rows give η,m,k, decision and log upper, retaining the misses. Analytically the negative a⁻² term dominates a⁻³ᐟ². An isolated edge with nonvanishing fraction cannot have a fixed positive momentum gap on these windows. The order of limits matters. Arbitrarily delayed visibility remains possible. Maxwell alone is inconclusive for this second estimate.

At infinite separation two independently dressed tags factor by the same translation limit. Their free-of-mutual-interaction threshold, if defined from the sum of the one-body decay edges, is bounded below by twice the scalar floor at every total momentum. Even after subtracting 2δ it diverges. This is a separated channel bound, not a proof of spectral completeness or a measured breakup energy in a dynamical sea. See [loop audit](../loops/README.md) for the change of hypothesis.
