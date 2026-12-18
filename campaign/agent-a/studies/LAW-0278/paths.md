# A four-dimensional obstruction and a constructive escape

[Protocol](plan.md) · [Independent proof and finite rival](measure/README.md) · [Null proposal](null.md) · [Code](tree.py) · [Results](tree.log) · [Optimal sampling](nullcheck/README.md)

## What no choice of interval weights can fix

**Theorem (analytical, with Lean reductions).** Place a Palm source at the origin of flat 3+1 spacetime. Sprinkle the other events by any fixed positive finite Poisson density. Suppose the retarded output is a measure supported on those events, with arbitrary real or complex marks, possibly correlated with the entire order or additional fields. Assume locally finite expected total variation and a finite absolute Laplace moment at some positive frequency. Require a Lorentz invariant scalar mean. Remove source contacts. This mean cannot be a nonzero diagonal Källén–Lehmann response with positive spectral measure, even allowing finitely many polynomial subtractions.

Here a Palm source means an inserted event, leaving the other Poisson points unchanged. The proof only needs diffuseness of the other events on every deterministic zero-four-volume set. The mean is absolutely continuous, since almost surely there are no sampled points on such a set. In particular there is no mass on the future light cone. On the timelike interior write the density as f(u) with u=t²−r². Integrating on a finite slab with t bounded away from zero shows |f| is integrable near u=0. Nonintegrable marks, distributional derivatives, sources interpolated between events, a preferred time direction and the continuum limit can evade the theorem.

At zero spatial wave number let F(z) be the Laplace transform with damping exp(−√z t), z>0. The spatial measure in these variables is 2π√(t²−u)du. For t≤T,

    z |F_short(z)| ≤ 2π ∫₀∞ y exp(−y) [∫₀^min(T²,y²/z) |f(u)| du] dy .

This tends to zero by dominated convergence. The long-time term times z decays exponentially in √z by the absolute Laplace moment. But any positive spectral weight M>0 at squared masses in [0,S] forces zF≥Mz/(z+S) for an unsubtracted response. [Lean](Budget.lean) checks the limiting inequality and contradiction. The [finite-difference proof](measure/README.md) removes arbitrary polynomial subtractions before applying the same contradiction. This strengthens the earlier argument using a particular z⁻² ultraviolet rate.

A massive or massless isolated pole is not required for this exclusion. A positive continuum alone has the same problem. The argument compares a **mean diagonal source-to-field propagator** with a quantum spectral representation. It does not impose that identification on arbitrary detector cross-correlations. In two spacetime dimensions ordinary chain counts reproduce a massive scalar mean. In three, the light-cone singularity is integrable at first order but the massless kernel costs divergent local squared weights. In four the obstacle is already present in the first moment. A [four-extra-pole rival](measure/README.md) matches the unit light pole and three spacelike calibration points, yet misses z=1000 by 84.46%.

At finite resolution a shell with mean occupancy n has probability p=1−exp(−n) of producing any records. Suppose the source contrast vanishes whenever there is no event in that shell. For nonzero mean μ, Cauchy–Schwarz gives μ²≤p(Var+μ²). Thus fractional RMS is at least 1/√(exp(n)−1), including silence in the denominator. For n=.01,1,10 the minima are 9.975, .7629 and .006738. Ten percent needs n≥ln101=4.61512. These are necessary bounds under the silence condition. No trade of detector bandwidth for fundamental violations of positivity has been assumed.

## Pay explicitly for null events

Switch to a different random order. Each parent independently produces children by a Poisson measure κH on its future cone, with

    H(dx)=θ(t)δ(t²−r²)d⁴x/(2π).

Order the generated tree by ancestry. The link law is Lorentz invariant and singular with respect to four-volume. The cone and its normalization are physical inputs. This is a source-rooted graph, not a stationary common spacetime sprinkling. The expected work inside any bounded future time gate is finite. Over all time each event has infinitely many direct offspring. Each n-hop descendant contributes (−m²)^(n−1)/κⁿ to the output measure. Signed weights represent amplitudes. They are not transition probabilities.

The spatial integral of H is t dt. The expected nth generation count through T is κⁿT^(2n)/(2n)!, proving local finiteness almost surely. The expected total absolute weight also converges on finite gates. The mean propagator obeys G=H−m²H∗G. Since H is the retarded massless wave kernel, the Fourier–Laplace transform is **1/(z+m²)** for z=|k|²+p² with positive Laplace frequency p. First sum in the absolute convergence region, then continue the retarded solution. It has an ordinary positive unit pole for m>0 and a massless one for m=0. A smooth source convolved with this mean gives the standard local Klein–Gordon solution and its conserved positive free stress between sources. This establishes neither a positive quantum two-point state of a single tree nor the stress of the singular event history. Squaring an atomic field without a resolution law is undefined.

## An exact noise penalty

Read all weights in 0<t≤T, including zero for no arrivals. For a first child at t the subtree contributes [1−m²S(T−t)]/κ with an independent copy S of the integrated output. The Poisson first and second moments give

    μ(T)=(1−cos(mT))/m²,     C(T)=cosh(√κ T)−1,
    κ V″(T)=cos²(mT)+m⁴ V(T),   V(0)=V′(0)=0,
    V(T)=[cosh(γT)−1]/(2m⁴)+[cosh(γT)−cos(2mT)]/[2(m⁴+4m²κ)],
    γ=m²/√κ .

The m=0 limit gives μ=T²/2 and V=T²/(2κ), and the tree can terminate after one generation. C counts all generated descendants even if their weight is zero. The closed forms are checked with Arb and an independent numerical integration. Lean verifies the reduced moment equation and rate inequality. For any constant κ the exponents of C and V add to at least 2m. Even tuning κ separately at every step cannot eliminate this exponential cost within independent Poisson branching.

All 16 massive fixed-rate cases missed the 10% RMS gate. The best was .19457 at κ=16, T=3 in mass units. At mT=10, κ=m², the RMS is 44.20 times the mean. The independent [adaptive calculation](nullcheck/README.md) obtains a sharp lower bound C V≥A² where A=∫₀ᵀ sinh(m(T−s)) |cos(ms)| ds/m. Even giving every node the remaining time and detector frame, 10% relative RMS at mT=10 takes at least **1.84468 billion expected descendants**. This is an estimator cost, not a count of particles in a measured experiment. Correlated branches, resummation and shared amplitudes on a merged graph are outside the bound. A direct continuum rival with the exact Klein–Gordon interior kernel needs at most 10,266,216 sampled events for the same gate.

The mass is adjustable through the ratio of successive marks. Fixing the null intensity κ leaves m/√κ free. Choosing unit alternating marks would set m=√κ by construction. Choosing only direct children gives m=0 on the very same order. The count of all descendants therefore cannot fix a clock mass.
