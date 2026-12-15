# A possible weak Maxwell limit

This is a continuum argument for *prescribed smooth probes* in a fixed 4D Minkowski diamond. The variance estimates are analytical and should receive independent review. They do not establish a continuum gauge measure. The [experiment and scope](README.md) distinguish the three kernels.

## Statement

Let N be the mean Poisson count and M=pN the effective count, with M increasing and p decreasing to zero. Use the straight chord integral of one fixed real smooth potential on each available edge. Write H for the sum of squared loop integrals times signed weights, divided by the total volume. For the estimates take the potential smooth through order nine on a neighborhood of the closed diamond. The target is the volume average of |E|²−|B|² for its curl.

| Kernel | Absolute bias bound | Variance bound |
|---|---|---|
| All comparable edges | O(M^(−1/4)) | O(M²/N) |
| Corrected true covers | O(M^(−1/4) + M√p) | O(M²/N) |
| Same weights as all, restricted to covers | E|H| is O(Mp²), hence signal loss if Mp²→0 | No bound needed |

The first two converge in mean square for M=N^α with 0<α<1/2 and 0<α<1/3 respectively. The exponents are sufficient, not optimal. Constants depend on the probe and region. Bilinear tests follow by polarization. This differs from the [fixed-support lower bound](../../LAW-0185/maxwell/README.md) because each coefficient now changes with density and the support grows.

## 1. Thinning and geometry

With c=π/24, T the outer duration and V=cT⁴, let n be the strict interior count for endpoints x≺y. For an unordered pair of distinct two-step paths use

$$
w_n=\frac{2c}{C}p^4\sum_{k=2}^5\frac{a_k}{\binom k2}
\Pr[\operatorname{Bin}(n-2,p)=k-2],\qquad
(a_2,a_3,a_4,a_5)=(-28,96,-108,40).
$$

Here C=1/20 is the expected squared rest-frame area of a single pair of independent uniform intermediates in a unit interval. Each has mean squared spatial radius 1/10, and the area magnitude equals half their spatial separation. On the all-edge graph this weights the original pair by the probability that its four marked points survive a Bernoulli thinning and that a given number of the remaining interior points survive. One averages the action over thinnings, without resampling the edge data. Equivalently,

$$
\binom n2 w_n=\frac{2c}{C}p^2\sum_k a_k\Pr[\operatorname{Bin}(n,p)=k].
$$

The mean therefore reduces exactly to the signed four-layer calculation at M, with any two uniform interior points qualifying regardless of comparability. The actual cover graph is different. Define the corrected cover weight

$$
\widetilde w_n= w_n\binom n2 C/C_\infty,\qquad C_\infty=9\pi^2/16 .
$$

This is **not** a thinned cover construction. On the original graph both middle vertices must be isolated in the induced strict interior order, so the expected number of qualifying pairs stays bounded. The next calculation gives the replacement distribution.

## 2. Which pairs survive on covers?

In the unit rest interval let (t,rω) be a uniform point measured from the lower tip. Use u=t²−r² and v=(1−t)²−r². The normalized measure is 24r du dv times the uniform angular law, on √u+√v≤1. The past and future cones inside this interval occupy a combined fraction u²+v². For two incomparable points let J be the union of both comparable regions. They both qualify with probability (1−|J|)^(n−2), with |J| the unit-normalized volume. Comparable pairs never qualify.

Put U=√n u and W=√n v for each point. For n≥4 the two-point weight is bounded by exp[−Σ(U²+W²)/4], since the union contains at least half the summed volume. The measure factor 24r tends to 12. Both points concentrate at t=r=1/2. At distinct fixed angular positions the limiting weight is exp[−Σ(U²+W²)]. Consequently the mean isolated count tends to 12π/4=3π. The expected unordered isolated-pair measure tends to (3π)²/2 times two independent uniform angular laws. On that shell a pair has mean squared area 1/8, giving C∞.

**Rate for bounded Lipschitz tests.** The difference of the integrated pair measures on such a test is O(n^(−1/2)) times its supremum and Lipschitz bound. Here are the overlap details, since omitting them could invalidate the correction.

* Let D=1+Σ(U+W) and δ=D/√n. Outside δ≤1/10 the Gaussian bound gives exponentially small tails. Inside, t and r differ from 1/2 by O(δ). This controls the densities and test values. Comparability requires angular separation O(δ), with probability O(δ²).
* Two incomparable points have no cross overlap of one past with the other future. For a common past point (s,z), causality implies s−ωᵢ·z≤tᵢ−rᵢ=O(δ) and |z|≤s. With angular separation θ the sum gives s≤const·δ/θ². A spatial cap has volume at most const·sδ². Integrating in s gives an overlap bound const·δ⁴/θ⁴. Reverse the time direction for the common future.
* Replacing (1−|J|)^(n−2) by exp(−n|J|) costs at most O(1/n) after Gaussian integration, by expansion of the logarithm on δ≤1/10. Replacing the union by the sum then costs at most a Gaussian times min(1,const·nδ⁴/θ⁴). The angular measure is proportional to sin θ dθ. Its integral of this minimum is O(√n δ²)=O(D²/√n). All remaining polynomial moments are finite. This also accounts for the unordered factor n(n−1)/2 after the volume changes.

For proper endpoint duration τ in the original frame, a triangle area is O(τ) uniformly on this bounded domain. In a rest frame it is O(τ²), and the bivector boosts by at most a constant times T/τ. The same bound holds for derivatives in the normalized interior coordinates. The squared loop flux thus has supremum and Lipschitz bounds O(τ²) by integration of the smooth field over each triangle.

For a full interval let λ=N(τ/T)⁴, so n is Poisson of mean λ after marking its two endpoints. Conditional on n, apply the geometry estimate to the pair sum. At p≤1/2 the corrected weight obeys |w̃ₙ|≤const·p² exp(−c₁pn), absorbing fixed polynomials into the exponential. The expectation of its product with (1+n)^(−1/2) is at most const·p² exp(−c₂pλ)/√(1+λ), by splitting at λ/2. Positive cᵢ below can decrease between inequalities. In the pair integral the displacement measure after angular and coordinate-time integration is bounded by const·d(τ²). Thus the replacement error is at most

$$
C' N^2 p^2\int_0^{T^2}\frac{q\exp(-c_2 M q^2)}{\sqrt{1+N q^2}}\,dq
=O(M\sqrt p),\qquad q=\tau^2 .
$$

The remaining mean is exactly the all-edge formula with the two independent interior marks distributed on the equator and pair normalization 1/8. The uncorrected restriction instead has weight O(p⁴ exp(−c₁pn)), with bounded mean pair count. The same integral without its denominator gives O(Mp²) for the absolute response.

## 3. Why the constant result extends to smooth probes

For either ideal intermediate distribution, mirror and rotation invariance and division by the mean squared area give the same rest tensor for a constant field. The [earlier angular integrals](../../LAW-0185/maxwell/README.md) therefore apply exactly to the mean, with N replaced by M. The three vanishing moments of a are against Γ(k+j)/k! for j=1,3/2,2, and the moment against (k+1) times harmonic number k+1 is one. They leave the local Maxwell combination from the logarithmic term.

To justify locality of this mean, compare the actual flux to the flux with field **frozen at the earlier endpoint**. It is simplest to combine the comparison and the translated domain as follows. Rescale T to one. Write the endpoint displacement as (t,r e) with q=t²−r², δ=q/t². For given displacement the earlier endpoint ranges over a diamond with tip separation (1−t,−r e) and volume proportional to (1−2t+q)². Parameterize this earlier endpoint by a uniform unit-diamond point boosted and scaled to that region. At t=0 it becomes the original uniform point X. For the reference calculation use a constant field F(X) on the whole loop. Its distribution is now independent of direction and displacement. Integrating the constant result over X gives the desired local term.

After integrating over marks, orientations and earlier endpoints, the displacement integral for fixed q has the form

$$
q\int_{\sqrt q}^{(1+q)/2} t^3 G(t,q/t^2)\,dt .
$$

Indeed the displacement measure contributes r dt dq up to a constant. Every intermediate has longitudinal coordinates O(t) and transverse displacement O(√q). Its triangle area is O(t√q), including the longitudinal component O(q). Divide the flux by t√q before squaring. G includes the remaining √(1−δ), region volume and normalized squared flux.

For the **difference** from the reference, G=O(t) and so are its first three δ derivatives for small t and 0≤δ≤1/2. To see regularity, write the boosted intermediate coordinates as t times a linear combination of rest coordinates with coefficients 1, √(1−δ), √δ. The divided area has the same regular dependence on √δ by antisymmetry. Reversing the sign of √δ amounts to reflecting both transverse intermediate components and changing the overall sign of the normalized flux. Squaring and averaging gives an even function of that root. Smoothness through six derivatives in the root gives the three bounded derivatives in δ. At t=0 the divided actual and reference expressions coincide for every δ. One additional t derivative gives the O(t) factor. At δ>1/2 only the uniform O(t) bound is needed. Away from small t the upper endpoint also poses no singularity. The earlier-endpoint transverse coordinate involves √(1−2t+q), whose sign is removed by averaging its symmetric rest marks. Near the upper edge use t=(1+q)/2−s with s fixed, so this root becomes √(2s). The indicated differentiations under the bounded integrals use the stated smoothness, not a sharp discontinuous probe.

Expand the difference through second order in δ for t≥√(2q) at small t. Extending each coefficient integral down to zero costs O(q^(5/2)) inside the outer q. The omitted t region costs the same. The third-order remainder is bounded by const·q³ times the integral of t^(−2) there. The fixed positive t portion has a regular expansion in q. The whole difference is therefore

$$
b_1q+b_2 q^2+b_3 q^3+O(q^{7/2}).
$$

Integration against M²Σ aₖ exp(−Mq²)(Mq²)ᵏ/k! kills all three displayed powers up to exponentially small tails and leaves O(M^(−1/4)). This establishes a weak mean for each probe. It does not bound arbitrary rapidly varying fields.

## 4. Fluctuations including shared loops

Let D_z denote insertion of one point z. In the fixed diamond

$$
\operatorname{Var} H\le (N/V)\int dz\, \mathbb E[(D_z H)^2].
$$

For example, partition into independent small Poisson cells and sum their expected conditional variances holding every other cell fixed. This dominates the variance by orthogonality of the successive conditional expectation differences and Jensen's inequality. Resample one cell independently to write its conditional variance as half the mean squared change. At fixed N, two or more points in the two copies of that cell contribute O(volume²) because H is bounded by a polynomial in the overall count. The single-point terms give the displayed inequality on refinement. Likewise, sums over marked distinct Poisson points below give one factor (N/V) dx for each and an independent remaining process, directly by shifting the Poisson count in the series.

**All comparable edges.** By thinning, D_z H is p times a conditional average of the raw add-one difference on the retained sample of mean M, with z inserted. This raw difference has bounded second moment uniformly in M≥1. Indeed, a changed raw interval has z as endpoint or interior. Its contribution is bounded by const·q on the event of at most five other interior points. For two intervals, after marking any coincident or distinct free endpoints, Cauchy–Schwarz and the Poisson tail bound give one envelope const·q exp(−c₁Mq²) per interval. Fixed extra marks cannot increase the tail probability. For z pinned as endpoint the integral costs at most a constant by M∫q exp(−c₁Mq²)dq. For z interior, translations of x with displacement fixed occupy at most cq², giving M²∫q³ exp(−c₁Mq²)dq, also bounded. Disjoint free endpoints factor. With one shared free endpoint the second interval needs at most the pinned-endpoint estimate, ignoring any interior constraint. With both endpoints pinned the envelope is bounded. Jensen's inequality therefore gives E[(D_z H)²]=O(p²).

**Corrected covers.** Now use marked quadruples x,a,b,y, with x≺a,b≺y and a,b incomparable. Write I for the interval and J for the union of the four open leg intervals, using physical volumes. For qualification J must be empty. The shifted weight satisfies

$$
|\widetilde w_{n+1}-\widetilde w_n|\le C' p^3\exp(-c_1pn)
$$

by coupling one extra Bernoulli trial in §1. An insertion creates a quadruple containing z, kills one for z in J, or changes just the count for z in I outside J. The third case gains an extra p. For the squared difference sum over the finitely many overlap patterns between two such quadruples. Mark all distinct vertices except z. By Cauchy–Schwarz, each quadruple contributes an envelope

$$
C' p^2 q\exp(-c_2 Mq^2-c_2 N|J|)
$$

times the extra p in the third case. Indeed after imposing the void in J, the remaining random count in I outside J has Poisson generating function giving suppression exp(−c₃M|I∖J|). A fraction of the void exponent suffices to extend this to I. Forced marks can be dropped in these upper bounds.

First integrate one envelope at fixed z. If z is any of the four vertices, remove the translation by anchoring that vertex and enlarge to all displacements of bounded extent. Each middle point integrates at cost O(1) using its intensity N/V, since by §2

$$
N q^2\int du\,dv\,\exp[-c_3 N q^2(u^2+v^2)]\le C'.
$$

Here the union volume is at least half the sum of the two comparable volumes. The remaining displacement integration costs O(Np²/M)=O(p). For z in J, the additional translation integral costs at most |J|, absorbing the extra intensity N against part of the void exponent. For the count change its translation volume is at most cq², and the extra Np q² is absorbed in the M exponent. Thus each insertion mode costs O(p).

If the other envelope shares no free marks its integral factors. Otherwise pin shared vertices and any vertex z of that quadruple and drop any further constraint involving z. The integrated cost is still O(p), uniformly in pinned positions. The one-vertex estimate was just given. For two or more pinned vertices the cases are as follows.

* Both endpoints fixed leaves only the bounded middle integrals. No free vertices is immediate.
* One endpoint and one middle fixed leaves the other middle integral bounded. The remaining endpoint integrates along a near-null leg at cost O(√N), using N∫ exp(−c₃Nu²)du for squared proper duration u. Absorb q into the M exponent at cost O(1/√M). The product costs O(p²√(N/M))≤O(p). The same leg estimate works for one free endpoint.
* Both middles fixed, endpoints free, retain the void constraints along the two legs through a. Write hᵢ,rᵢ for their positive time and spatial radius, uᵢ=hᵢ²−rᵢ², and θ for the angle between successive future legs. Then q≥2r₁r₂(1−cos θ). After integrating absolute orientations the volume element is proportional to r₁r₂ dh₁ dh₂ du₁ du₂ dcos θ. The angular integration of the M exponential costs at most const/(√M r₁r₂). Absorbing q costs another 1/√M. The two leg integrals against exp(−c₃NΣuᵢ²) cost O(1/N), so the combined cost is O(N²p²/(MN))=O(p).

Consequently every overlap pattern gives O(p²) for the squared add-one difference. In both constructions the variance inequality now yields O(Np²)=O(M²/N). This argument bounds correlated changes of the count and cover relation. Treating the loops as independent would miss both.
