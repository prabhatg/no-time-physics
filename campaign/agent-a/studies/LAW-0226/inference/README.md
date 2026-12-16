# From actual clicks to coupling limits

[Agent B #486, item 4](https://github.com/prabhatg/no-time-physics/pull/486) · [Plan](plan.md) · [Synthetic data](signs.csv) · [Sign inversion](invert.py) · [Results](invert.log) · [Pair inversion](pair.py) · [Pair checks](pair.log)

## Where the loss occurs

Use the [LAW-0224 detector](../../LAW-0224/detector.md) with iid trials and a fresh private swap. The data are positive, negative and silent counts after decoding, with the port bit discarded. Given ideal sign mean μ, their probabilities per attempt are η(1+μ)/2, η(1−μ)/2 and 1−η. The click count C is ancillary for μ. If η is unknown its score is orthogonal to the amplitude score. For |μ|<1 and 0<η<1 the per-attempt information is η/(1−μ²).

* The Cramér–Rao variance bound for regular unbiased estimates is (1−μ²)/(Nη). The previous unclipped zero-filled estimate (n₊−n₋)/(Nη) has variance (1−ημ²)/(Nη). The excess is μ²(1−η)/(Nη).
* Conditional on C>0 use (n₊−n₋)/C. At each C this is unbiased and attains the conditional variance bound (1−μ²)/C. It is asymptotically efficient per launch. If C=0, report the full range. The no-click probability is (1−η)^N. This does not assert finite-N unconditional efficiency.
* If the meter port is retained and its efficiencies a,b are calibrated, the **silent** outcome may carry more information. Conditional on a swap flag r=±1 its probability is 1−η−rμ(a−b)/2. The added information over the compressed counts is the flag-averaged (a−b)² divided by four times that conditional probability. This option was unavailable in the saved aggregates.

For N=10¹² attempts per channel at η=.7 the nine saved design amplitudes incur 9.81–18.29% excess variance. The switched K local standard deviation floor in the model with nine free means is .00007831 versus .00008262 for the old propagation. The two-width values are .001641 and .001725. These numerical derivatives propagate the diagonal CR matrix through the inverse, with dt/dμa=1/(2μa²) and dDᵢ=(dμᵢ−fᵢ dμa)/(μa J₀(d√Dᵢ)). Both tails share the direct channel. The floor is for this saturated observation model. Additional physical constraints linking the means may improve it. The information along an exact invisible-copy degeneracy is still zero.

## Finite simultaneous intervals

[Data](signs.csv) are repetition zero of the ordinary and pre-swap controls from [LAW-0224](../../LAW-0224/draws.csv). Run `python invert.py signs.csv` using the same three cells and summary columns. The pointwise information examples shown first are separate from the data-only inference.

With k positive out of C clicks, retain all p satisfying C KL(k/C || p) ≤ 7, with p=(1+μ)/2. These Bernoulli Chernoff tests miss with probability at most 2 exp(−7) for every C. Use the zero-term convention at the endpoints. The [implementation](invert.py) uses 220-bit Arb and outer bisection. The printed decimals are rounded displays, and outward enclosures can slightly exceed the physical domain. Invert the direct sign on the physical t range [0,1/4]. Invert each tail after division by the same direct gain on D∈[0,2] using f(D)=2√D J₁(d√D)/d. Here f′=J₀(d√D)≥7/8. Project the interval box to V=Dq−D₀. Form ΔP/ΔV with P=t/3+4t²/15 at d=1/2, and t²/[5(V−4V_half)] on the high beam. A denominator not bounded strictly above zero receives no positive-ratio certificate. Unsupported inputs are not evidence for a different physical branch.

| Synthetic data | Switched K | High beam, two widths |
|---|---:|---:|
| Ordinary | [.99898,1.00130] | [.98035,1.02043] |
| Ordinary, shared gain refinement | [.99947,1.00081] | [.98962,1.01058] |
| Selective loss, incorrectly assuming blind routing | [.59096,.59182] | No certificate |

The switched interval passes 1% around input one. The two-width gate still fails. The selective-loss result demonstrates failure of the model, even with no-click counts available. In a refinement after the primary calculation we exploit monotonicity of f⁻¹(2aμq)−f⁻¹(2aμ₀) in a=1−t for 0<μ₀<μq on the invertible range. The inverse is increasing and convex there since J₀ decreases. Bounding both tails at common endpoints tightens the enclosure on the same simultaneous event. This is not new independent data.

## Invert the pair test too

[Code](pair.py) accepts actual M and comparable unordered pair count L via pair(M,L). For each candidate t test U=2L/[M(M−1)] versus c(t). Write h=(1−tx²)⁴ and reuse the [projection integrals](../../LAW-0225/pairs/README.md). Without normalization call their weight W, mean numerator J and second moment numerator K₃. Thus c=J/W² and ζ₁=K₃/W³−c². W,J,K₃ have degrees at most 4,8,12. Exact interpolation at 13 points and Bernstein positivity of W⁴/100−K₃W+J² prove ζ₁≤.01 throughout. The second certificate proves −c′(t)≥4/525 after changing variables to 4t.

Using |projection|≤1, apply Bernstein to the independent first-order terms and Chebyshev to the orthogonal degenerate remainder with ζ₂≤1/4. Put a=8/(3M). Invert

    |U−c(t)| ≤ 2[a+√(a²+.16/M)] + √[500/(M(M−1))].

The remainder costs .001 and the projection 2 exp(−8). For M<2 give the full range. Monotone bisection, saturating at boundaries, supplies a conservative outer interval. Intersect it with the direct interval before propagating K. This is conditional on iid events given observed occupancy and does not estimate variance by plugging in a fitted t. The [pair example](pair.log) rounds the exact theoretical edge count to an integer for testing the interface only. It does not simulate a large order. Here the pair interval contains the direct interval, giving no further gain.

The total error budget per valid design is ≤18 exp(−7)+3[.001+2 exp(−8)]<.022 for nine signs and three orders. No independence between these channels is required for the union bound. A valid programmed switch still needs equal hidden flux and matched physical gains. Sign-selective loss, source drift or meter-dependent recovery are outside coverage. This audit changes no spacetime input.
