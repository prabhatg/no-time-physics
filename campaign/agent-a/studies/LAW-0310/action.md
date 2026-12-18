# When is a diamond a gauge plaquette?

[Protocol](review-plan.md) · [Simulations](plaquette.py) · [Raw results](plaquette.log) · [Small orders](controls.log) · [Formal checks](Gauge.lean)

## Two meanings with different continuum limits

Use the very same order on which the signed gravity kernel counts interval populations and the fermion propagates. Give each oriented cover a U(1) phase or SU(3) matrix T and its reverse the inverse. For two distinct two-cover paths P,Q between common endpoints, write W=P⁻¹Q. With G at every site, T'ₙₘ=GₙTₙₘGₘ⁻¹. Intermediate frames cancel and W is conjugated at the source. Thus

$$S=\beta\sum_{\{P,Q\}}(1-\mathrm{Re}\,\mathrm{tr}(W)/D)$$

is invariant for either group of matrix dimension D. Lean proves conjugation and class-function invariance, including noncommuting factors. Count each unordered pair once. Call a face **strict** if only its two intermediate events are in the open interval. The **all-pairs** action uses every pair even in a larger interval. Both fit the same four-edge description. This difference matters more than a finite coupling adjustment.

**Analytical mean on a background.** Supply straight chords, a smooth connection and a flat null rectangle of physical area A with coordinates normalized to the unit square, dV=A dx dy. Take U(1) curvature F in phase per physical area or a Hermitian commuting SU(3) curvature including the coupling. For constant F the deficit of a polygon of physical area a is $J(a)=1-\mathrm{Re}\,\mathrm{tr}\exp(iFa)/D$. Let endpoint separations in the normalized chart be r,t, B=Art, z=ρB. In their own unit rectangle the middle events are $(s,v+e),(s+d,v)$ with d,e positive, $s+d,v+e<1$. Their loop encloses a=B(d+e)/2. Ordering by the first coordinate already removed double counting.

Conditional on these four points, the forbidden area fraction for the other Poisson points is L=1 for strict faces, and for all pairs

$$L=1-s(1-v-e)-(1-s-d)v-de.$$

This subtracts the three rectangles incomparable to both points. The endpoint and two middle-event intensities, followed by the void probability, give the exact mean

$$\mathbb E S=\beta\rho^2 A^2\int_0^1\!\int_0^1(1-r)(1-t)z^2
\int e^{-zL}J(B(d+e)/2)\,ds\,dv\,dd\,de\,dr\,dt.$$

For a varying field keep the basepoint integral in place of (1−r)(1−t), evaluate the actual ordered chord loop inside and integrate with the same void factor. This expectation of a background action is distinct from the gauge path integral.

**Strict.** Put $F_2=\mathrm{tr}(F^2)/D$. The quadratic term uses the exact second area moment

$$k=\int_0^1\!\!\int_0^1 (1-d)(1-e)(d+e)^2/4\,dd\,de=5/144.$$

With μ=ρA the quadratic action per area is

$$\frac{\beta k F_2}{2\rho}\int_0^\mu z^4 e^{-z}
[(1+z/\mu)\log(\mu/z)-2(1-z/\mu)]\,dz.$$

The bracket follows by integrating $(1-r)(1-z/(\mu r))/r$ from z/μ to 1. The integral equals $24\log\mu-24(2+\psi(5))+O(\log\mu/\mu)$, by the gamma integral and its derivative. Thus the leading term is **5β log(μ) F₂/(12ρ)**. [Exact rational calculation and numerical integral](plaquette.log) give the dimensionless normalized coefficient .285 at μ=65536. The asymptote .4167 converges slowly. Lean checks the moment arithmetic and the propagation of a remainder bound, not the integral.

For bounded smooth curvature and fixed window, either separation exceeding a fixed ε replaces the logarithmic range by at most $2\log(1/\epsilon)$ up to bounded terms. Its relative weight vanishes. On the remaining small polygons a radial gauge about a corner makes the leading holonomy the curvature flux, with error bounded by a constant times area times the diameter plus higher flux powers (integrate curvature transported along radial spokes, then expand the ordered exponential). Convexity and the two triangular fans avoid an aspect-ratio singularity. First refine at fixed ε then take ε to zero. The same leading logarithm multiplies the local integral of F₂, including smooth non-Abelian curvature. Boundary layers have vanishing relative volume. To obtain the convention $\int F_2/(2g^2)\,dV$ choose $\beta\sim6\rho/[5g^2\log(\rho A_*)]$ with any fixed reference area A*. This recovers a classical electric term in 1+1 **in the mean**. It gives neither concentration nor unitary time evolution. Fixed β loses it. Counts fix no g.

**All pairs.** The same calculation has a qualitatively different saddle. Write the allowed fraction as a dot product of probability triples (s,1−s−d,d) and (1−v−e,v,e). L vanishes only at the three matched vertices. Near d=e=1 use the four off-vertex coordinates. Then L is their sum plus quadratic corrections and a→B. Scaling each by z, the integral times $z^4$ tends to J(B). At the other two vertices a→0. Outside their neighborhoods the contribution decays exponentially. In each neighborhood L is bounded below by half the sum of off-vertex coordinates. Consequently $\int e^{-zL}\le C/(1+z)^4$ and $J(a)\le C_F B^2$ supplies domination even at small B. For constant commuting fields the full fixed-window limit is

$$\lim_{\rho\to\infty}\frac{\mathbb E S}{\beta}
=A^2\int_0^1\!\!\int_0^1 (1-r)(1-t)\frac{J(Art)}{(Art)^2}\,dr\,dt.$$

At quadratic order this is **A² F₂/8**, a macroscopic rectangle response. For varying curvature the surviving loop follows all four null sides and correlates fluxes at separated locations. No constant local Maxwell normalization fits different windows. This explains why adding every available four-edge plaquette can make locality worse. These limits are analytical, without a claim of a theorem for generic 3+1 orders.

## Does the plaquette measure give the area law?

Take independent Haar prior on covers and weight by exp(−S). Use actual upper and lower cover paths of a planted interval as specified in [the loop test](loops.md). The benchmark conditional on n interior points is $q^n$, so Poisson averaging gives $\exp[-\rho A(1-q)]$. It uses the full interval as the target area. At n=1 the paths already coincide. At n=2 the mean is $(1+r)/2$ with $r=I_1(\beta)/I_0(\beta)$ for U(1), because a single independent loop angle has density proportional to exp(β cos θ). Match q=.95 at n=2, giving r=.805, β≈2.93419.

[Exact enumeration](controls.py) of all six orders at n=3 gives a chain, two diamonds with tails, two pentagons with **no** face, and one three-arm interval. On either pentagon the Haar integral of a single uncovered link kills the fundamental loop, in both groups, at any β. The three-arm all-pairs U(1) mean s is the average of cos(x−y) with weight exp[β(cos x+cos y+cos(x−y))] after removing one common angle. Thus

$$W_3^{\rm count}=(1+2r+s)/6\le 2/3 < .95^3=.857375.$$

Here the subscript is event count. Numerical quadrature gives **.581301** for all pairs. Strict alone gives .435 since the last interval has no strict face. The bound holds even if one retunes β. This refutes exact finite-count transfer and hence exact Poisson transfer for all areas at fixed ρ by uniqueness of the power series. It leaves a large-count scaling limit open. The marked model below is a different measure and also has a finite boundary correction. The numerical calibration and pentagon classification refine the registered failure prediction after design.

## First 3+1 diagnostic

[All draws](plaquette.log). Flat unit proper-duration diamond, uniform 4-volume. Transitive reduction uses the full causal matrix. On every cover take exp[i(Δx σ₁+Δy σ₂)] in the upper SU(2) block of SU(3), third entry one. This supplied constant connection has commutator curvature. A commuting constant Abelian potential is flat. Repeat after independent Haar changes of basis and with a pure gauge. Residuals below 10⁻⁹. At mean 1024, each of four independent orders gave 303491–423166 pairs and 2982–3508 strict faces. The all-pairs mean deficits ranged .000163–.000194, strict .0000405–.0000441. Shared links preclude treating faces as independent. This is a numerical background response with no dynamical SU(3) sampling, rotation average, confinement or four-dimensional scaling claim.
