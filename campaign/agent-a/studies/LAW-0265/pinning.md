# A light mode near zero need not preserve the incoming orientation

[Initial protocol](plan.md) · [Compact extension](rotor.md) · [Arb script](rot.py) · [Enclosures](rot.log) · [Lean reductions](Pinned.lean) · [Z3](challenges.py)

Agent B [#568](https://github.com/prabhatg/no-time-physics/pull/568) proposed that Hubble damping might hold the condensate fixed near zero. Check the entire negative approach required by [the parent](../LAW-0261/single/roll.py). On it, the orientation desired for the positive slope is at a maximum of the chiral potential. Exactly balanced classical data are a solution. The issue is how narrowly they must be prepared, including momentum.

## Which pion?

Assume the Higgs stays broken, mass mixings vanish and the seven-flavor chiral theory exists. Use the [leading chiral kinetic normalization](https://arxiv.org/pdf/2012.03331#page=3) Fπ² tr(∂U†∂U)/4 and −Σ X Re tr(yU). For the two U copies use exp(iϑ σ₁) in this two-dimensional block. It is neutral under vector gauging and traceless, with no linear overlap with diagonal Y mixing at the identity. The exact homogeneous potential for this coordinate is +A cos ϑ at X<0, A=Σ |X| (y₁+y₂). The anomalous singlet is held fixed. Other fields are held fixed in the rotor reduction. See [gauge and flavor audit](pions/README.md). This coordinate is distinct from the scalar phase θ.

With |X|=a|x| and Σ ∑yᵢ=dS, the curvature has the wrong sign and magnitude

    λ²=|mπ²|/H₀²=(8/11) 3d a² |x| / Fπ².
    |X|_H=H₀² Fπ² / [(8/11) dS].

The factor 8/11 is the share of the total source from both 300 TeV masses. It fixes the fast mode and removes Σ as an independent knob **if the total slope is fitted**. Single 45 TeV estimates instead give |X|_H=.001056 GeV at Fπ=Λ₇=10.4791 keV and Σ=Λ₇³. For the U pair the natural estimate gives .00007919 GeV. Restoring the source at fixed Fπ gives 2.478×10⁻⁸ GeV, about 0.000098 of the [stopping displacement](../LAW-0264/flavors.md). The Hubble crossing is a local comparison of rates, not a freeze theorem. At Λ₇ in 5.25–17.22 keV and Fπ/Λ₇ in 1–3, the fitted interval is 6.22×10⁻⁹ to 6.69×10⁻⁷ GeV (rounded). For Σ=Λ₇³ the range is 4.81×10⁻⁵ to .00143 GeV. Different Fπ and nonperturbative matching are open.

## A tangent-space test independent of Gaussianity

Take n=H₀t and a periodic cell with initial physical volume ν H₀⁻³ at the start of a test slab. The angular canonical momentum is p=ϑ′/η, η=H₀² exp(−3n)/(ν Fπ²), in units ℏ=1. For an individual real mode with mean square spatial profile one and initial physical wavenumber kH₀, linearization gives

    ϑ″+3ϑ′=(λ²−k² exp(−2n))ϑ.

The negative segment −2T≤x≤−T lasts at least T when x′≤1 on entry. The fitted parent force 1+bx+Cx³ is ≤1 there and the velocity equation preserves that upper bound. Use only the first T units of expansion. If λ²−k²≥l²>0 uniformly, the transfer B from initial canonical momentum to final ϑ obeys

    B ≥ η₀ exp(−3T/2) sinh(hT)/h,    h=√(l²+9/4).

The impulse starts with derivative η₀. Multiplying the equation by exp(3n/2) gives a positive growing fundamental solution by the integral comparison with constant h². A positive seed with zero initial speed in the classical sine system also grows until first exit from |ϑ|≤.1, since sin ϑ/ϑ≥1−.1²/6. Replace l² by (1−.1²/6)λ_min² for this homogeneous comparison. There is no growth requirement for exactly zero displacement and velocity. A fine-tuned decaying solution is another classical rival.

In the linear quantum system [ϑ₀,ϑ_T]=iB. The product of standard deviations is at least B/2. Squeezing one endpoint transfers uncertainty to the other. Even the probability of a small interval has a direct test. For B≠0 the two quadratures have a change-of-basis kernel of constant modulus 1/√(2π|B|), obtained by solving the eigenfunction equation for Aϑ−iB∂ϑ. For two intervals of width .2 the Hilbert–Schmidt bound on the projection product is √(.04/(2π|B|)). The sum of the two probabilities is at most one plus this bound, by the two-projection norm inequality. These are alternative measurements on identical preparations. A first measurement followed by feedback would change the second distribution.

## Compact nonlinear test

A huge linear variance would itself invalidate linearization. Use a separate periodic quantum rotor with smooth states, v=ηp, g=1−cos ϑ, Q=⟨g⟩, K=⟨v²⟩. Define local retention throughout the interval by Q≤.005, ⟨g²⟩≤δQ and ⟨v g v⟩≤δK. The latter two conditions limit distant probability and kinetic tails. They are genuine assumptions. Impose δ=.1 and stress at .5.

The rotor generator in n is η p²/2 + (λ²/η) cos ϑ. For p=−i∂ϑ with periodic boundary conditions, differentiating the expectation twice gives

    Q″+3Q′ = K−⟨v g v⟩ + η²(1−Q)/4 + λ²(2Q−⟨g²⟩).

Indeed the first derivative is the symmetrized product of sin ϑ and v. The kinetic derivative uses (v²f+2vfv+fv²)/4=vfv−η²f″/4 for f=cos ϑ. The explicit η derivative gives drag. The commutator with sin ϑ gives 8KQ≥η²(1−Q)² via ⟨sin² ϑ⟩≤2Q. Completing a square and using λ≥l gives

    Q″+3Q′ ≥ cQ+D,    c=(1−δ)l²/2,
    D=(1−δ) l η₀ exp(−3T) .995/2.

At the midpoint choose the direction with nonnegative derivative. Backward evolution changes drag into anti-drag, so the lower comparison continues to hold. The derivative stays nonnegative in that direction. Compare Q+D/c with the constant-coefficient homogeneous solution from rest for T/2. Its growing exponential has weight ≥1/2. At least one endpoint must satisfy

    Q ≥ (D/c) [exp((√(c+9/4)−3/2)T/2)/2−1].

A value above .005 contradicts the joint assumptions. It is **not** a measured value of Q. The script uses the compact argument only for k=0. For finite k the printed final column is unused. Linear mode normalization and periodic cell volume are supplied. No compact continuum field theorem or assertion about arbitrary states with uncontrolled tails follows.

| Fπ/Λ₇ | Negative x interval | max abs(mπ)/(4πFπ) | B lower, ν=1 | Conditional Q lower, δ=.1 |
|---:|---|---:|---:|---:|
| 1 | −.5 to −.25 | .882 | 2.50×10¹⁰ | .667 |
| 2 | −.5 to −.25 | .221 | 213 | .00082 |
| 3 | −.5 to −.25 | .098 | .365 | .000071 |
| 3 | −2 to −1 | .196 | 1.09×10³⁵ | 3.27×10⁶ |

For the last row even ν=1000 and δ=.5 give Q>.94 conditionally. The 300 TeV mass stays below .1Λ₇ on this interval for **unenhanced Yukawas**, and momentum is below the nominal 4πFπ scale. This is an illustrative separation-of-scales test. It assumes an independently enhanced Σ, not the mass enhancement considered in [the running audit](higgs/README.md). The large required low-energy constant is unverified. For natural normalization and Fπ=3Λ₇ on an imposed unit interval neither quantum test excludes narrow preparation. At that normalization the source is missing. The short test also loses compact exclusion already at Fπ=2Λ₇. The single-flavor reference has no such nonsinglet.

A real stabilization test must include the work and explicit breaking needed to add a positive mass. The [paired-mass rival](rival/README.md) and [Higgs textures](pions/README.md) lift modes but also affect the source and inflationary curvature. The tests leave nonlocal cells, interactions, non-adiabatic branches, exact symmetries and a freely retuned total curvature open.
