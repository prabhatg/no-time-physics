# Can null lines or hyperplanes seed a spacetime order?

[Question](plan.md) · [Extended control](control.md) · [Jump forecast](jump.md) · [Lean](Null.lean) · [Certificates](check.log) · [Replay](replay.sh)

**Independent geometry audit.** Neither unmarked null lines nor unmarked null hyperplanes carry a nonzero Poincaré-invariant Radon intensity in 3+1 dimensions. A stronger argument excludes even a locally finite invariant random arrangement with infinite expected counts. Adding one continuous normalization per object permits an invariant Poisson process in the enlarged space. Its projection is locally infinite. It supplies useful continuum propagation controls but cannot supply the desired locally finite event order by intersections.

## The stabilizer calculation

**Analytical reduction, proved determinant test.** Take the connected Poincaré group G. Write u=t+z, v=t−z and y=(x₁,x₂), so the square is uv−|y|². Use the boost gᵣ with (u,v,y)→(ru,v/r,y), r>1. G acts transitively on each unmarked space. By [the modular criterion, Theorem 6 and formula 3b](https://math.mit.edu/~dav/integration.pdf), a nonzero invariant Radon measure on G/H requires agreement of absolute adjoint determinants on the closed stabilizer H. The following table counts boost eigenvalues in the corresponding Lie algebra.

| Group | Weight r | Weight 1/r | Weight 1 | Determinant |
|---|---:|---:|---:|---:|
| Full Poincaré group | 3 | 3 | 4 | 1 |
| Stabilizer of the u-axis | 3 | 0 | 2 | r³ |
| Stabilizer of v=0 | 3 | 0 | 4 | r³ |

In the Lorentz algebra the two generators mixing u with the transverse directions in the bivector basis have weight r and preserve the u-axis. Their two opposites have weight 1/r. Only the first pair, the boost and the transverse rotation preserve the null direction. The translations in the stabilizers have the u generator in common, and v=0 also allows both transverse generators. [Carriers.weights and modular](Null.lean) compute the three diagonal determinants and their mismatch for every real r>1. Independently [SymPy](check.py) starts with all metric-skew infinitesimal generators and translations, solves the stabilizer constraints, and computes the induced conjugation matrices. Z3 checks the incompatibility and marked compensation. The Lie-group criterion and identification of eigenbases are analytical inputs.

The same negative result extends to sigma-finite invariant Borel measures here. For clarity, take a finite positive Borel patch A for such a measure μ. A smooth everywhere positive probability on G sends each fixed object to a law equivalent to smooth chart volume by the submersion theorem and transitivity. Averaging μ(A)=μ(g⁻¹A) shows A has positive chart volume. Choose a compact subset of A of positive chart volume. For any compact set K of objects, the probability of hitting A from x∈K by this random transform has a uniform positive lower bound. Indeed the action has local smooth sections, so around each pair (x,y) in K times the chosen compact subset, integrating a small box in the extra group coordinates gives a positive lower bound on the image density relative to chart volume. A finite cover suffices. Thus μ(K)<∞ by the same averaging, contradicting the Radon result. Trivial non-sigma-finite measures do not define these Poisson inputs.

## Even infinite mean does not help a locally finite unmarked arrangement

**Analytical with a proved probability limit.** Omit the one direction with u=0. Parametrize a line and a hyperplane respectively by

    (u, B+u|a|², Y+u a),       v+|a|²u−2a·y=b,

where a,Y are two-vectors. The boost sends a→a/r and B→B/r or b→b/r, leaving Y unchanged ([Carriers.action](Null.lean)). Fix any direction annulus 2ʲ≤|a|<2ʲ⁺¹ and bound all offsets by an integer. At r=2ⁿ, n≥0, the images are disjoint patches inside a common compact set, including the limit a=0. Suppose a random arrangement is locally finite in object space. Its configuration can hit only finitely many such patches almost surely. Invariance makes all hit probabilities equal. [Carriers.void](Null.lean) uses dominated convergence on the hit indicators to prove they vanish, with **no expectation hypothesis on object counts**. Countably many patches cover everything except the two axial directions, and a rotated copy covers those. The arrangement is empty almost surely.

The result concerns local finiteness of entire affine objects. A locally finite site process may generate infinitely many different null carriers intersecting a bounded laboratory, with incident sites far away. This is why the inference to an exclusively arithmetic origin would overreach.

## Extra normalization and the intersection experiment

**Analytical.** Mark a line with a future null displacement k. Let

    K(dk) = δ₊(k²) d⁴k/(2π) = p dp dΩ/(4π),    k=p(1,n), p>0.

Here n is a unit spatial direction. With X its intercept at t=0, take intensity K(dk) p d³X. Indeed along the marked line x=(0,X)+τ k one has d⁴x=p d³X dτ, and Lorentz transformations preserve K and the affine parameter difference. For a hyperplane k·x=d use intensity K(dk) dd, invariant also under translations because they shift d at fixed k. Both normalizations are retained as marks. In the previous chart k=e(1,|a|²,a) in u,v,y order. K is proportional to e de d²a and the extra offset factor contributes one further e, since d=e b/2 for a plane and d⁴x=(e/2)dB d²Y dτ along a line. Each intensity therefore contains e² de, compensating exactly the three contracting coordinates ([Carriers.marked](Null.lean)). Integrating out e makes every open unmarked patch have infinite intensity.

* Two independently sampled lines almost surely miss. At fixed directions and one intercept the other intercept must be on a one-dimensional set. Apply this to all pairs by countable finite-intensity exhaustion.
* Four independent marked hyperplanes almost surely have independent normals and hence intersect at a unique event. The projected planes populate every open patch infinitely often by the e integral. In an arbitrary ball take four small neighborhoods of planes with independent normals meeting there. By continuity any choice from those patches intersects inside the ball. There are infinitely many such events, since no fifth plane contains a fixed quadruple intersection almost surely. A countable base gives density everywhere.
* Even before imposing intensity, distinct quadruple intersections almost surely have **no exact null separations**. Condition on the normals and on the first quadruple. With j≤3 shared planes the second point has a diffuse density on the affine intersection of those j. For j≥2 the common direction subspace is spacelike because the sum of two nonparallel future null normals is timelike. For j=1 the null directions form just the generator line in a three-dimensional hyperplane. For j=0 use ordinary volume. The countable union remains null.
* More generally, covariantly selecting a positive finite intensity of quadruple intersections would leave just four marked normals at a typical site. Their maximum time component plus longitudinal component would have to be boost invariant in law despite being positive and rescaled by every boost. The [bin argument](../../LAW-0217/partners.md) excludes this. The same issue arises for a site marked by a unique carrier.

## A non-arithmetic control with an exact fluctuation prediction

**Analytical construction with proved integrals.** Instead of intersections, read a compact convex laboratory W on the Poisson process of marked lines. For each line integrate 1_W(x)1_W(x+k) dτ, where x=(0,X)+τ k. Call the sum S. Expectation gives the exact massless one-step kernel,

    m=E S = ∫ d⁴x K(dk) 1_W(x)1_W(x+k).

The same identity works for bounded source and receiver profiles of compact support. For W convex, let L(X,n) be the coordinate time length cut out on the line. A line contributes a jump J=(L/p−1)₊ against p² dp d³X dΩ/(4π). The time component cancels in the integrated measure, and J counts a continuous overlap in affine parameter. [Carriers.sliceMean, sliceSecond, sliceTail and target](Null.lean) give

    ∫ J p² dp = L³/6,     ∫ J² p² dp = L³/3,
    ∫ 1_{J>t} p² dp = L³/[3(1+t)³]     for t≥0.

Consequently the number of contributing lines is Poisson with mean 2m. Conditional on contribution each jump has survival probability (1+t)⁻³. Conditioning on the Poisson number of independent jumps gives

    Pr(S>0)=1−exp(−2m),     Var S=2m,     E S³=∞    for m>0.

For the last statement the positive third-power integral diverges logarithmically near p=0. The infinite third moment here belongs to the **detector output**, distinct from the ordinary site-count third moment in the projected lattice. An independent Poisson sample of ordered pairs of intensity d⁴x K(dk) gives the same m but variance m and hit probability 1−exp(−m). Independent line thinning at probability p followed by a deterministic gain 1/p leaves variance 2m/p, so cannot reproduce the pair variance ([Z3](check.log)). Additional nonlinear processing could defeat this discriminator.

[Exact and Arb checks](check.py) use two laboratories. In a duration-T diamond put z=−X·n and R=|X+zn|. The lower and upper cone crossings are (z²+R²)/(2z) and (T²−z²−R²)/(2(T−z)). The length is positive for 0<z<T, u=R²/[z(T−z)]<1. Then L=T(1−u)/2 and d³X=πz(T−z) du dz after azimuth integration. This gives m=πT⁶/1152. On a unit spacetime box, direct overlap at k gives (1−p)∏ᵢ(1−p|nᵢ|) for p in [0,1]. The uniform angular averages of |n₁|, |n₁ n₂| and |n₁ n₂ n₃| are 1/2, 2/(3π) and 1/(4π) by polar integration.

| Laboratory | Mean m | Marked-line hit | Point-pair hit |
|---|---:|---:|---:|
| Unit diamond | .00272708 | .00543931 | .00272336 |
| Unit box | .07084507 | .13210987 | .06839379 |

These forecasts fix the intensity multiplier to one in the declared units. A free multiplier rescales m. Both dimensions of the laboratory and its support are external.

## Two hops without a locally finite set of vertices

**Analytical removal.** Take an independent Poisson process on triples (x,k,l) with intensity d⁴x K(dk) K(dl). The intermediate location is x+k and endpoint x+k+l. This exactly integrates every compact joint instrument in expectation, including signed phases evaluated along the path. In a source volume one, both null depths in [1,2], the chord-square cut (0,s] has angular fraction s/(4k⁰l⁰) at 0<s≤1. The count is Poisson of mean s/4, finite variance and hit probability 1−exp(−s/4). At s=10⁻⁶ the latter divided by s² is about 250000 ([Arb](check.log)). A root-conditioned variant starts from finite-density Poisson source sites and samples independent k,l clouds of this intensity per site.

Neither control realizes a locally finite propagation order. In the first, a compact positive-volume source region with unrestricted legs has infinite intensity. In the root-conditioned variant, each source has infinitely many second marks above any positive-measure bounded first-leg window, hence infinitely many distinct first arrivals in a bounded region. Even the union of all final arrivals is locally infinite in a given ball almost surely: arbitrarily remote source shells within the chronological past have unbounded volume, and the convolution K*K has constant positive density 1/(8π) at every timelike interior separation by rest-frame integration. Thus each of infinitely many independent sources has the same positive probability of at least one arrival there. Paths are jointly prescribed in advance. They do not arise by locally composing independently propagated states through common event vertices. No Hamiltonian, backreaction, positive spectrum, conserved dynamical gauge action or emergent unit follows from these controls.

**Scope.** Nine Lean declarations use Mathlib v4.19.0. Matrix inputs, Lie-group identification, compactness and disintegration, Poisson laws, geometric and angular integrations require the analytical arguments above. Exact checks and Z3 cover only their stated reductions. No empirical readings were used. Run bash geometry/replay.sh from the study environment.
