# What can propagate on the order?

[Protocol](protocol.md) · [Retarded support](front.py) · [Compact joint measure](matter.py) · [Scalar feedback and wave tests](response.py) · [Direct Maxwell tests](maxwell/README.md) · [Euclidean repair](transfer.md)

## Which symmetry?

Distinguish three preparations. The strict product of d future chains has d outgoing coordinate generators in its interior. At a rooted corner one may permute them. Flipping any one reverses an order relation. In four dimensions this gives 24 permutations, as against the 384 signed permutations of the independent Euclidean box geometry in LAW-0184. The latter recovers unsigned neighbors from two-atom boxes, then puts time along an axis by a separate reconstruction. The causal product has the old 4 versus 12 circuit. No redefinition of its one clock removes the directional asymmetry.

On Minkowski space the homogeneous Poisson law has invariant intensity. The [Bombelli–Henson–Sorkin theorem](https://arxiv.org/abs/gr-qc/0605006) concerns extracting a direction equivariantly from the infinite random configuration. A bounded causal diamond has two tips and a rest frame. Boosting both interval and probe is a relabeling test. Varying the probe in the same boundary or using a fixed lab preparation is stronger. We do both. No independent physical clock is used to define the sampled order. The generator does assume Minkowski geometry, dimension and a density.

Nonlocality follows even before fitting exponents. At a marked origin a candidate future neighbor has link probability $\exp(-\rho c_d \tau^d)$ with $c_2=1/2,c_4=\pi/24$. The expected number in any nonempty proper-time band includes the infinite factor $\int_0^\infty \sinh^{d-2}\eta\,d\eta$. In 1+1 count both directions. Any nonnegative interval-only weight with positive rest expectation on a band has this problem. The finite box cuts off boosts.

[Costs](front.log) count each future edge once. In 1+1, mean E/N grows from 3.49 to 6.23 over Poisson means 128 to 2048. In 3+1 it grows from 4.06 to 28.17. At 2048 there are 6.10 minimal faces and 1,124.61 two-link faces per event in 3+1. Weighting gives 58.09 effective contributions per event in the sense of the **sum of weights**, without removing the enumeration cost. At matched exact N=625 there are 13.22 vs 3.20 edges and 177.83 vs 3.84 candidate faces per event for 4D sprinkling vs open grid. The grid rates are $d(1-1/m)$ and $\binom d2(1-1/m)^2$ at $N=m^d$. These rates compare counts, with the separate physical density control in [meters](meters/README.md).

## The common action and what the scalar changes

Use [common.py](common.py) to produce strict precedence R. A cover has no interior. B takes a vertex potential to tail minus head. Each D row is ++−− on distinct two-cover routes with the same endpoints. Count all n strict interior events of that interval. Set $w=1_{n=2}$ or $(3/4)^{n-2}$. Smallest here refers to precisely two incomparable interiors. We test the following joint measure on each fixed finite graph.

$$
S=\sum_f w_f(1-\cos (D\theta)_f)+m^2\sum_i|\phi_i|^2+
h\sum_{e=ij}|\phi_i-e^{i\theta_e}\phi_j|^2,\qquad m=.1,\ h=.25 .
$$

Use Haar phases and complex Lebesgue matter with weight $e^{-S}$. The link phase transports j to i. Simultaneous site phases and $\theta\to\theta+B\alpha$ leave S invariant because DB=0. No axis penalty, square mass calibration or imposed velocity matching is used. m and h are choices. No sea fermions, external battery or boundary flux drive enter this measure. It is a positive statistical model. A real-time interpretation requires a further argument.

The pure gauge Hessian has $E-N+c-\operatorname{rank}D$ physical flat directions, c the number of connected components. Uniform forward phase lies in its kernel and is pure gauge only when a consistent height increases by one on every cover. Two parallel paths of lengths two and three forbid that assignment. An ungraded graph can carry curvature invisible to **all** equal-hop faces. Full [integer ranks](rank.csv) use FLINT, with modular elimination and floating singular values as cross-checks. For four fixed 81-event 3+1 orders a mean 139.5 of 155 independent cycles are unpenalized for smallest faces, 104.25 with smearing. In 1+1 those numbers are 105.25 and 51 out of 167.5. Both product grids have zero missing cycles.

**The massive complex scalar lifts every such infinitesimal flat direction at the trivial connection.** Write its vertex matrix $H=L-hA_\theta$, where L is diagonal with entries $m^2+h\deg(i)$, and $A_\theta$ is Hermitian phased adjacency. Integrating gives $S_{\rm eff}=S_g+\log\det H+$ constant. Each absolute row sum of $P=L^{-1}hA_\theta$ is strictly below one. Hence

$$
\log\det H=\log\det L-\sum_{k\ge1}\operatorname{tr}(P^k)/k.
$$

A walk and its reverse contribute a positive weight times minus cosine of its circulation. For $\theta=tq$, curvature at zero is a sum of nonnegative weights times squared circulations. Differentiation is justified by the finite-graph geometric bound times a polynomial in k. Every non-gradient has nonzero circulation on a cycle, by integrating q on a spanning forest. Its contribution is strictly positive. This proof uses m>0, h>0 and a bosonic determinant. It says nothing about a finite gap as N grows. Longer closed paths may have exponentially small weight.

[Verification](matter.log) uses $G=H(0)^{-1}$ and $\operatorname{tr}(GH''-GH'GH')$ with a finite-difference control. Uniform forward phase yields means 29.8541 and 7.08090 in 1+1 and 3+1, zero on both grids. Site-gradient response vanishes to numerical precision. Thus the pure selection rule in the [color comparison](color/README.md) cannot be extrapolated to mobile charged matter.

## What the interacting samples establish

Draw $\phi$ by solving the adjoint Cholesky system with unit circular complex noise. Conditional on matter, group edges with no shared face. Draw each from the von Mises density proportional to $\exp\operatorname{Re}(e^{i\theta_e}z_e)$, with

$$
z_e=2h\phi_i^*\phi_j+\sum_{f\ni e}w_f\exp[i(D_{fe}(D\theta)_f-\theta_e)] .
$$

Two starts, 200 sweeps, discard 40, use every fourth sweep. [Four consecutive block means per start](bath.csv) give weighted plaquette cosine, real parallel transported G, and mean $|G_{ij}|^2$ over incomparable and comparable pairs, now at each sampled phase. The last two are conditional connected density covariances at fixed phase. They omit covariance of the conditional means.

In 3+1 the smeared sprinkled hot and flat starts give cosine .4071 and .4119, transported response .14447 and .14432. The corresponding Euclidean values are .5055 and .4858, .27604 and .27222. Spacelike density covariance on the sprinkling is .00250 and .00249 against comparable .10695 and .10690. Even small nonzero values matter for interpretation. A symmetric retarded kernel on a strict order must be diagonal, since every nonzero off-diagonal pair would have to be ordered both ways. Equilibrium correlations at spacelike separation are allowed. Treating the covariance itself as a causal Green function fails. Short chains, four small geometries and one open grid per dimension give diagnostics only. Equilibration and phase structure remain unresolved.

## Test a pole before quoting a speed

Insert a scalar plane wave. After removing m² the quadratic form divided by h is $\sum_e[2-2\cos(k\Delta u_e)]$, leading coefficients $\sum\Delta u^2$ and $-\sum\Delta u^4/12$. For gauge polarization along the last axis use the exact straight chord integral of $e^{iku}dy$. Its moments are $M_r=D[\Delta y\sum_{a=0}^r u_i^a u_j^{r-a}/(r+1)]$. The constant curl vanishes. Coefficients in the Hessian are $\sum w M_1^2$ and $\sum w(M_2^2/4-M_1 M_3/3)$. Coordinates enter only as probes. Take $u=t,x,t-x$.

On the four 3+1 sprinkled orders the [null/time ratios](waves.csv) already differ from the Lorentz target zero at **second** order. They range from 1.115 to 1.341 for the scalar and .806 to 1.356 for the smeared gauge field. The null quartic/quadratic ratios are −.0940 to −.0733 and −.0654 to −.0316 in coordinates of a duration-two diamond. These are windowed tests, not infinite-volume dispersion coefficients. A formal invariant analytic ensemble expansion with no other tensors could depend only on $p^2$, giving zero independent anisotropic quartic term. Existence and locality of that expansion are exactly what is missing.

Adding the determinant makes the problem sharper. For a positive quadratic form Q on real probes T and X, the average of Q on $(5T\pm3X)/4$ is $(25Q(T)+9Q(X))/16$. It exceeds the nonzero T calibration by at least 56.25%. Requiring both nulls to vanish forces all three coefficients to zero. For the dressed electric 02 and magnetic 12 pair the [measured mean boost factors](sea.csv) per smeared history range from 1.673 to 2.232. Null/time ranges from 1.128 to 1.732. This is the exact scalar-integrated Hessian around zero connection, before integration over gauge fluctuations. A nonzero positive local real Lorentzian Maxwell Hessian is impossible within these premises. A different reconstruction is allowed. [Signed weights](maxwell/README.md) evade the sign theorem but face a variance obstruction.

## A distinct retarded support experiment

As a deliberately additional rule, start at a marked bottom tip s. Propagate $K_s=1$ and $K_j=h\sum_{i\prec_{\rm link}j}e^{-i\theta_{ij}}K_i$. The graph is acyclic. At zero phase each route contributes positive weight, and generic continuous phases do not cancel the polynomial identically. At a receiver, minus the second directional derivative of $\log |K|^2$ at zero is twice the variance of the accumulated phase along routes, weighted by $h^{\rm hops}$. Some physical phase gives a signal exactly when at least two paths exist. A common phase change of all routes has no effect. This measurement needs coherent storage of arrivals. A more restrictive relay only forwards a record from a bottom vertex to the apex of an allowed diamond. An arbitrarily weak nonzero response counts. No attenuation threshold, energy-conserving unitary update or self-sustained electromagnetic wave is inferred.

The grid provides an exact control. With product increments $n_i=T+s_i,\sum s_i=0$, scalar reach requires $T\ge-\min s_i$. A relay step adds one to two distinct coordinates. Reach additionally requires even total and $2\max n_i\le\sum n_i$ (pair the two largest positive counts repeatedly). In four dimensions $T\ge\max|s_i|$. On rays (3,−1,−1,−1) and (1,1,−1,−1) the relay/scalar asymptotic speeds are 1/3 and 1. In two dimensions only the diagonal connects. The two-route detector has the scalar support closure since adding a finite step in a different direction suffices. Neither closure is a rotationally symmetric photon cone.

For sprinklings use the maximum radius/time among events with .65≤t≤1 after adding s. No arrival counts as zero. [Raw records](front.csv) retain empty slabs and the unmarked costs. [Scores](front.log) are ratios of mean maxima with paired delta-method standard errors across independent intervals.

| Dimension and mean N | Scalar maximum | Two-route/scalar | Minimal relay/scalar | Smeared relay/scalar |
|---|---:|---:|---:|---:|
| 1+1, 128 | .9660 | .9406 ± .0106 | .5328 ± .0902 | .6871 ± .0716 |
| 1+1, 2048 | .9980 | .9967 ± .0006 | .9115 ± .0453 | .9848 ± .0039 |
| 3+1, 128 | .9917 | .7867 ± .0177 | .7475 ± .0373 | .7857 ± .0178 |
| 3+1, 512 | .9985 | .9152 ± .0060 | .9107 ± .0065 | .9149 ± .0061 |
| 3+1, 2048 | .9996 | .9690 ± .0016 | .9680 ± .0015 | .9690 ± .0016 |

In 1+1 there is no transverse vacuum Maxwell polarization. In 3+1 all three finite frontiers miss unity by more than two estimated errors at 2048. Resolution dependence is strong. A limit of one remains plausible for the support test. Even perfect equality of supports would not establish the ratio of physical pole speeds. That ratio is undefined for the direct positive sprinkled candidate.
