# Finite subtractions, lower dimensions and a false positive

**Independent mathematical challenge.** The four-dimensional obstruction survives every finite number of polynomial subtractions, even for an unbounded total spectral weight. Three finite readings and a calibrated pole can nevertheless be reproduced exactly with additional signed poles. The dimensional boundary is sharp for the first moment.

[Design](design.md) · [Extra challenge](rival.md) · [Lean](Window.lean) · [Axioms](Window.log) · [Checks](test.py) · [Results](test.log)

## A spectral continuum cannot hide behind counterterms

Use the [shared Poisson hypotheses](../plan.md) and let z be positive squared Euclidean frequency, conjugate to proper time at zero spatial momentum. Use sign convention G(z)=1/(z+s) for a free positive pole at mass squared s. Let F be the transform after removing local polynomial contacts. Assume zF(z)→0.

For clarity the last hypothesis has a direct proof in D=4. The expected event measure off the source is absolutely continuous because a deterministic Lebesgue-null set contains almost surely no Poisson points. Integrability permits taking its signed mean. Lorentz invariance implies a density f(u) for u=t²−r²>0. On a fixed bounded slab away from the tip the radial volume is 2π√(t²−u) du dt. Thus f is integrable near u=0. Multiply the Laplace transform by z, set y=√z t, and bound the part t≤T by

    2π ∫₀∞ y exp(−y) dy ∫₀^min(T²,y²/z) |f(u)| du .

Dominated convergence sends this to zero. The t>T tail decays exponentially by the assumed absolute Laplace moment. No regular value of f at the cone was needed.

Now allow a spectral measure ν≥0 on [0,∞), locally finite with ∫(1+s)^(−n−1) dν finite for some finite n≥1. Permit Taylor subtractions about any positive z₀ through order n−1 and any polynomial contact of degree below n, enlarging n as needed. Define

    DₙF(z)= Σⱼ₌₀ⁿ (−1)ʲ binom(n,j) F((j+1)z).

All polynomials of degree <n cancel, including the subtractions at fixed s inside the integrand. Apply this to finite cutoffs in s, then take the convergent limit. For the pole,

    Dₙ[1/(⋅+s)](z) = n! zⁿ / ∏ᵢ₌₁ⁿ⁺¹ (iz+s).

Induct on order of the difference with **fixed** spacing z. Translating the starting point by one step replaces just the first and last factors in the two denominators. Subtracting leaves (n+1)z in the numerator. This argument uses scalar real Euclidean frequency and ordinary polynomial contacts. It does not assume a contour deformation across any cut.

Any nonzero ν gives M=ν([0,S])>0 for some finite S. At z≥S, each factor over that interval is ≤(i+1)z. Therefore

    z DₙF(z) ≥ M/[(n+1)(n+2)] > 0 .

But zF(z)→0 sends each of the finitely many terms on the left to zero. This contradiction excludes any such positive continuum, including one with no isolated pole. As a control dν=ds gives the once-subtracted transform −log z at z₀=1. At z=100, n=2 the normalized difference is 28.7682, versus .32730 for the unit pole and .01721 for a unit pole minus a heavier pole at s=4. The latter tends to zero with increasing z. A uniformly bounded additive error ε in the n+1 transform readings can shift the normalized test by as much as z 2ⁿ ε. A finite measurement needs an independent bound on M and a controlled frequency range.

## Finite calibrations admit exact rivals

A different pole sum can match a prescribed finite set of samples. [Separate forecast](rival.md) uses

    H(z)=1/(z+1)−(z−1)(z−10)(z−100)/[(z+4)(z+9)(z+16)(z+25)].

It preserves the unit pole residue at s=1 and matches at 1,10,100. Exact rational residues at 1,4,9,16,25 are 1, 52/9, −2071/56, 12818/189, −8125/216. They sum to zero. The held-out fractional deficit at z=1000 is **4454995545/5274878452**, about 84.46%. The construction extends to any finite number of distinct nodes by taking one more extra denominator than sample factors.

In four spacetime dimensions a retarded unit pole has kernel θ(t)[δ(u)/(2π)−θ(u)√s J₁(√(su))/(4π√u)]. This follows by differentiating the D=2 kernel below in u and dividing by π. Indeed, for a radial density g(u), the spatial integral of g′(t²−r²)/π in three spatial dimensions equals the spatial integral of g in one spatial dimension by radial integration by parts, including the distributional edge. Hence the zero-momentum Laplace transforms agree. The residue sum cancels the delta exactly and leaves a bounded near-cone density since J₁(x)∼x/2. Sampling this residual density at Poisson points with weight 1/ρ gives H in the mean and finite local moments. It uses continuum labels and two negative residues. The same Euclidean readings cannot establish spectral positivity. This is an illustrative response, without a proposed positive quantum Hamiltonian.

## Why dimension and detector resolution matter

* **D=2.** In null coordinates (t−x,t+x) the interval to a timelike endpoint is a rectangle of volume u/2. Condition on that endpoint. The mean number of chains with j internal points is (ρu/2)ʲ/(j!)² by ordering each coordinate independently. Give each such chain the event weight (−m²/(2ρ))ʲ/(2ρ), including the direct path at j=0. Multiplying the conditional mean by the endpoint intensity gives J₀(m√u)/2 inside the future cone. Its Laplace transform is 1/(z+m²) by integrating the series in the two null coordinates for z>m² and continuing to z>0. The rule uses order, m and ρ. On compact windows the absolute sum is bounded by N(1+m²/(2ρ))ᴺ/(2ρ) for a Poisson count N in a containing diamond, so every finite local moment exists. This is a mean-response construction. Its positivity as a quantum theory on each realized order is untested.
* **D=3.** The massless retarded density g=1/(2π√u) inside the cone has spatial integral t and hence transform 1/z. For direct marks g/ρ on the gate 1≤t≤2, ε≤u≤1, the spatial element is π du. The mean is 1−√ε and the Poisson variance is log(1/ε)/(4πρ). With ρ=1 it rises from .36647 to 1.46587 as ε goes from 10⁻² to 10⁻⁸. The mean is finite in the zero-cutoff limit. More generally, fixing the mean density forces the conditional mean mark at each point to equal g/ρ. Conditional Jensen therefore forces the expected **sum of squared marks** to diverge as ε→0 even with correlated marks. This does not force divergence for every individual integrated detector since correlated contributions can cancel. However, randomly signing disjoint fine cells with independent fair signs gives a second moment averaged over signs equal to the sum of squared cell outputs. As the mesh tends to zero, the finite realized points are eventually isolated. Fatou's lemma precludes a uniform variance bound over all such sharp detector patterns, since their means are bounded by the total integrated |g|. Finite bandwidth evades this last conclusion.

## Scope of checks

The independent evaluator used the shared plan. The argument for general n, convergence, dimension boundary and probability identities is analytical. Lean checks the difference step, product and positive window inequalities, two-pole cancellation and conditional variance algebra. SymPy verifies the exact difference identity for n=1 through 4, polynomial cancellations and the finite rival. Z3 checks three reduced exclusions and a signed control. Arb compares 36 terms of the D=2 series with J₀/2, with the next alternating term bounding the tail. Arb also encloses the dimension-three gate and finite-difference values. Run bash replay.sh or bash replay.sh --skip-lean with the parent environment.
